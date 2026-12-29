// Exercise the installed formatter and the TIME input to the donor routine.
static void test_time_display(ot::Machine& m) {
    constexpr uint32_t buf = 0x47101000, setup = buf + 32, input = setup + 16;
    constexpr uint32_t latch = input + 4, track = latch + 4;
    unsigned offset;
    if (!(std::ifstream("time-address.txt") >> offset)) std::exit(1);
    auto reg = [&](m68k_register_t r, unsigned v) { m68k_set_reg(m.getCpuState(), r, v); };
    for (unsigned t : {0u, 3u, 6u}) {
        m.write8(0x80000000, t);
        for (unsigned sync : {0u, 1u}) {
            for (unsigned i = 0; i < 8; ++i)
                m.write8(0x8000084b + 72*i, i == t ? sync : !sync);
            for (unsigned v = 0; v < 128; ++v) {
                reg(M68K_REG_SP, stack);
                m.write32(stack, endpc);
                m.write32(stack+4, buf);
                m.write32(stack+8, v);
                run(m, 0x47300000 + offset, endpc, 100000);
                char label[9] = {};
                for (int i = 0; i < 8; ++i) label[i] = m.read8(buf+i);
                m.write8(setup+7, 30);
                m.write8(setup+3, sync);
                m.write8(track, t);
                m.write16(input, v << 8);
                reg(M68K_REG_A2, setup+7);
                reg(M68K_REG_A3, latch);
                reg(M68K_REG_A4, latch+2);
                reg(M68K_REG_A6, track);
                reg(M68K_REG_D3, input);
                run(m, 0x40003230, 0x4000328a, 100);
                std::printf("%u %u %u %u %s\n", t, sync, v, m.read16(latch+2), label);
            }
        }
    }
}
