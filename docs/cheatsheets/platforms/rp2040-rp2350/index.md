---
title: "RP2040/RP2350 硬件速查表（R01）"
sidebar_label: "RP2040/RP2350"
---

# RP2040/RP2350 硬件速查表（R01）

> 本组共 250 张速查表，覆盖 3 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rp2040（RP2040） | 150 | 引脚映射 33、外设/寄存器 27、模块接线 18、工具链命令 24、错误码 18、API 对照 18、移植/验证 12 |
| rp2350（RP2350） | 60 | 引脚映射 13、外设/寄存器 11、模块接线 7、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| rp2040-rp2350-cross（RP2040/RP2350 跨代） | 40 | 引脚映射 9、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-rp2040-api-001.md](./r01-rp2040-api-001.md) | API 对照 | RP2040 | RP2040 API 对照速查表：SPI 收发（RP2040 (Raspberry Pi Pico) · R01-001） |
| [r01-rp2040-api-002.md](./r01-rp2040-api-002.md) | API 对照 | RP2040 | RP2040 API 对照速查表：USB 串口/设备（Raspberry Pi Pico W · R01-002） |
| [r01-rp2040-api-003.md](./r01-rp2040-api-003.md) | API 对照 | RP2040 | RP2040 API 对照速查表：双核/多任务（RP2040-Zero · R01-003） |
| [r01-rp2040-api-004.md](./r01-rp2040-api-004.md) | API 对照 | RP2040 | RP2040 API 对照速查表：PWM 输出（Adafruit Feather RP2040 · R01-004） |
| [r01-rp2040-api-005.md](./r01-rp2040-api-005.md) | API 对照 | RP2040 | RP2040 API 对照速查表：SDK/核心迁移（RP2040 (Raspberry Pi Pico) · R01-005） |
| [r01-rp2040-api-006.md](./r01-rp2040-api-006.md) | API 对照 | RP2040 | RP2040 API 对照速查表：看门狗（Raspberry Pi Pico W · R01-006） |
| [r01-rp2040-api-007.md](./r01-rp2040-api-007.md) | API 对照 | RP2040 | RP2040 API 对照速查表：HSTX/TrustZone（RP2350）（RP2040-Zero · R01-007） |
| [r01-rp2040-api-008.md](./r01-rp2040-api-008.md) | API 对照 | RP2040 | RP2040 API 对照速查表：UART 收发（Adafruit Feather RP2040 · R01-008） |
| [r01-rp2040-api-009.md](./r01-rp2040-api-009.md) | API 对照 | RP2040 | RP2040 API 对照速查表：双核/多任务（RP2040 (Raspberry Pi Pico) · R01-009） |
| [r01-rp2040-api-010.md](./r01-rp2040-api-010.md) | API 对照 | RP2040 | RP2040 API 对照速查表：PWM 输出（Raspberry Pi Pico W · R01-010） |
| [r01-rp2040-api-011.md](./r01-rp2040-api-011.md) | API 对照 | RP2040 | RP2040 API 对照速查表：GPIO 初始化/输出（RP2040-Zero · R01-011） |
| [r01-rp2040-api-012.md](./r01-rp2040-api-012.md) | API 对照 | RP2040 | RP2040 API 对照速查表：外部中断（Adafruit Feather RP2040 · R01-012） |
| [r01-rp2040-api-013.md](./r01-rp2040-api-013.md) | API 对照 | RP2040 | RP2040 API 对照速查表：UART/SPI/I2C 引脚选择（RP2040 (Raspberry Pi Pico) · R01-013） |
| [r01-rp2040-api-014.md](./r01-rp2040-api-014.md) | API 对照 | RP2040 | RP2040 API 对照速查表：低功耗/休眠（Raspberry Pi Pico W · R01-014） |
| [r01-rp2040-api-015.md](./r01-rp2040-api-015.md) | API 对照 | RP2040 | RP2040 API 对照速查表：UART/SPI/I2C 引脚选择（RP2040-Zero · R01-015） |
| [r01-rp2040-api-016.md](./r01-rp2040-api-016.md) | API 对照 | RP2040 | RP2040 API 对照速查表：看门狗（Adafruit Feather RP2040 · R01-016） |
| [r01-rp2040-api-017.md](./r01-rp2040-api-017.md) | API 对照 | RP2040 | RP2040 API 对照速查表：ADC 读取（RP2040 (Raspberry Pi Pico) · R01-017） |
| [r01-rp2040-api-018.md](./r01-rp2040-api-018.md) | API 对照 | RP2040 | RP2040 API 对照速查表：PIO 状态机（Raspberry Pi Pico W · R01-018） |
| [r01-rp2040-error-001.md](./r01-rp2040-error-001.md) | 错误码 | RP2040 | RP2040 错误码速查表：MicroPython: failed to access /dev…（RP2040 (Raspberry Pi Pico) · R01-001） |
| [r01-rp2040-error-002.md](./r01-rp2040-error-002.md) | 错误码 | RP2040 | RP2040 错误码速查表：Pico W/2 W 无线初始化失败（Raspberry Pi Pico W · R01-002） |
| [r01-rp2040-error-003.md](./r01-rp2040-error-003.md) | 错误码 | RP2040 | RP2040 错误码速查表：ADC 读值不准/跳动（RP2040-Zero · R01-003） |
| [r01-rp2040-error-004.md](./r01-rp2040-error-004.md) | 错误码 | RP2040 | RP2040 错误码速查表：Pico W/2 W 无线初始化失败（Adafruit Feather RP2040 · R01-004） |
| [r01-rp2040-error-005.md](./r01-rp2040-error-005.md) | 错误码 | RP2040 | RP2040 错误码速查表：MicroPython 固件刷错/黑屏（无 REPL）（RP2040 (Raspberry Pi Pico) · R01-005） |
| [r01-rp2040-error-006.md](./r01-rp2040-error-006.md) | 错误码 | RP2040 | RP2040 错误码速查表：MicroPython 固件刷错/黑屏（无 REPL）（Raspberry Pi Pico W · R01-006） |
| [r01-rp2040-error-007.md](./r01-rp2040-error-007.md) | 错误码 | RP2040 | RP2040 错误码速查表：无线（Pico W/2 W）无法连接 Wi-Fi / 找不到 cyw…（RP2040-Zero · R01-007） |
| [r01-rp2040-error-008.md](./r01-rp2040-error-008.md) | 错误码 | RP2040 | RP2040 错误码速查表：程序一上电不运行/只跑 Bootrom（Adafruit Feather RP2040 · R01-008） |
| [r01-rp2040-error-009.md](./r01-rp2040-error-009.md) | 错误码 | RP2040 | RP2040 错误码速查表：OpenOCD/probe-rs 无法识别 SWD（RP2040 (Raspberry Pi Pico) · R01-009） |
| [r01-rp2040-error-010.md](./r01-rp2040-error-010.md) | 错误码 | RP2040 | RP2040 错误码速查表：MicroPython: failed to access /dev…（Raspberry Pi Pico W · R01-010） |
| [r01-rp2040-error-011.md](./r01-rp2040-error-011.md) | 错误码 | RP2040 | RP2040 错误码速查表：Pico W/2 W 无线初始化失败（RP2040-Zero · R01-011） |
| [r01-rp2040-error-012.md](./r01-rp2040-error-012.md) | 错误码 | RP2040 | RP2040 错误码速查表：无线（Pico W/2 W）无法连接 Wi-Fi / 找不到 cyw…（Adafruit Feather RP2040 · R01-012） |
| [r01-rp2040-error-013.md](./r01-rp2040-error-013.md) | 错误码 | RP2040 | RP2040 错误码速查表：Hard fault / panic / assert failed…（RP2040 (Raspberry Pi Pico) · R01-013） |
| [r01-rp2040-error-014.md](./r01-rp2040-error-014.md) | 错误码 | RP2040 | RP2040 错误码速查表：MicroPython 固件刷错/黑屏（无 REPL）（Raspberry Pi Pico W · R01-014） |
| [r01-rp2040-error-015.md](./r01-rp2040-error-015.md) | 错误码 | RP2040 | RP2040 错误码速查表：DMA 传输完成但数据错/丢（RP2040-Zero · R01-015） |
| [r01-rp2040-error-016.md](./r01-rp2040-error-016.md) | 错误码 | RP2040 | RP2040 错误码速查表：openocd: unable to find a matching…（Adafruit Feather RP2040 · R01-016） |
| [r01-rp2040-error-017.md](./r01-rp2040-error-017.md) | 错误码 | RP2040 | RP2040 错误码速查表：Hard fault / panic / assert failed…（RP2040 (Raspberry Pi Pico) · R01-017） |
| [r01-rp2040-error-018.md](./r01-rp2040-error-018.md) | 错误码 | RP2040 | RP2040 错误码速查表：ModuleNotFoundError: No module nam…（Raspberry Pi Pico W · R01-018） |
| [r01-rp2040-periph-001.md](./r01-rp2040-periph-001.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：XIP / QSPI Flash（RP2040 (Raspberry Pi Pico) · R01-001） |
| [r01-rp2040-periph-002.md](./r01-rp2040-periph-002.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：I2C（Raspberry Pi Pico W · R01-002） |
| [r01-rp2040-periph-003.md](./r01-rp2040-periph-003.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：SPI（RP2040-Zero · R01-003） |
| [r01-rp2040-periph-004.md](./r01-rp2040-periph-004.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：GPIO 功能复用（Adafruit Feather RP2040 · R01-004） |
| [r01-rp2040-periph-005.md](./r01-rp2040-periph-005.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：ADC / 温度传感器（RP2040 (Raspberry Pi Pico) · R01-005） |
| [r01-rp2040-periph-006.md](./r01-rp2040-periph-006.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：SPI（Raspberry Pi Pico W · R01-006） |
| [r01-rp2040-periph-007.md](./r01-rp2040-periph-007.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：看门狗 / 低功耗（RP2040-Zero · R01-007） |
| [r01-rp2040-periph-008.md](./r01-rp2040-periph-008.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：XIP / QSPI Flash（Adafruit Feather RP2040 · R01-008） |
| [r01-rp2040-periph-009.md](./r01-rp2040-periph-009.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：SIO / 双核（RP2040 (Raspberry Pi Pico) · R01-009） |
| [r01-rp2040-periph-010.md](./r01-rp2040-periph-010.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：SIO / 双核（Raspberry Pi Pico W · R01-010） |
| [r01-rp2040-periph-011.md](./r01-rp2040-periph-011.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：时钟与复位（RP2040-Zero · R01-011） |
| [r01-rp2040-periph-012.md](./r01-rp2040-periph-012.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：ADC / 温度传感器（Adafruit Feather RP2040 · R01-012） |
| [r01-rp2040-periph-013.md](./r01-rp2040-periph-013.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：SysTick / TIMER / RTC（RP2040 (Raspberry Pi Pico) · R01-013） |
| [r01-rp2040-periph-014.md](./r01-rp2040-periph-014.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：XIP / QSPI Flash（Raspberry Pi Pico W · R01-014） |
| [r01-rp2040-periph-015.md](./r01-rp2040-periph-015.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：时钟/复位（RP2040-Zero · R01-015） |
| [r01-rp2040-periph-016.md](./r01-rp2040-periph-016.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：HSTX（RP2350）（Adafruit Feather RP2040 · R01-016） |
| [r01-rp2040-periph-017.md](./r01-rp2040-periph-017.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：时钟/复位（RP2040 (Raspberry Pi Pico) · R01-017） |
| [r01-rp2040-periph-018.md](./r01-rp2040-periph-018.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：HSTX（RP2350）（Raspberry Pi Pico W · R01-018） |
| [r01-rp2040-periph-019.md](./r01-rp2040-periph-019.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：XIP / QSPI Flash（RP2040-Zero · R01-019） |
| [r01-rp2040-periph-020.md](./r01-rp2040-periph-020.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：GPIO 功能复用（Adafruit Feather RP2040 · R01-020） |
| [r01-rp2040-periph-021.md](./r01-rp2040-periph-021.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：XIP / QSPI Flash（RP2040 (Raspberry Pi Pico) · R01-021） |
| [r01-rp2040-periph-022.md](./r01-rp2040-periph-022.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：时钟与复位（Raspberry Pi Pico W · R01-022） |
| [r01-rp2040-periph-023.md](./r01-rp2040-periph-023.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：XIP / QSPI Flash（RP2040-Zero · R01-023） |
| [r01-rp2040-periph-024.md](./r01-rp2040-periph-024.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：看门狗 / 低功耗（Adafruit Feather RP2040 · R01-024） |
| [r01-rp2040-periph-025.md](./r01-rp2040-periph-025.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：时钟/复位（RP2040 (Raspberry Pi Pico) · R01-025） |
| [r01-rp2040-periph-026.md](./r01-rp2040-periph-026.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：SIO / 双核（Raspberry Pi Pico W · R01-026） |
| [r01-rp2040-periph-027.md](./r01-rp2040-periph-027.md) | 外设/寄存器 | RP2040 | RP2040 外设/寄存器速查表：XIP / QSPI Flash（RP2040-Zero · R01-027） |
| [r01-rp2040-pinout-001.md](./r01-rp2040-pinout-001.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GPIO0–GPIO29（RP2040 (Raspberry Pi Pico) · R01-001） |
| [r01-rp2040-pinout-002.md](./r01-rp2040-pinout-002.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：VBUS / VSYS / 3V3_EN / 3V3_OUT / GND（Raspberry Pi Pico W · R01-002） |
| [r01-rp2040-pinout-003.md](./r01-rp2040-pinout-003.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP0（RP2040-Zero · R01-003） |
| [r01-rp2040-pinout-004.md](./r01-rp2040-pinout-004.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP11（Adafruit Feather RP2040 · R01-004） |
| [r01-rp2040-pinout-005.md](./r01-rp2040-pinout-005.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：Flash/PSRAM/存储占用（RP2040）（RP2040 (Raspberry Pi Pico) · R01-005） |
| [r01-rp2040-pinout-006.md](./r01-rp2040-pinout-006.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：下载与调试接口（RP2040）（Raspberry Pi Pico W · R01-006） |
| [r01-rp2040-pinout-007.md](./r01-rp2040-pinout-007.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP20（RP2040-Zero · R01-007） |
| [r01-rp2040-pinout-008.md](./r01-rp2040-pinout-008.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP7（Adafruit Feather RP2040 · R01-008） |
| [r01-rp2040-pinout-009.md](./r01-rp2040-pinout-009.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP7（RP2040 (Raspberry Pi Pico) · R01-009） |
| [r01-rp2040-pinout-010.md](./r01-rp2040-pinout-010.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：下载与调试接口（RP2040）（Raspberry Pi Pico W · R01-010） |
| [r01-rp2040-pinout-011.md](./r01-rp2040-pinout-011.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP21（RP2040-Zero · R01-011） |
| [r01-rp2040-pinout-012.md](./r01-rp2040-pinout-012.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：RUN / SWDIO / SWCLK（Adafruit Feather RP2040 · R01-012） |
| [r01-rp2040-pinout-013.md](./r01-rp2040-pinout-013.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP7（RP2040 (Raspberry Pi Pico) · R01-013） |
| [r01-rp2040-pinout-014.md](./r01-rp2040-pinout-014.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP26 / GP27 / GP28（Raspberry Pi Pico W · R01-014） |
| [r01-rp2040-pinout-015.md](./r01-rp2040-pinout-015.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：电气与驱动能力（RP2040）（RP2040-Zero · R01-015） |
| [r01-rp2040-pinout-016.md](./r01-rp2040-pinout-016.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP10（Adafruit Feather RP2040 · R01-016） |
| [r01-rp2040-pinout-017.md](./r01-rp2040-pinout-017.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP3（RP2040 (Raspberry Pi Pico) · R01-017） |
| [r01-rp2040-pinout-018.md](./r01-rp2040-pinout-018.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP13（Raspberry Pi Pico W · R01-018） |
| [r01-rp2040-pinout-019.md](./r01-rp2040-pinout-019.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP14（RP2040-Zero · R01-019） |
| [r01-rp2040-pinout-020.md](./r01-rp2040-pinout-020.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：PWM/定时器资源（RP2040）（Adafruit Feather RP2040 · R01-020） |
| [r01-rp2040-pinout-021.md](./r01-rp2040-pinout-021.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP0（RP2040 (Raspberry Pi Pico) · R01-021） |
| [r01-rp2040-pinout-022.md](./r01-rp2040-pinout-022.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP26 / GP27 / GP28（Raspberry Pi Pico W · R01-022） |
| [r01-rp2040-pinout-023.md](./r01-rp2040-pinout-023.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP16（RP2040-Zero · R01-023） |
| [r01-rp2040-pinout-024.md](./r01-rp2040-pinout-024.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GPIO0–GPIO29（Adafruit Feather RP2040 · R01-024） |
| [r01-rp2040-pinout-025.md](./r01-rp2040-pinout-025.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP0（RP2040 (Raspberry Pi Pico) · R01-025） |
| [r01-rp2040-pinout-026.md](./r01-rp2040-pinout-026.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP21（Raspberry Pi Pico W · R01-026） |
| [r01-rp2040-pinout-027.md](./r01-rp2040-pinout-027.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP14（RP2040-Zero · R01-027） |
| [r01-rp2040-pinout-028.md](./r01-rp2040-pinout-028.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP2（Adafruit Feather RP2040 · R01-028） |
| [r01-rp2040-pinout-029.md](./r01-rp2040-pinout-029.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP8（RP2040 (Raspberry Pi Pico) · R01-029） |
| [r01-rp2040-pinout-030.md](./r01-rp2040-pinout-030.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：电源与去耦（RP2040）（Raspberry Pi Pico W · R01-030） |
| [r01-rp2040-pinout-031.md](./r01-rp2040-pinout-031.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP8（RP2040-Zero · R01-031） |
| [r01-rp2040-pinout-032.md](./r01-rp2040-pinout-032.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP18（Adafruit Feather RP2040 · R01-032） |
| [r01-rp2040-pinout-033.md](./r01-rp2040-pinout-033.md) | 引脚映射 | RP2040 | RP2040 引脚映射速查表：GP18（RP2040 (Raspberry Pi Pico) · R01-033） |
| [r01-rp2040-porting-001.md](./r01-rp2040-porting-001.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（RP2040 (Raspberry Pi Pico) · R01-001） |
| [r01-rp2040-porting-002.md](./r01-rp2040-porting-002.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：时钟与延时（Raspberry Pi Pico W · R01-002） |
| [r01-rp2040-porting-003.md](./r01-rp2040-porting-003.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2040 迁到 ESP32-S3：UART/I2C/SPI 外设（RP2040-Zero · R01-003） |
| [r01-rp2040-porting-004.md](./r01-rp2040-porting-004.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2040 迁到 STM32F4：中断与定时器（Adafruit Feather RP2040 · R01-004） |
| [r01-rp2040-porting-005.md](./r01-rp2040-porting-005.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：ADC/PWM 模拟外设（RP2040 (Raspberry Pi Pico) · R01-005） |
| [r01-rp2040-porting-006.md](./r01-rp2040-porting-006.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：DMA 与缓冲（Raspberry Pi Pico W · R01-006） |
| [r01-rp2040-porting-007.md](./r01-rp2040-porting-007.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2040 迁到 RP2350：低功耗与唤醒（RP2040-Zero · R01-007） |
| [r01-rp2040-porting-008.md](./r01-rp2040-porting-008.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2040 迁到 STM32F4：存储/NVS 与掉电保护（Adafruit Feather RP2040 · R01-008） |
| [r01-rp2040-porting-009.md](./r01-rp2040-porting-009.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2040 迁到 STM32F4：工具链与烧录（RP2040 (Raspberry Pi Pico) · R01-009） |
| [r01-rp2040-porting-010.md](./r01-rp2040-porting-010.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：调试/日志与错误码（Raspberry Pi Pico W · R01-010） |
| [r01-rp2040-porting-011.md](./r01-rp2040-porting-011.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2040 迁到 ESP32-S3：回归验证清单（RP2040-Zero · R01-011） |
| [r01-rp2040-porting-012.md](./r01-rp2040-porting-012.md) | 移植/验证 | RP2040 | RP2040 移植/验证速查表：从 RP2040 迁到 STM32F4：量产与恢复路径（Adafruit Feather RP2040 · R01-012） |
| [r01-rp2040-rp2350-cross-api-001.md](./r01-rp2040-rp2350-cross-api-001.md) | API 对照 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 API 对照速查表：看门狗（Raspberry Pi Pico vs Pico 2 · R01-001） |
| [r01-rp2040-rp2350-cross-api-002.md](./r01-rp2040-rp2350-cross-api-002.md) | API 对照 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 API 对照速查表：外部中断（RP2040 vs RP2350A/B · R01-002） |
| [r01-rp2040-rp2350-cross-api-003.md](./r01-rp2040-rp2350-cross-api-003.md) | API 对照 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 API 对照速查表：看门狗（Pico W vs Pico 2 W · R01-003） |
| [r01-rp2040-rp2350-cross-api-004.md](./r01-rp2040-rp2350-cross-api-004.md) | API 对照 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 API 对照速查表：GPIO 输入/上下拉（Raspberry Pi Pico vs Pico 2 · R01-004） |
| [r01-rp2040-rp2350-cross-api-005.md](./r01-rp2040-rp2350-cross-api-005.md) | API 对照 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 API 对照速查表：I2C 初始化/读写（RP2040 vs RP2350A/B · R01-005） |
| [r01-rp2040-rp2350-cross-error-001.md](./r01-rp2040-rp2350-cross-error-001.md) | 错误码 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 错误码速查表：BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式（Raspberry Pi Pico vs Pico 2 · R01-001） |
| [r01-rp2040-rp2350-cross-error-002.md](./r01-rp2040-rp2350-cross-error-002.md) | 错误码 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 错误码速查表：DMA 卡死/数据错误（RP2040 vs RP2350A/B · R01-002） |
| [r01-rp2040-rp2350-cross-error-003.md](./r01-rp2040-rp2350-cross-error-003.md) | 错误码 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 错误码速查表：ModuleNotFoundError: No module nam…（Pico W vs Pico 2 W · R01-003） |
| [r01-rp2040-rp2350-cross-error-004.md](./r01-rp2040-rp2350-cross-error-004.md) | 错误码 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 错误码速查表：Deep sleep/dormant 唤醒失败（Raspberry Pi Pico vs Pico 2 · R01-004） |
| [r01-rp2040-rp2350-cross-error-005.md](./r01-rp2040-rp2350-cross-error-005.md) | 错误码 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 错误码速查表：DMA 卡死/数据错误（RP2040 vs RP2350A/B · R01-005） |
| [r01-rp2040-rp2350-cross-periph-001.md](./r01-rp2040-rp2350-cross-periph-001.md) | 外设/寄存器 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 外设/寄存器速查表：中断 / NVIC（Raspberry Pi Pico vs Pico 2 · R01-001） |
| [r01-rp2040-rp2350-cross-periph-002.md](./r01-rp2040-rp2350-cross-periph-002.md) | 外设/寄存器 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 外设/寄存器速查表：DMA（RP2040 vs RP2350A/B · R01-002） |
| [r01-rp2040-rp2350-cross-periph-003.md](./r01-rp2040-rp2350-cross-periph-003.md) | 外设/寄存器 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 外设/寄存器速查表：GPIO 功能复用（Pico W vs Pico 2 W · R01-003） |
| [r01-rp2040-rp2350-cross-periph-004.md](./r01-rp2040-rp2350-cross-periph-004.md) | 外设/寄存器 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 外设/寄存器速查表：时钟与复位（Raspberry Pi Pico vs Pico 2 · R01-004） |
| [r01-rp2040-rp2350-cross-periph-005.md](./r01-rp2040-rp2350-cross-periph-005.md) | 外设/寄存器 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 外设/寄存器速查表：Bootrom / 启动（RP2040 vs RP2350A/B · R01-005） |
| [r01-rp2040-rp2350-cross-periph-006.md](./r01-rp2040-rp2350-cross-periph-006.md) | 外设/寄存器 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 外设/寄存器速查表：SPI（Pico W vs Pico 2 W · R01-006） |
| [r01-rp2040-rp2350-cross-periph-007.md](./r01-rp2040-rp2350-cross-periph-007.md) | 外设/寄存器 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 外设/寄存器速查表：SIO / 双核（Raspberry Pi Pico vs Pico 2 · R01-007） |
| [r01-rp2040-rp2350-cross-pinout-001.md](./r01-rp2040-rp2350-cross-pinout-001.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：BOOTSEL / RUN / SWD（Raspberry Pi Pico vs Pico 2 · R01-001） |
| [r01-rp2040-rp2350-cross-pinout-002.md](./r01-rp2040-rp2350-cross-pinout-002.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：PWM 通道（RP2040 vs RP2350A/B · R01-002） |
| [r01-rp2040-rp2350-cross-pinout-003.md](./r01-rp2040-rp2350-cross-pinout-003.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：低功耗/唤醒（RP2040/RP2350 跨代）（Pico W vs Pico 2 W · R01-003） |
| [r01-rp2040-rp2350-cross-pinout-004.md](./r01-rp2040-rp2350-cross-pinout-004.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：GP23 / GP24 / GP25（Raspberry Pi Pico vs Pico 2 · R01-004） |
| [r01-rp2040-rp2350-cross-pinout-005.md](./r01-rp2040-rp2350-cross-pinout-005.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：BOOTSEL / RUN / SWD（RP2040 vs RP2350A/B · R01-005） |
| [r01-rp2040-rp2350-cross-pinout-006.md](./r01-rp2040-rp2350-cross-pinout-006.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：GP26–GP28（Pico W vs Pico 2 W · R01-006） |
| [r01-rp2040-rp2350-cross-pinout-007.md](./r01-rp2040-rp2350-cross-pinout-007.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：电气与驱动能力（RP2040/RP2350 跨代）（Raspberry Pi Pico vs Pico 2 · R01-007） |
| [r01-rp2040-rp2350-cross-pinout-008.md](./r01-rp2040-rp2350-cross-pinout-008.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：BOOTSEL / RUN / SWD（RP2040 vs RP2350A/B · R01-008） |
| [r01-rp2040-rp2350-cross-pinout-009.md](./r01-rp2040-rp2350-cross-pinout-009.md) | 引脚映射 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 引脚映射速查表：GP25 / 板载 LED（Pico W vs Pico 2 W · R01-009） |
| [r01-rp2040-rp2350-cross-porting-001.md](./r01-rp2040-rp2350-cross-porting-001.md) | 移植/验证 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 移植/验证速查表：从 RP2040 迁到 ESP32-S3：GPIO 与引脚映射（Raspberry Pi Pico vs Pico 2 · R01-001） |
| [r01-rp2040-rp2350-cross-porting-002.md](./r01-rp2040-rp2350-cross-porting-002.md) | 移植/验证 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 移植/验证速查表：从 RP2350 迁到 RP2040：时钟与延时（RP2040 vs RP2350A/B · R01-002） |
| [r01-rp2040-rp2350-cross-porting-003.md](./r01-rp2040-rp2350-cross-porting-003.md) | 移植/验证 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 移植/验证速查表：从 RP2040 迁到 RP2350：UART/I2C/SPI 外设（Pico W vs Pico 2 W · R01-003） |
| [r01-rp2040-rp2350-cross-toolchain-001.md](./r01-rp2040-rp2350-cross-toolchain-001.md) | 工具链命令 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 工具链命令速查表：MicroPython 版本/板卡（Raspberry Pi Pico vs Pico 2 · R01-001） |
| [r01-rp2040-rp2350-cross-toolchain-002.md](./r01-rp2040-rp2350-cross-toolchain-002.md) | 工具链命令 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 工具链命令速查表：查看产物/信息（RP2040 vs RP2350A/B · R01-002） |
| [r01-rp2040-rp2350-cross-toolchain-003.md](./r01-rp2040-rp2350-cross-toolchain-003.md) | 工具链命令 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 工具链命令速查表：获取 SDK/子模块（Pico W vs Pico 2 W · R01-003） |
| [r01-rp2040-rp2350-cross-toolchain-004.md](./r01-rp2040-rp2350-cross-toolchain-004.md) | 工具链命令 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 工具链命令速查表：复制到 RPI-RP2（Raspberry Pi Pico vs Pico 2 · R01-004） |
| [r01-rp2040-rp2350-cross-toolchain-005.md](./r01-rp2040-rp2350-cross-toolchain-005.md) | 工具链命令 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 工具链命令速查表：查看产物/信息（RP2040 vs RP2350A/B · R01-005） |
| [r01-rp2040-rp2350-cross-toolchain-006.md](./r01-rp2040-rp2350-cross-toolchain-006.md) | 工具链命令 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 工具链命令速查表：CMake 清理重配（Pico W vs Pico 2 W · R01-006） |
| [r01-rp2040-rp2350-cross-wiring-001.md](./r01-rp2040-rp2350-cross-wiring-001.md) | 模块接线 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 模块接线速查表：L298N/TB6612 电机驱动（Raspberry Pi Pico vs Pico 2 · R01-001） |
| [r01-rp2040-rp2350-cross-wiring-002.md](./r01-rp2040-rp2350-cross-wiring-002.md) | 模块接线 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 模块接线速查表：L298N/TB6612 电机驱动（RP2040 vs RP2350A/B · R01-002） |
| [r01-rp2040-rp2350-cross-wiring-003.md](./r01-rp2040-rp2350-cross-wiring-003.md) | 模块接线 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 模块接线速查表：BME280/BMP280（Pico W vs Pico 2 W · R01-003） |
| [r01-rp2040-rp2350-cross-wiring-004.md](./r01-rp2040-rp2350-cross-wiring-004.md) | 模块接线 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 模块接线速查表：ST7789 SPI TFT（Raspberry Pi Pico vs Pico 2 · R01-004） |
| [r01-rp2040-rp2350-cross-wiring-005.md](./r01-rp2040-rp2350-cross-wiring-005.md) | 模块接线 | RP2040/RP2350 跨代 | RP2040/RP2350 跨代 模块接线速查表：microSD（SPI）（RP2040 vs RP2350A/B · R01-005） |
| [r01-rp2040-toolchain-001.md](./r01-rp2040-toolchain-001.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：UF2 转换（RP2040 (Raspberry Pi Pico) · R01-001） |
| [r01-rp2040-toolchain-002.md](./r01-rp2040-toolchain-002.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：检查链接内存映射（Raspberry Pi Pico W · R01-002） |
| [r01-rp2040-toolchain-003.md](./r01-rp2040-toolchain-003.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：Picotool 强制复位运行（RP2040-Zero · R01-003） |
| [r01-rp2040-toolchain-004.md](./r01-rp2040-toolchain-004.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：OpenOCD 调试（Adafruit Feather RP2040 · R01-004） |
| [r01-rp2040-toolchain-005.md](./r01-rp2040-toolchain-005.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：CMake 配置（RP2040 (Raspberry Pi Pico) · R01-005） |
| [r01-rp2040-toolchain-006.md](./r01-rp2040-toolchain-006.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：MicroPython 包管理（Raspberry Pi Pico W · R01-006） |
| [r01-rp2040-toolchain-007.md](./r01-rp2040-toolchain-007.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：MicroPython 文件操作（RP2040-Zero · R01-007） |
| [r01-rp2040-toolchain-008.md](./r01-rp2040-toolchain-008.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：RISC-V 构建（RP2350）（Adafruit Feather RP2040 · R01-008） |
| [r01-rp2040-toolchain-009.md](./r01-rp2040-toolchain-009.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：复制到 RPI-RP2（RP2040 (Raspberry Pi Pico) · R01-009） |
| [r01-rp2040-toolchain-010.md](./r01-rp2040-toolchain-010.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：MicroPython 包管理（Raspberry Pi Pico W · R01-010） |
| [r01-rp2040-toolchain-011.md](./r01-rp2040-toolchain-011.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：复制到 RPI-RP2（RP2040-Zero · R01-011） |
| [r01-rp2040-toolchain-012.md](./r01-rp2040-toolchain-012.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：CMake 配置（Adafruit Feather RP2040 · R01-012） |
| [r01-rp2040-toolchain-013.md](./r01-rp2040-toolchain-013.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：probe-rs 运行（RP2040 (Raspberry Pi Pico) · R01-013） |
| [r01-rp2040-toolchain-014.md](./r01-rp2040-toolchain-014.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：CMake 配置（Raspberry Pi Pico W · R01-014） |
| [r01-rp2040-toolchain-015.md](./r01-rp2040-toolchain-015.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：CMake 配置（RP2040-Zero · R01-015） |
| [r01-rp2040-toolchain-016.md](./r01-rp2040-toolchain-016.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：OpenOCD 复位/擦除（Adafruit Feather RP2040 · R01-016） |
| [r01-rp2040-toolchain-017.md](./r01-rp2040-toolchain-017.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：MicroPython REPL（RP2040 (Raspberry Pi Pico) · R01-017） |
| [r01-rp2040-toolchain-018.md](./r01-rp2040-toolchain-018.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：无线/蓝牙（Pico W/2 W）（Raspberry Pi Pico W · R01-018） |
| [r01-rp2040-toolchain-019.md](./r01-rp2040-toolchain-019.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：Picotool 读取信息（RP2040-Zero · R01-019） |
| [r01-rp2040-toolchain-020.md](./r01-rp2040-toolchain-020.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：Picotool 读取信息（Adafruit Feather RP2040 · R01-020） |
| [r01-rp2040-toolchain-021.md](./r01-rp2040-toolchain-021.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：probe-rs 运行（RP2040 (Raspberry Pi Pico) · R01-021） |
| [r01-rp2040-toolchain-022.md](./r01-rp2040-toolchain-022.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：查看产物/信息（Raspberry Pi Pico W · R01-022） |
| [r01-rp2040-toolchain-023.md](./r01-rp2040-toolchain-023.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：Picotool 读写 Flash（RP2040-Zero · R01-023） |
| [r01-rp2040-toolchain-024.md](./r01-rp2040-toolchain-024.md) | 工具链命令 | RP2040 | RP2040 工具链命令速查表：工具链检查（Adafruit Feather RP2040 · R01-024） |
| [r01-rp2040-wiring-001.md](./r01-rp2040-wiring-001.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：L298N/TB6612 电机驱动（RP2040 (Raspberry Pi Pico) · R01-001） |
| [r01-rp2040-wiring-002.md](./r01-rp2040-wiring-002.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：继电器模块（Raspberry Pi Pico W · R01-002） |
| [r01-rp2040-wiring-003.md](./r01-rp2040-wiring-003.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：继电器模块（RP2040-Zero · R01-003） |
| [r01-rp2040-wiring-004.md](./r01-rp2040-wiring-004.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：继电器模块（Adafruit Feather RP2040 · R01-004） |
| [r01-rp2040-wiring-005.md](./r01-rp2040-wiring-005.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：DS18B20（RP2040 (Raspberry Pi Pico) · R01-005） |
| [r01-rp2040-wiring-006.md](./r01-rp2040-wiring-006.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：BME280/BMP280（Raspberry Pi Pico W · R01-006） |
| [r01-rp2040-wiring-007.md](./r01-rp2040-wiring-007.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：L298N/TB6612 电机驱动（RP2040-Zero · R01-007） |
| [r01-rp2040-wiring-008.md](./r01-rp2040-wiring-008.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：MPU6050（Adafruit Feather RP2040 · R01-008） |
| [r01-rp2040-wiring-009.md](./r01-rp2040-wiring-009.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：DS18B20（RP2040 (Raspberry Pi Pico) · R01-009） |
| [r01-rp2040-wiring-010.md](./r01-rp2040-wiring-010.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：microSD（SPI）（Raspberry Pi Pico W · R01-010） |
| [r01-rp2040-wiring-011.md](./r01-rp2040-wiring-011.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：DS18B20（RP2040-Zero · R01-011） |
| [r01-rp2040-wiring-012.md](./r01-rp2040-wiring-012.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：ILI9341 SPI TFT（Adafruit Feather RP2040 · R01-012） |
| [r01-rp2040-wiring-013.md](./r01-rp2040-wiring-013.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：SN65HVD230 CAN（RP2040 (Raspberry Pi Pico) · R01-013） |
| [r01-rp2040-wiring-014.md](./r01-rp2040-wiring-014.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：HX711 称重（Raspberry Pi Pico W · R01-014） |
| [r01-rp2040-wiring-015.md](./r01-rp2040-wiring-015.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：DHT22/DHT11（RP2040-Zero · R01-015） |
| [r01-rp2040-wiring-016.md](./r01-rp2040-wiring-016.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：SX1278 LoRa（Adafruit Feather RP2040 · R01-016） |
| [r01-rp2040-wiring-017.md](./r01-rp2040-wiring-017.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：SX1278 LoRa（RP2040 (Raspberry Pi Pico) · R01-017） |
| [r01-rp2040-wiring-018.md](./r01-rp2040-wiring-018.md) | 模块接线 | RP2040 | RP2040 模块接线速查表：I2C OLED SSD1306（Raspberry Pi Pico W · R01-018） |
| [r01-rp2350-api-001.md](./r01-rp2350-api-001.md) | API 对照 | RP2350 | RP2350 API 对照速查表：GPIO 初始化/输出（RP2350A (Raspberry Pi Pico 2) · R01-001） |
| [r01-rp2350-api-002.md](./r01-rp2350-api-002.md) | API 对照 | RP2350 | RP2350 API 对照速查表：双核/多任务（Raspberry Pi Pico 2 W · R01-002） |
| [r01-rp2350-api-003.md](./r01-rp2350-api-003.md) | API 对照 | RP2350 | RP2350 API 对照速查表：看门狗（RP2350B · R01-003） |
| [r01-rp2350-api-004.md](./r01-rp2350-api-004.md) | API 对照 | RP2350 | RP2350 API 对照速查表：外部中断（RP2350-Zero · R01-004） |
| [r01-rp2350-api-005.md](./r01-rp2350-api-005.md) | API 对照 | RP2350 | RP2350 API 对照速查表：Bootrom/UF2/启动（RP2350A (Raspberry Pi Pico 2) · R01-005） |
| [r01-rp2350-api-006.md](./r01-rp2350-api-006.md) | API 对照 | RP2350 | RP2350 API 对照速查表：SDK/核心迁移（Raspberry Pi Pico 2 W · R01-006） |
| [r01-rp2350-api-007.md](./r01-rp2350-api-007.md) | API 对照 | RP2350 | RP2350 API 对照速查表：SPI 收发（RP2350B · R01-007） |
| [r01-rp2350-error-001.md](./r01-rp2350-error-001.md) | 错误码 | RP2350 | RP2350 错误码速查表：USB 设备无法枚举 / 复位后断开（RP2350A (Raspberry Pi Pico 2) · R01-001） |
| [r01-rp2350-error-002.md](./r01-rp2350-error-002.md) | 错误码 | RP2350 | RP2350 错误码速查表：Deep sleep/dormant 唤醒失败（Raspberry Pi Pico 2 W · R01-002） |
| [r01-rp2350-error-003.md](./r01-rp2350-error-003.md) | 错误码 | RP2350 | RP2350 错误码速查表：picotool: no accessible RP2040/RP2…（RP2350B · R01-003） |
| [r01-rp2350-error-004.md](./r01-rp2350-error-004.md) | 错误码 | RP2350 | RP2350 错误码速查表：Flash overflowed by N bytes / regi…（RP2350-Zero · R01-004） |
| [r01-rp2350-error-005.md](./r01-rp2350-error-005.md) | 错误码 | RP2350 | RP2350 错误码速查表：PIO program too long / PIO 状态机异常（RP2350A (Raspberry Pi Pico 2) · R01-005） |
| [r01-rp2350-error-006.md](./r01-rp2350-error-006.md) | 错误码 | RP2350 | RP2350 错误码速查表：XOSC failed to start / 时钟初始化卡死（Raspberry Pi Pico 2 W · R01-006） |
| [r01-rp2350-error-007.md](./r01-rp2350-error-007.md) | 错误码 | RP2350 | RP2350 错误码速查表：SPI 数据全 0/全 FF 或错位（RP2350B · R01-007） |
| [r01-rp2350-periph-001.md](./r01-rp2350-periph-001.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：SIO / 双核（RP2350A (Raspberry Pi Pico 2) · R01-001） |
| [r01-rp2350-periph-002.md](./r01-rp2350-periph-002.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：I2C（Raspberry Pi Pico 2 W · R01-002） |
| [r01-rp2350-periph-003.md](./r01-rp2350-periph-003.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：DMA（RP2350B · R01-003） |
| [r01-rp2350-periph-004.md](./r01-rp2350-periph-004.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：GPIO 控制（RP2350-Zero · R01-004） |
| [r01-rp2350-periph-005.md](./r01-rp2350-periph-005.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：HSTX（RP2350）（RP2350A (Raspberry Pi Pico 2) · R01-005） |
| [r01-rp2350-periph-006.md](./r01-rp2350-periph-006.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：XIP / QSPI Flash（Raspberry Pi Pico 2 W · R01-006） |
| [r01-rp2350-periph-007.md](./r01-rp2350-periph-007.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：USB（RP2350B · R01-007） |
| [r01-rp2350-periph-008.md](./r01-rp2350-periph-008.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：PIO 状态机（RP2350-Zero · R01-008） |
| [r01-rp2350-periph-009.md](./r01-rp2350-periph-009.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：XIP / QSPI Flash（RP2350A (Raspberry Pi Pico 2) · R01-009） |
| [r01-rp2350-periph-010.md](./r01-rp2350-periph-010.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：USB（Raspberry Pi Pico 2 W · R01-010） |
| [r01-rp2350-periph-011.md](./r01-rp2350-periph-011.md) | 外设/寄存器 | RP2350 | RP2350 外设/寄存器速查表：XIP / QSPI Flash（RP2350B · R01-011） |
| [r01-rp2350-pinout-001.md](./r01-rp2350-pinout-001.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GP5（RP2350A (Raspberry Pi Pico 2) · R01-001） |
| [r01-rp2350-pinout-002.md](./r01-rp2350-pinout-002.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GP7（Raspberry Pi Pico 2 W · R01-002） |
| [r01-rp2350-pinout-003.md](./r01-rp2350-pinout-003.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GP29（RP2350B · R01-003） |
| [r01-rp2350-pinout-004.md](./r01-rp2350-pinout-004.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GPIO0–GPIO29（RP2350-Zero · R01-004） |
| [r01-rp2350-pinout-005.md](./r01-rp2350-pinout-005.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GPIO0–GPIO29（RP2350A (Raspberry Pi Pico 2) · R01-005） |
| [r01-rp2350-pinout-006.md](./r01-rp2350-pinout-006.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GP12（Raspberry Pi Pico 2 W · R01-006） |
| [r01-rp2350-pinout-007.md](./r01-rp2350-pinout-007.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：电气与驱动能力（RP2350）（RP2350B · R01-007） |
| [r01-rp2350-pinout-008.md](./r01-rp2350-pinout-008.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GP19（RP2350-Zero · R01-008） |
| [r01-rp2350-pinout-009.md](./r01-rp2350-pinout-009.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GP10（RP2350A (Raspberry Pi Pico 2) · R01-009） |
| [r01-rp2350-pinout-010.md](./r01-rp2350-pinout-010.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GP21（Raspberry Pi Pico 2 W · R01-010） |
| [r01-rp2350-pinout-011.md](./r01-rp2350-pinout-011.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：SWDIO / SWCLK / RUN / BOOTSEL（RP2350B · R01-011） |
| [r01-rp2350-pinout-012.md](./r01-rp2350-pinout-012.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：低功耗/唤醒（RP2350）（RP2350-Zero · R01-012） |
| [r01-rp2350-pinout-013.md](./r01-rp2350-pinout-013.md) | 引脚映射 | RP2350 | RP2350 引脚映射速查表：GP9（RP2350A (Raspberry Pi Pico 2) · R01-013） |
| [r01-rp2350-porting-001.md](./r01-rp2350-porting-001.md) | 移植/验证 | RP2350 | RP2350 移植/验证速查表：从 RP2350 迁到 RP2040：GPIO 与引脚映射（RP2350A (Raspberry Pi Pico 2) · R01-001） |
| [r01-rp2350-porting-002.md](./r01-rp2350-porting-002.md) | 移植/验证 | RP2350 | RP2350 移植/验证速查表：从 RP2350 迁到 RP2040：时钟与延时（Raspberry Pi Pico 2 W · R01-002） |
| [r01-rp2350-porting-003.md](./r01-rp2350-porting-003.md) | 移植/验证 | RP2350 | RP2350 移植/验证速查表：从 RP2040 迁到 RP2350：UART/I2C/SPI 外设（RP2350B · R01-003） |
| [r01-rp2350-porting-004.md](./r01-rp2350-porting-004.md) | 移植/验证 | RP2350 | RP2350 移植/验证速查表：从 RP2040 迁到 STM32F4：中断与定时器（RP2350-Zero · R01-004） |
| [r01-rp2350-porting-005.md](./r01-rp2350-porting-005.md) | 移植/验证 | RP2350 | RP2350 移植/验证速查表：从 RP2350 迁到 RP2040：ADC/PWM 模拟外设（RP2350A (Raspberry Pi Pico 2) · R01-005） |
| [r01-rp2350-toolchain-001.md](./r01-rp2350-toolchain-001.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：Picotool 读写 Flash（RP2350A (Raspberry Pi Pico 2) · R01-001） |
| [r01-rp2350-toolchain-002.md](./r01-rp2350-toolchain-002.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：擦除 Flash（Raspberry Pi Pico 2 W · R01-002） |
| [r01-rp2350-toolchain-003.md](./r01-rp2350-toolchain-003.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：查看产物/信息（RP2350B · R01-003） |
| [r01-rp2350-toolchain-004.md](./r01-rp2350-toolchain-004.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：UF2 烧录（picotool）（RP2350-Zero · R01-004） |
| [r01-rp2350-toolchain-005.md](./r01-rp2350-toolchain-005.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：反汇编/查看符号（RP2350A (Raspberry Pi Pico 2) · R01-005） |
| [r01-rp2350-toolchain-006.md](./r01-rp2350-toolchain-006.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：串口监控（Raspberry Pi Pico 2 W · R01-006） |
| [r01-rp2350-toolchain-007.md](./r01-rp2350-toolchain-007.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：CMake 配置（RP2350B · R01-007） |
| [r01-rp2350-toolchain-008.md](./r01-rp2350-toolchain-008.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：工具链检查（RP2350-Zero · R01-008） |
| [r01-rp2350-toolchain-009.md](./r01-rp2350-toolchain-009.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：查看产物/信息（RP2350A (Raspberry Pi Pico 2) · R01-009） |
| [r01-rp2350-toolchain-010.md](./r01-rp2350-toolchain-010.md) | 工具链命令 | RP2350 | RP2350 工具链命令速查表：CMake 配置（Raspberry Pi Pico 2 W · R01-010） |
| [r01-rp2350-wiring-001.md](./r01-rp2350-wiring-001.md) | 模块接线 | RP2350 | RP2350 模块接线速查表：GPS NEO-6M（RP2350A (Raspberry Pi Pico 2) · R01-001） |
| [r01-rp2350-wiring-002.md](./r01-rp2350-wiring-002.md) | 模块接线 | RP2350 | RP2350 模块接线速查表：MPU6050（Raspberry Pi Pico 2 W · R01-002） |
| [r01-rp2350-wiring-003.md](./r01-rp2350-wiring-003.md) | 模块接线 | RP2350 | RP2350 模块接线速查表：DHT22/DHT11（RP2350B · R01-003） |
| [r01-rp2350-wiring-004.md](./r01-rp2350-wiring-004.md) | 模块接线 | RP2350 | RP2350 模块接线速查表：ST7789 SPI TFT（RP2350-Zero · R01-004） |
| [r01-rp2350-wiring-005.md](./r01-rp2350-wiring-005.md) | 模块接线 | RP2350 | RP2350 模块接线速查表：LED/蜂鸣器（RP2350A (Raspberry Pi Pico 2) · R01-005） |
| [r01-rp2350-wiring-006.md](./r01-rp2350-wiring-006.md) | 模块接线 | RP2350 | RP2350 模块接线速查表：microSD（SPI）（Raspberry Pi Pico 2 W · R01-006） |
| [r01-rp2350-wiring-007.md](./r01-rp2350-wiring-007.md) | 模块接线 | RP2350 | RP2350 模块接线速查表：WS2812B 灯带（RP2350B · R01-007） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 250 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 3 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rp2040 | 150 | 引脚映射 33、外设/寄存器 27、模块接线 18、工具链命令 24、错误码 18、API 对照 18、移植/验证 12 |
| rp2350 | 60 | 引脚映射 13、外设/寄存器 11、模块接线 7、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| rp2040-rp2350-cross | 40 | 引脚映射 9、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-rp2040-pinout-001.md](./r02-rp2040-pinout-001.md) | 引脚映射 | rp2040 | GPIO 输入输出与上下拉 | RP2040 引脚映射速查表：GPIO 输入输出与上下拉（Raspberry Pi Pico · R02-001） |
| [r02-rp2040-pinout-002.md](./r02-rp2040-pinout-002.md) | 引脚映射 | rp2040 | 中断引脚与边沿触发映射 | RP2040 引脚映射速查表：中断引脚与边沿触发映射（Raspberry Pi Pico W · R02-002） |
| [r02-rp2040-pinout-003.md](./r02-rp2040-pinout-003.md) | 引脚映射 | rp2040 | 定时器通道与 PWM 输出引脚 | RP2040 引脚映射速查表：定时器通道与 PWM 输出引脚（Pico WH · R02-003） |
| [r02-rp2040-pinout-004.md](./r02-rp2040-pinout-004.md) | 引脚映射 | rp2040 | GPIO FUNCSEL 复用与调试引脚 | RP2040 引脚映射速查表：GPIO FUNCSEL 复用与调试引脚（RP2040-Zero · R02-004） |
| [r02-rp2040-pinout-005.md](./r02-rp2040-pinout-005.md) | 引脚映射 | rp2040 | 低功耗唤醒引脚 | RP2040 引脚映射速查表：低功耗唤醒引脚（XIAO RP2040 · R02-005） |
| [r02-rp2040-pinout-006.md](./r02-rp2040-pinout-006.md) | 引脚映射 | rp2040 | 启动/Strapping 与复位引脚 | RP2040 引脚映射速查表：启动/Strapping 与复位引脚（Adafruit Feather RP2040 · R02-006） |
| [r02-rp2040-pinout-007.md](./r02-rp2040-pinout-007.md) | 引脚映射 | rp2040 | ADC/模拟输入与参考电压 | RP2040 引脚映射速查表：ADC/模拟输入与参考电压（Raspberry Pi Pico · R02-007） |
| [r02-rp2040-pinout-008.md](./r02-rp2040-pinout-008.md) | 引脚映射 | rp2040 | I2C/SPI/UART 复用引脚 | RP2040 引脚映射速查表：I2C/SPI/UART 复用引脚（Raspberry Pi Pico W · R02-008） |
| [r02-rp2040-pinout-009.md](./r02-rp2040-pinout-009.md) | 引脚映射 | rp2040 | 板载 LED 与按键引脚 | RP2040 引脚映射速查表：板载 LED 与按键引脚（Pico WH · R02-009） |
| [r02-rp2040-pinout-010.md](./r02-rp2040-pinout-010.md) | 引脚映射 | rp2040 | 电源、地与去耦引脚 | RP2040 引脚映射速查表：电源、地与去耦引脚（RP2040-Zero · R02-010） |
| [r02-rp2040-pinout-011.md](./r02-rp2040-pinout-011.md) | 引脚映射 | rp2040 | 晶振与时钟引脚 | RP2040 引脚映射速查表：晶振与时钟引脚（XIAO RP2040 · R02-011） |
| [r02-rp2040-pinout-012.md](./r02-rp2040-pinout-012.md) | 引脚映射 | rp2040 | USB/SWD/JTAG/ISP 调试接口 | RP2040 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Adafruit Feather RP2040 · R02-012） |
| [r02-rp2040-pinout-013.md](./r02-rp2040-pinout-013.md) | 引脚映射 | rp2040 | Flash/PSRAM 占用引脚 | RP2040 引脚映射速查表：Flash/PSRAM 占用引脚（Raspberry Pi Pico · R02-013） |
| [r02-rp2040-pinout-014.md](./r02-rp2040-pinout-014.md) | 引脚映射 | rp2040 | 外部中断引脚优先级与分组 | RP2040 引脚映射速查表：外部中断引脚优先级与分组（Raspberry Pi Pico W · R02-014） |
| [r02-rp2040-pinout-015.md](./r02-rp2040-pinout-015.md) | 引脚映射 | rp2040 | 定时器输入捕获/编码器引脚 | RP2040 引脚映射速查表：定时器输入捕获/编码器引脚（Pico WH · R02-015） |
| [r02-rp2040-pinout-016.md](./r02-rp2040-pinout-016.md) | 引脚映射 | rp2040 | 看门狗与低功耗定时引脚 | RP2040 引脚映射速查表：看门狗与低功耗定时引脚（RP2040-Zero · R02-016） |
| [r02-rp2040-pinout-017.md](./r02-rp2040-pinout-017.md) | 引脚映射 | rp2040 | 电机驱动/舵机 PWM 引脚 | RP2040 引脚映射速查表：电机驱动/舵机 PWM 引脚（XIAO RP2040 · R02-017） |
| [r02-rp2040-pinout-018.md](./r02-rp2040-pinout-018.md) | 引脚映射 | rp2040 | LCD/射频/高速接口占用 | RP2040 引脚映射速查表：LCD/射频/高速接口占用（Adafruit Feather RP2040 · R02-018） |
| [r02-rp2040-pinout-019.md](./r02-rp2040-pinout-019.md) | 引脚映射 | rp2040 | GPIO 驱动能力与电流预算 | RP2040 引脚映射速查表：GPIO 驱动能力与电流预算（Raspberry Pi Pico · R02-019） |
| [r02-rp2040-pinout-020.md](./r02-rp2040-pinout-020.md) | 引脚映射 | rp2040 | 跨封装引脚兼容性 | RP2040 引脚映射速查表：跨封装引脚兼容性（Raspberry Pi Pico W · R02-020） |
| [r02-rp2040-pinout-021.md](./r02-rp2040-pinout-021.md) | 引脚映射 | rp2040 | GPIO 输入输出与上下拉 | RP2040 引脚映射速查表：GPIO 输入输出与上下拉（Pico WH · R02-021） |
| [r02-rp2040-pinout-022.md](./r02-rp2040-pinout-022.md) | 引脚映射 | rp2040 | 中断引脚与边沿触发映射 | RP2040 引脚映射速查表：中断引脚与边沿触发映射（RP2040-Zero · R02-022） |
| [r02-rp2040-pinout-023.md](./r02-rp2040-pinout-023.md) | 引脚映射 | rp2040 | 定时器通道与 PWM 输出引脚 | RP2040 引脚映射速查表：定时器通道与 PWM 输出引脚（XIAO RP2040 · R02-023） |
| [r02-rp2040-pinout-024.md](./r02-rp2040-pinout-024.md) | 引脚映射 | rp2040 | GPIO FUNCSEL 复用与调试引脚 | RP2040 引脚映射速查表：GPIO FUNCSEL 复用与调试引脚（Adafruit Feather RP2040 · R02-024） |
| [r02-rp2040-pinout-025.md](./r02-rp2040-pinout-025.md) | 引脚映射 | rp2040 | 低功耗唤醒引脚 | RP2040 引脚映射速查表：低功耗唤醒引脚（Raspberry Pi Pico · R02-025） |
| [r02-rp2040-pinout-026.md](./r02-rp2040-pinout-026.md) | 引脚映射 | rp2040 | 启动/Strapping 与复位引脚 | RP2040 引脚映射速查表：启动/Strapping 与复位引脚（Raspberry Pi Pico W · R02-026） |
| [r02-rp2040-pinout-027.md](./r02-rp2040-pinout-027.md) | 引脚映射 | rp2040 | ADC/模拟输入与参考电压 | RP2040 引脚映射速查表：ADC/模拟输入与参考电压（Pico WH · R02-027） |
| [r02-rp2040-pinout-028.md](./r02-rp2040-pinout-028.md) | 引脚映射 | rp2040 | I2C/SPI/UART 复用引脚 | RP2040 引脚映射速查表：I2C/SPI/UART 复用引脚（RP2040-Zero · R02-028） |
| [r02-rp2040-pinout-029.md](./r02-rp2040-pinout-029.md) | 引脚映射 | rp2040 | 板载 LED 与按键引脚 | RP2040 引脚映射速查表：板载 LED 与按键引脚（XIAO RP2040 · R02-029） |
| [r02-rp2040-pinout-030.md](./r02-rp2040-pinout-030.md) | 引脚映射 | rp2040 | 电源、地与去耦引脚 | RP2040 引脚映射速查表：电源、地与去耦引脚（Adafruit Feather RP2040 · R02-030） |
| [r02-rp2040-pinout-031.md](./r02-rp2040-pinout-031.md) | 引脚映射 | rp2040 | 晶振与时钟引脚 | RP2040 引脚映射速查表：晶振与时钟引脚（Raspberry Pi Pico · R02-031） |
| [r02-rp2040-pinout-032.md](./r02-rp2040-pinout-032.md) | 引脚映射 | rp2040 | USB/SWD/JTAG/ISP 调试接口 | RP2040 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Raspberry Pi Pico W · R02-032） |
| [r02-rp2040-pinout-033.md](./r02-rp2040-pinout-033.md) | 引脚映射 | rp2040 | Flash/PSRAM 占用引脚 | RP2040 引脚映射速查表：Flash/PSRAM 占用引脚（Pico WH · R02-033） |
| [r02-rp2040-periph-001.md](./r02-rp2040-periph-001.md) | 外设/寄存器 | rp2040 | PWM slice 通道 CC/TOP 寄存器 | RP2040 外设/寄存器速查表：PWM slice 通道 CC/TOP 寄存器（Raspberry Pi Pico · R02-001） |
| [r02-rp2040-periph-002.md](./r02-rp2040-periph-002.md) | 外设/寄存器 | rp2040 | PWM 同步与故障保护边界 | RP2040 外设/寄存器速查表：PWM 同步与故障保护边界（Raspberry Pi Pico W · R02-002） |
| [r02-rp2040-periph-003.md](./r02-rp2040-periph-003.md) | 外设/寄存器 | rp2040 | 低功耗模式与唤醒寄存器 | RP2040 外设/寄存器速查表：低功耗模式与唤醒寄存器（Pico WH · R02-003） |
| [r02-rp2040-periph-004.md](./r02-rp2040-periph-004.md) | 外设/寄存器 | rp2040 | watchdog CTRL/TICK/LOAD 寄存器 | RP2040 外设/寄存器速查表：watchdog CTRL/TICK/LOAD 寄存器（RP2040-Zero · R02-004） |
| [r02-rp2040-periph-005.md](./r02-rp2040-periph-005.md) | 外设/寄存器 | rp2040 | 外设时钟使能与复位 | RP2040 外设/寄存器速查表：外设时钟使能与复位（XIAO RP2040 · R02-005） |
| [r02-rp2040-periph-006.md](./r02-rp2040-periph-006.md) | 外设/寄存器 | rp2040 | IO_BANK0 FUNCSEL 复用寄存器 | RP2040 外设/寄存器速查表：IO_BANK0 FUNCSEL 复用寄存器（Adafruit Feather RP2040 · R02-006） |
| [r02-rp2040-periph-007.md](./r02-rp2040-periph-007.md) | 外设/寄存器 | rp2040 | PIO 输入捕获与正交解码 | RP2040 外设/寄存器速查表：PIO 输入捕获与正交解码（Raspberry Pi Pico · R02-007） |
| [r02-rp2040-periph-008.md](./r02-rp2040-periph-008.md) | 外设/寄存器 | rp2040 | ADC/比较器触发与采样寄存器 | RP2040 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Raspberry Pi Pico W · R02-008） |
| [r02-rp2040-periph-009.md](./r02-rp2040-periph-009.md) | 外设/寄存器 | rp2040 | AON timer/POWMAN 低功耗寄存器 | RP2040 外设/寄存器速查表：AON timer/POWMAN 低功耗寄存器（Pico WH · R02-009） |
| [r02-rp2040-periph-010.md](./r02-rp2040-periph-010.md) | 外设/寄存器 | rp2040 | DREQ/PIO 与定时器联动 | RP2040 外设/寄存器速查表：DREQ/PIO 与定时器联动（RP2040-Zero · R02-010） |
| [r02-rp2040-periph-011.md](./r02-rp2040-periph-011.md) | 外设/寄存器 | rp2040 | 中断优先级与向量表配置 | RP2040 外设/寄存器速查表：中断优先级与向量表配置（XIAO RP2040 · R02-011） |
| [r02-rp2040-periph-012.md](./r02-rp2040-periph-012.md) | 外设/寄存器 | rp2040 | 复位源/启动配置/BOOT 寄存器 | RP2040 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Adafruit Feather RP2040 · R02-012） |
| [r02-rp2040-periph-013.md](./r02-rp2040-periph-013.md) | 外设/寄存器 | rp2040 | 调试寄存器与断点观测 | RP2040 外设/寄存器速查表：调试寄存器与断点观测（Raspberry Pi Pico · R02-013） |
| [r02-rp2040-periph-014.md](./r02-rp2040-periph-014.md) | 外设/寄存器 | rp2040 | GPIO 原子置位/翻转寄存器 | RP2040 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（Raspberry Pi Pico W · R02-014） |
| [r02-rp2040-periph-015.md](./r02-rp2040-periph-015.md) | 外设/寄存器 | rp2040 | 寄存器读写宽度与保留位 | RP2040 外设/寄存器速查表：寄存器读写宽度与保留位（Pico WH · R02-015） |
| [r02-rp2040-periph-016.md](./r02-rp2040-periph-016.md) | 外设/寄存器 | rp2040 | GPIO 模式与数据寄存器 | RP2040 外设/寄存器速查表：GPIO 模式与数据寄存器（RP2040-Zero · R02-016） |
| [r02-rp2040-periph-017.md](./r02-rp2040-periph-017.md) | 外设/寄存器 | rp2040 | 上下拉/开漏/驱动强度配置 | RP2040 外设/寄存器速查表：上下拉/开漏/驱动强度配置（XIAO RP2040 · R02-017） |
| [r02-rp2040-periph-018.md](./r02-rp2040-periph-018.md) | 外设/寄存器 | rp2040 | GPIO 中断使能与标志清除 | RP2040 外设/寄存器速查表：GPIO 中断使能与标志清除（Adafruit Feather RP2040 · R02-018） |
| [r02-rp2040-periph-019.md](./r02-rp2040-periph-019.md) | 外设/寄存器 | rp2040 | IO_BANK0 IRQ 与中断路由 | RP2040 外设/寄存器速查表：IO_BANK0 IRQ 与中断路由（Raspberry Pi Pico · R02-019） |
| [r02-rp2040-periph-020.md](./r02-rp2040-periph-020.md) | 外设/寄存器 | rp2040 | hardware_timer/alarm 与 PWM slice 配置 | RP2040 外设/寄存器速查表：hardware_timer/alarm 与 PWM slice 配置（Raspberry Pi Pico W · R02-020） |
| [r02-rp2040-periph-021.md](./r02-rp2040-periph-021.md) | 外设/寄存器 | rp2040 | PWM slice 通道 CC/TOP 寄存器 | RP2040 外设/寄存器速查表：PWM slice 通道 CC/TOP 寄存器（Pico WH · R02-021） |
| [r02-rp2040-periph-022.md](./r02-rp2040-periph-022.md) | 外设/寄存器 | rp2040 | PWM 同步与故障保护边界 | RP2040 外设/寄存器速查表：PWM 同步与故障保护边界（RP2040-Zero · R02-022） |
| [r02-rp2040-periph-023.md](./r02-rp2040-periph-023.md) | 外设/寄存器 | rp2040 | 低功耗模式与唤醒寄存器 | RP2040 外设/寄存器速查表：低功耗模式与唤醒寄存器（XIAO RP2040 · R02-023） |
| [r02-rp2040-periph-024.md](./r02-rp2040-periph-024.md) | 外设/寄存器 | rp2040 | watchdog CTRL/TICK/LOAD 寄存器 | RP2040 外设/寄存器速查表：watchdog CTRL/TICK/LOAD 寄存器（Adafruit Feather RP2040 · R02-024） |
| [r02-rp2040-periph-025.md](./r02-rp2040-periph-025.md) | 外设/寄存器 | rp2040 | 外设时钟使能与复位 | RP2040 外设/寄存器速查表：外设时钟使能与复位（Raspberry Pi Pico · R02-025） |
| [r02-rp2040-periph-026.md](./r02-rp2040-periph-026.md) | 外设/寄存器 | rp2040 | IO_BANK0 FUNCSEL 复用寄存器 | RP2040 外设/寄存器速查表：IO_BANK0 FUNCSEL 复用寄存器（Raspberry Pi Pico W · R02-026） |
| [r02-rp2040-periph-027.md](./r02-rp2040-periph-027.md) | 外设/寄存器 | rp2040 | PIO 输入捕获与正交解码 | RP2040 外设/寄存器速查表：PIO 输入捕获与正交解码（Pico WH · R02-027） |
| [r02-rp2040-wiring-001.md](./r02-rp2040-wiring-001.md) | 模块接线 | rp2040 | 光敏/LDR 与 ADC 分压 | RP2040 模块接线速查表：光敏/LDR 与 ADC 分压（Raspberry Pi Pico · R02-001） |
| [r02-rp2040-wiring-002.md](./r02-rp2040-wiring-002.md) | 模块接线 | rp2040 | 1-Wire DS18B20 温度传感器 | RP2040 模块接线速查表：1-Wire DS18B20 温度传感器（Raspberry Pi Pico W · R02-002） |
| [r02-rp2040-wiring-003.md](./r02-rp2040-wiring-003.md) | 模块接线 | rp2040 | 电机驱动 A4988/TB6612 | RP2040 模块接线速查表：电机驱动 A4988/TB6612（Pico WH · R02-003） |
| [r02-rp2040-wiring-004.md](./r02-rp2040-wiring-004.md) | 模块接线 | rp2040 | 旋转编码器 + 定时器正交解码 | RP2040 模块接线速查表：旋转编码器 + 定时器正交解码（RP2040-Zero · R02-004） |
| [r02-rp2040-wiring-005.md](./r02-rp2040-wiring-005.md) | 模块接线 | rp2040 | 中断按键与低功耗唤醒 | RP2040 模块接线速查表：中断按键与低功耗唤醒（XIAO RP2040 · R02-005） |
| [r02-rp2040-wiring-006.md](./r02-rp2040-wiring-006.md) | 模块接线 | rp2040 | 多模块共地与电源分配 | RP2040 模块接线速查表：多模块共地与电源分配（Adafruit Feather RP2040 · R02-006） |
| [r02-rp2040-wiring-007.md](./r02-rp2040-wiring-007.md) | 模块接线 | rp2040 | 电平转换 3.3V/5V 模块 | RP2040 模块接线速查表：电平转换 3.3V/5V 模块（Raspberry Pi Pico · R02-007） |
| [r02-rp2040-wiring-008.md](./r02-rp2040-wiring-008.md) | 模块接线 | rp2040 | 看门狗复位与外部复位电路 | RP2040 模块接线速查表：看门狗复位与外部复位电路（Raspberry Pi Pico W · R02-008） |
| [r02-rp2040-wiring-009.md](./r02-rp2040-wiring-009.md) | 模块接线 | rp2040 | 模拟传感器 I2C/SPI 读取 | RP2040 模块接线速查表：模拟传感器 I2C/SPI 读取（Pico WH · R02-009） |
| [r02-rp2040-wiring-010.md](./r02-rp2040-wiring-010.md) | 模块接线 | rp2040 | RTC/时钟模块与唤醒接线 | RP2040 模块接线速查表：RTC/时钟模块与唤醒接线（RP2040-Zero · R02-010） |
| [r02-rp2040-wiring-011.md](./r02-rp2040-wiring-011.md) | 模块接线 | rp2040 | 按键上拉与硬件去抖 | RP2040 模块接线速查表：按键上拉与硬件去抖（XIAO RP2040 · R02-011） |
| [r02-rp2040-wiring-012.md](./r02-rp2040-wiring-012.md) | 模块接线 | rp2040 | 旋转编码器 EC11 接线 | RP2040 模块接线速查表：旋转编码器 EC11 接线（Adafruit Feather RP2040 · R02-012） |
| [r02-rp2040-wiring-013.md](./r02-rp2040-wiring-013.md) | 模块接线 | rp2040 | PWM 调光 LED/三极管驱动 | RP2040 模块接线速查表：PWM 调光 LED/三极管驱动（Raspberry Pi Pico · R02-013） |
| [r02-rp2040-wiring-014.md](./r02-rp2040-wiring-014.md) | 模块接线 | rp2040 | 舵机 SG90/MG996R 供电与 PWM | RP2040 模块接线速查表：舵机 SG90/MG996R 供电与 PWM（Raspberry Pi Pico W · R02-014） |
| [r02-rp2040-wiring-015.md](./r02-rp2040-wiring-015.md) | 模块接线 | rp2040 | 无源/有源蜂鸣器驱动 | RP2040 模块接线速查表：无源/有源蜂鸣器驱动（Pico WH · R02-015） |
| [r02-rp2040-wiring-016.md](./r02-rp2040-wiring-016.md) | 模块接线 | rp2040 | 继电器/电磁阀驱动与续流 | RP2040 模块接线速查表：继电器/电磁阀驱动与续流（RP2040-Zero · R02-016） |
| [r02-rp2040-wiring-017.md](./r02-rp2040-wiring-017.md) | 模块接线 | rp2040 | I2C OLED 显示模块 | RP2040 模块接线速查表：I2C OLED 显示模块（XIAO RP2040 · R02-017） |
| [r02-rp2040-wiring-018.md](./r02-rp2040-wiring-018.md) | 模块接线 | rp2040 | SPI TFT/OLED 接线 | RP2040 模块接线速查表：SPI TFT/OLED 接线（Adafruit Feather RP2040 · R02-018） |
| [r02-rp2040-toolchain-001.md](./r02-rp2040-toolchain-001.md) | 工具链命令 | rp2040 | CMake/Kconfig 配置 | RP2040 工具链命令速查表：CMake/Kconfig 配置（Raspberry Pi Pico · R02-001） |
| [r02-rp2040-toolchain-002.md](./r02-rp2040-toolchain-002.md) | 工具链命令 | rp2040 | OpenOCD/GDB 脚本 | RP2040 工具链命令速查表：OpenOCD/GDB 脚本（Raspberry Pi Pico W · R02-002） |
| [r02-rp2040-toolchain-003.md](./r02-rp2040-toolchain-003.md) | 工具链命令 | rp2040 | USB/串口设备权限排查 | RP2040 工具链命令速查表：USB/串口设备权限排查（Pico WH · R02-003） |
| [r02-rp2040-toolchain-004.md](./r02-rp2040-toolchain-004.md) | 工具链命令 | rp2040 | 批量编译与复现构建 | RP2040 工具链命令速查表：批量编译与复现构建（RP2040-Zero · R02-004） |
| [r02-rp2040-toolchain-005.md](./r02-rp2040-toolchain-005.md) | 工具链命令 | rp2040 | 迁移后的工具链切换 | RP2040 工具链命令速查表：迁移后的工具链切换（XIAO RP2040 · R02-005） |
| [r02-rp2040-toolchain-006.md](./r02-rp2040-toolchain-006.md) | 工具链命令 | rp2040 | SDK 安装与版本检查 | RP2040 工具链命令速查表：SDK 安装与版本检查（Adafruit Feather RP2040 · R02-006） |
| [r02-rp2040-toolchain-007.md](./r02-rp2040-toolchain-007.md) | 工具链命令 | rp2040 | 目标芯片/板级选择 | RP2040 工具链命令速查表：目标芯片/板级选择（Raspberry Pi Pico · R02-007） |
| [r02-rp2040-toolchain-008.md](./r02-rp2040-toolchain-008.md) | 工具链命令 | rp2040 | 构建与编译命令 | RP2040 工具链命令速查表：构建与编译命令（Raspberry Pi Pico W · R02-008） |
| [r02-rp2040-toolchain-009.md](./r02-rp2040-toolchain-009.md) | 工具链命令 | rp2040 | 烧录与下载命令 | RP2040 工具链命令速查表：烧录与下载命令（Pico WH · R02-009） |
| [r02-rp2040-toolchain-010.md](./r02-rp2040-toolchain-010.md) | 工具链命令 | rp2040 | 调试器连接与 GDB | RP2040 工具链命令速查表：调试器连接与 GDB（RP2040-Zero · R02-010） |
| [r02-rp2040-toolchain-011.md](./r02-rp2040-toolchain-011.md) | 工具链命令 | rp2040 | GPIO/寄存器查看命令 | RP2040 工具链命令速查表：GPIO/寄存器查看命令（XIAO RP2040 · R02-011） |
| [r02-rp2040-toolchain-012.md](./r02-rp2040-toolchain-012.md) | 工具链命令 | rp2040 | 构建产物大小分析 | RP2040 工具链命令速查表：构建产物大小分析（Adafruit Feather RP2040 · R02-012） |
| [r02-rp2040-toolchain-013.md](./r02-rp2040-toolchain-013.md) | 工具链命令 | rp2040 | 配置菜单与宏开关 | RP2040 工具链命令速查表：配置菜单与宏开关（Raspberry Pi Pico · R02-013） |
| [r02-rp2040-toolchain-014.md](./r02-rp2040-toolchain-014.md) | 工具链命令 | rp2040 | 串口监视与日志过滤 | RP2040 工具链命令速查表：串口监视与日志过滤（Raspberry Pi Pico W · R02-014） |
| [r02-rp2040-toolchain-015.md](./r02-rp2040-toolchain-015.md) | 工具链命令 | rp2040 | 单元测试与静态检查命令 | RP2040 工具链命令速查表：单元测试与静态检查命令（Pico WH · R02-015） |
| [r02-rp2040-toolchain-016.md](./r02-rp2040-toolchain-016.md) | 工具链命令 | rp2040 | 固件签名/校验与回读 | RP2040 工具链命令速查表：固件签名/校验与回读（RP2040-Zero · R02-016） |
| [r02-rp2040-toolchain-017.md](./r02-rp2040-toolchain-017.md) | 工具链命令 | rp2040 | 熔丝/选项字节/BOOT 配置 | RP2040 工具链命令速查表：熔丝/选项字节/BOOT 配置（XIAO RP2040 · R02-017） |
| [r02-rp2040-toolchain-018.md](./r02-rp2040-toolchain-018.md) | 工具链命令 | rp2040 | 时钟/定时器波形观测 | RP2040 工具链命令速查表：时钟/定时器波形观测（Adafruit Feather RP2040 · R02-018） |
| [r02-rp2040-toolchain-019.md](./r02-rp2040-toolchain-019.md) | 工具链命令 | rp2040 | 低功耗电流测量命令 | RP2040 工具链命令速查表：低功耗电流测量命令（Raspberry Pi Pico · R02-019） |
| [r02-rp2040-toolchain-020.md](./r02-rp2040-toolchain-020.md) | 工具链命令 | rp2040 | 链接脚本/内存布局检查 | RP2040 工具链命令速查表：链接脚本/内存布局检查（Raspberry Pi Pico W · R02-020） |
| [r02-rp2040-toolchain-021.md](./r02-rp2040-toolchain-021.md) | 工具链命令 | rp2040 | CMake/Kconfig 配置 | RP2040 工具链命令速查表：CMake/Kconfig 配置（Pico WH · R02-021） |
| [r02-rp2040-toolchain-022.md](./r02-rp2040-toolchain-022.md) | 工具链命令 | rp2040 | OpenOCD/GDB 脚本 | RP2040 工具链命令速查表：OpenOCD/GDB 脚本（RP2040-Zero · R02-022） |
| [r02-rp2040-toolchain-023.md](./r02-rp2040-toolchain-023.md) | 工具链命令 | rp2040 | USB/串口设备权限排查 | RP2040 工具链命令速查表：USB/串口设备权限排查（XIAO RP2040 · R02-023） |
| [r02-rp2040-toolchain-024.md](./r02-rp2040-toolchain-024.md) | 工具链命令 | rp2040 | 批量编译与复现构建 | RP2040 工具链命令速查表：批量编译与复现构建（Adafruit Feather RP2040 · R02-024） |
| [r02-rp2040-error-001.md](./r02-rp2040-error-001.md) | 错误码 | rp2040 | panic/崩溃与栈溢出 | RP2040 错误码速查表：panic/崩溃与栈溢出（Raspberry Pi Pico · R02-001） |
| [r02-rp2040-error-002.md](./r02-rp2040-error-002.md) | 错误码 | rp2040 | GPIO 输出无效/引脚占用 | RP2040 错误码速查表：GPIO 输出无效/引脚占用（Raspberry Pi Pico W · R02-002） |
| [r02-rp2040-error-003.md](./r02-rp2040-error-003.md) | 错误码 | rp2040 | 中断不进与中断风暴 | RP2040 错误码速查表：中断不进与中断风暴（Pico WH · R02-003） |
| [r02-rp2040-error-004.md](./r02-rp2040-error-004.md) | 错误码 | rp2040 | 定时器/PWM 无输出 | RP2040 错误码速查表：定时器/PWM 无输出（RP2040-Zero · R02-004） |
| [r02-rp2040-error-005.md](./r02-rp2040-error-005.md) | 错误码 | rp2040 | 时钟/波特率偏差 | RP2040 错误码速查表：时钟/波特率偏差（XIAO RP2040 · R02-005） |
| [r02-rp2040-error-006.md](./r02-rp2040-error-006.md) | 错误码 | rp2040 | 低功耗无法唤醒/电流偏高 | RP2040 错误码速查表：低功耗无法唤醒/电流偏高（Adafruit Feather RP2040 · R02-006） |
| [r02-rp2040-error-007.md](./r02-rp2040-error-007.md) | 错误码 | rp2040 | 看门狗复位循环 | RP2040 错误码速查表：看门狗复位循环（Raspberry Pi Pico · R02-007） |
| [r02-rp2040-error-008.md](./r02-rp2040-error-008.md) | 错误码 | rp2040 | 烧录/下载连接失败 | RP2040 错误码速查表：烧录/下载连接失败（Raspberry Pi Pico W · R02-008） |
| [r02-rp2040-error-009.md](./r02-rp2040-error-009.md) | 错误码 | rp2040 | Flash/FRAM/EEPROM 读写错误 | RP2040 错误码速查表：Flash/FRAM/EEPROM 读写错误（Pico WH · R02-009） |
| [r02-rp2040-error-010.md](./r02-rp2040-error-010.md) | 错误码 | rp2040 | I2C/SPI 通信 NACK/超时 | RP2040 错误码速查表：I2C/SPI 通信 NACK/超时（RP2040-Zero · R02-010） |
| [r02-rp2040-error-011.md](./r02-rp2040-error-011.md) | 错误码 | rp2040 | ADC/模拟采样异常 | RP2040 错误码速查表：ADC/模拟采样异常（XIAO RP2040 · R02-011） |
| [r02-rp2040-error-012.md](./r02-rp2040-error-012.md) | 错误码 | rp2040 | 编译/链接错误 | RP2040 错误码速查表：编译/链接错误（Adafruit Feather RP2040 · R02-012） |
| [r02-rp2040-error-013.md](./r02-rp2040-error-013.md) | 错误码 | rp2040 | 版本/芯片/板级不匹配 | RP2040 错误码速查表：版本/芯片/板级不匹配（Raspberry Pi Pico · R02-013） |
| [r02-rp2040-error-014.md](./r02-rp2040-error-014.md) | 错误码 | rp2040 | 引脚复用/约束冲突 | RP2040 错误码速查表：引脚复用/约束冲突（Raspberry Pi Pico W · R02-014） |
| [r02-rp2040-error-015.md](./r02-rp2040-error-015.md) | 错误码 | rp2040 | 启动/BOOT/复位异常 | RP2040 错误码速查表：启动/BOOT/复位异常（Pico WH · R02-015） |
| [r02-rp2040-error-016.md](./r02-rp2040-error-016.md) | 错误码 | rp2040 | USB 枚举/下载失败 | RP2040 错误码速查表：USB 枚举/下载失败（RP2040-Zero · R02-016） |
| [r02-rp2040-error-017.md](./r02-rp2040-error-017.md) | 错误码 | rp2040 | DMA/缓存一致性错误 | RP2040 错误码速查表：DMA/缓存一致性错误（XIAO RP2040 · R02-017） |
| [r02-rp2040-error-018.md](./r02-rp2040-error-018.md) | 错误码 | rp2040 | 调试连接失败/芯片锁 | RP2040 错误码速查表：调试连接失败/芯片锁（Adafruit Feather RP2040 · R02-018） |
| [r02-rp2040-api-001.md](./r02-rp2040-api-001.md) | API 对照 | rp2040 | 低功耗进入与唤醒 API | RP2040 API 对照速查表：低功耗进入与唤醒 API（Raspberry Pi Pico · R02-001） |
| [r02-rp2040-api-002.md](./r02-rp2040-api-002.md) | API 对照 | rp2040 | 看门狗 API | RP2040 API 对照速查表：看门狗 API（Raspberry Pi Pico W · R02-002） |
| [r02-rp2040-api-003.md](./r02-rp2040-api-003.md) | API 对照 | rp2040 | RTC/低功耗定时 API | RP2040 API 对照速查表：RTC/低功耗定时 API（Pico WH · R02-003） |
| [r02-rp2040-api-004.md](./r02-rp2040-api-004.md) | API 对照 | rp2040 | 外设时钟配置 API | RP2040 API 对照速查表：外设时钟配置 API（RP2040-Zero · R02-004） |
| [r02-rp2040-api-005.md](./r02-rp2040-api-005.md) | API 对照 | rp2040 | GPIO 复用/引脚配置 API | RP2040 API 对照速查表：GPIO 复用/引脚配置 API（XIAO RP2040 · R02-005） |
| [r02-rp2040-api-006.md](./r02-rp2040-api-006.md) | API 对照 | rp2040 | NVIC/IRQ 优先级 API | RP2040 API 对照速查表：NVIC/IRQ 优先级 API（Adafruit Feather RP2040 · R02-006） |
| [r02-rp2040-api-007.md](./r02-rp2040-api-007.md) | API 对照 | rp2040 | 延时/系统时基 API | RP2040 API 对照速查表：延时/系统时基 API（Raspberry Pi Pico · R02-007） |
| [r02-rp2040-api-008.md](./r02-rp2040-api-008.md) | API 对照 | rp2040 | ADC 触发定时器 API | RP2040 API 对照速查表：ADC 触发定时器 API（Raspberry Pi Pico W · R02-008） |
| [r02-rp2040-api-009.md](./r02-rp2040-api-009.md) | API 对照 | rp2040 | DMA 与定时器联动 API | RP2040 API 对照速查表：DMA 与定时器联动 API（Pico WH · R02-009） |
| [r02-rp2040-api-010.md](./r02-rp2040-api-010.md) | API 对照 | rp2040 | 错误处理/返回码 API | RP2040 API 对照速查表：错误处理/返回码 API（RP2040-Zero · R02-010） |
| [r02-rp2040-api-011.md](./r02-rp2040-api-011.md) | API 对照 | rp2040 | 不同 SDK 版本 API 差异 | RP2040 API 对照速查表：不同 SDK 版本 API 差异（XIAO RP2040 · R02-011） |
| [r02-rp2040-api-012.md](./r02-rp2040-api-012.md) | API 对照 | rp2040 | 轮询 vs 中断 vs DMA 选择 | RP2040 API 对照速查表：轮询 vs 中断 vs DMA 选择（Adafruit Feather RP2040 · R02-012） |
| [r02-rp2040-api-013.md](./r02-rp2040-api-013.md) | API 对照 | rp2040 | RTOS/多核任务与 ISR 协作 | RP2040 API 对照速查表：RTOS/多核任务与 ISR 协作（Raspberry Pi Pico · R02-013） |
| [r02-rp2040-api-014.md](./r02-rp2040-api-014.md) | API 对照 | rp2040 | 裸机/Arduino/MicroPython API 对照 | RP2040 API 对照速查表：裸机/Arduino/MicroPython API 对照（Raspberry Pi Pico W · R02-014） |
| [r02-rp2040-api-015.md](./r02-rp2040-api-015.md) | API 对照 | rp2040 | 低功耗状态机与外设恢复 API | RP2040 API 对照速查表：低功耗状态机与外设恢复 API（Pico WH · R02-015） |
| [r02-rp2040-api-016.md](./r02-rp2040-api-016.md) | API 对照 | rp2040 | GPIO 初始化与读写 API | RP2040 API 对照速查表：GPIO 初始化与读写 API（RP2040-Zero · R02-016） |
| [r02-rp2040-api-017.md](./r02-rp2040-api-017.md) | API 对照 | rp2040 | GPIO IRQ 注册与回调 | RP2040 API 对照速查表：GPIO IRQ 注册与回调（XIAO RP2040 · R02-017） |
| [r02-rp2040-api-018.md](./r02-rp2040-api-018.md) | API 对照 | rp2040 | 定时器基础定时 API | RP2040 API 对照速查表：定时器基础定时 API（Adafruit Feather RP2040 · R02-018） |
| [r02-rp2040-porting-001.md](./r02-rp2040-porting-001.md) | 移植/验证 | rp2040 | 引脚复用与启动约束迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——引脚复用与启动约束迁移（nRF52 → RP2040 · R02-001） |
| [r02-rp2040-porting-002.md](./r02-rp2040-porting-002.md) | 移植/验证 | rp2040 | RTOS/SDK 适配迁移 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——RTOS/SDK 适配迁移（STM32F4 → RP2040 · R02-002） |
| [r02-rp2040-porting-003.md](./r02-rp2040-porting-003.md) | 移植/验证 | rp2040 | 调试引脚与烧录接口迁移 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——调试引脚与烧录接口迁移（ESP32-S3 → RP2040 · R02-003） |
| [r02-rp2040-porting-004.md](./r02-rp2040-porting-004.md) | 移植/验证 | rp2040 | RTC/低功耗定时迁移 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——RTC/低功耗定时迁移（STM32F4 → RP2040 · R02-004） |
| [r02-rp2040-porting-005.md](./r02-rp2040-porting-005.md) | 移植/验证 | rp2040 | ADC/比较器迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——ADC/比较器迁移（nRF52 → RP2040 · R02-005） |
| [r02-rp2040-porting-006.md](./r02-rp2040-porting-006.md) | 移植/验证 | rp2040 | DMA/缓存一致性迁移 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——DMA/缓存一致性迁移（STM32F4 → RP2040 · R02-006） |
| [r02-rp2040-porting-007.md](./r02-rp2040-porting-007.md) | 移植/验证 | rp2040 | 错误码/日志语义迁移 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——错误码/日志语义迁移（STM32F4 → RP2040 · R02-007） |
| [r02-rp2040-porting-008.md](./r02-rp2040-porting-008.md) | 移植/验证 | rp2040 | 看门狗/复位源迁移 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——看门狗/复位源迁移（RP2350 → RP2040 · R02-008） |
| [r02-rp2040-porting-009.md](./r02-rp2040-porting-009.md) | 移植/验证 | rp2040 | 定时精度与分频迁移 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——定时精度与分频迁移（RP2350 → RP2040 · R02-009） |
| [r02-rp2040-porting-010.md](./r02-rp2040-porting-010.md) | 移植/验证 | rp2040 | 量产与可制造性迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——量产与可制造性迁移（nRF52 → RP2040 · R02-010） |
| [r02-rp2040-porting-011.md](./r02-rp2040-porting-011.md) | 移植/验证 | rp2040 | GPIO 与引脚映射迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——GPIO 与引脚映射迁移（nRF52 → RP2040 · R02-011） |
| [r02-rp2040-porting-012.md](./r02-rp2040-porting-012.md) | 移植/验证 | rp2040 | 中断控制器与回调迁移 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——中断控制器与回调迁移（RP2350 → RP2040 · R02-012） |
| [r02-rp2040-rp2350-cross-pinout-001.md](./r02-rp2040-rp2350-cross-pinout-001.md) | 引脚映射 | rp2040-rp2350-cross | GPIO 输入输出与上下拉 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：GPIO 输入输出与上下拉（RP2040 ↔ RP2350 · R02-001） |
| [r02-rp2040-rp2350-cross-pinout-002.md](./r02-rp2040-rp2350-cross-pinout-002.md) | 引脚映射 | rp2040-rp2350-cross | 中断引脚与边沿触发映射 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：中断引脚与边沿触发映射（RP2040 ↔ RP2350 · R02-002） |
| [r02-rp2040-rp2350-cross-pinout-003.md](./r02-rp2040-rp2350-cross-pinout-003.md) | 引脚映射 | rp2040-rp2350-cross | 定时器通道与 PWM 输出引脚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：定时器通道与 PWM 输出引脚（RP2040 ↔ RP2350 · R02-003） |
| [r02-rp2040-rp2350-cross-pinout-004.md](./r02-rp2040-rp2350-cross-pinout-004.md) | 引脚映射 | rp2040-rp2350-cross | GPIO FUNCSEL 复用与调试引脚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：GPIO FUNCSEL 复用与调试引脚（RP2040 ↔ RP2350 · R02-004） |
| [r02-rp2040-rp2350-cross-pinout-005.md](./r02-rp2040-rp2350-cross-pinout-005.md) | 引脚映射 | rp2040-rp2350-cross | 低功耗唤醒引脚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：低功耗唤醒引脚（RP2040 ↔ RP2350 · R02-005） |
| [r02-rp2040-rp2350-cross-pinout-006.md](./r02-rp2040-rp2350-cross-pinout-006.md) | 引脚映射 | rp2040-rp2350-cross | 启动/Strapping 与复位引脚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：启动/Strapping 与复位引脚（RP2040 ↔ RP2350 · R02-006） |
| [r02-rp2040-rp2350-cross-pinout-007.md](./r02-rp2040-rp2350-cross-pinout-007.md) | 引脚映射 | rp2040-rp2350-cross | ADC/模拟输入与参考电压 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：ADC/模拟输入与参考电压（RP2040 ↔ RP2350 · R02-007） |
| [r02-rp2040-rp2350-cross-pinout-008.md](./r02-rp2040-rp2350-cross-pinout-008.md) | 引脚映射 | rp2040-rp2350-cross | I2C/SPI/UART 复用引脚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：I2C/SPI/UART 复用引脚（RP2040 ↔ RP2350 · R02-008） |
| [r02-rp2040-rp2350-cross-pinout-009.md](./r02-rp2040-rp2350-cross-pinout-009.md) | 引脚映射 | rp2040-rp2350-cross | 板载 LED 与按键引脚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：板载 LED 与按键引脚（RP2040 ↔ RP2350 · R02-009） |
| [r02-rp2040-rp2350-cross-periph-001.md](./r02-rp2040-rp2350-cross-periph-001.md) | 外设/寄存器 | rp2040-rp2350-cross | PWM slice 通道 CC/TOP 寄存器 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PWM slice 通道 CC/TOP 寄存器（RP2040 ↔ RP2350 · R02-001） |
| [r02-rp2040-rp2350-cross-periph-002.md](./r02-rp2040-rp2350-cross-periph-002.md) | 外设/寄存器 | rp2040-rp2350-cross | PWM 同步与故障保护边界 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PWM 同步与故障保护边界（RP2040 ↔ RP2350 · R02-002） |
| [r02-rp2040-rp2350-cross-periph-003.md](./r02-rp2040-rp2350-cross-periph-003.md) | 外设/寄存器 | rp2040-rp2350-cross | 低功耗模式与唤醒寄存器 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：低功耗模式与唤醒寄存器（RP2040 ↔ RP2350 · R02-003） |
| [r02-rp2040-rp2350-cross-periph-004.md](./r02-rp2040-rp2350-cross-periph-004.md) | 外设/寄存器 | rp2040-rp2350-cross | watchdog CTRL/TICK/LOAD 寄存器 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：watchdog CTRL/TICK/LOAD 寄存器（RP2040 ↔ RP2350 · R02-004） |
| [r02-rp2040-rp2350-cross-periph-005.md](./r02-rp2040-rp2350-cross-periph-005.md) | 外设/寄存器 | rp2040-rp2350-cross | 外设时钟使能与复位 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：外设时钟使能与复位（RP2040 ↔ RP2350 · R02-005） |
| [r02-rp2040-rp2350-cross-periph-006.md](./r02-rp2040-rp2350-cross-periph-006.md) | 外设/寄存器 | rp2040-rp2350-cross | IO_BANK0 FUNCSEL 复用寄存器 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：IO_BANK0 FUNCSEL 复用寄存器（RP2040 ↔ RP2350 · R02-006） |
| [r02-rp2040-rp2350-cross-periph-007.md](./r02-rp2040-rp2350-cross-periph-007.md) | 外设/寄存器 | rp2040-rp2350-cross | PIO 输入捕获与正交解码 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：PIO 输入捕获与正交解码（RP2040 ↔ RP2350 · R02-007） |
| [r02-rp2040-rp2350-cross-wiring-001.md](./r02-rp2040-rp2350-cross-wiring-001.md) | 模块接线 | rp2040-rp2350-cross | 光敏/LDR 与 ADC 分压 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：光敏/LDR 与 ADC 分压（RP2040 ↔ RP2350 · R02-001） |
| [r02-rp2040-rp2350-cross-wiring-002.md](./r02-rp2040-rp2350-cross-wiring-002.md) | 模块接线 | rp2040-rp2350-cross | 1-Wire DS18B20 温度传感器 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：1-Wire DS18B20 温度传感器（RP2040 ↔ RP2350 · R02-002） |
| [r02-rp2040-rp2350-cross-wiring-003.md](./r02-rp2040-rp2350-cross-wiring-003.md) | 模块接线 | rp2040-rp2350-cross | 电机驱动 A4988/TB6612 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：电机驱动 A4988/TB6612（RP2040 ↔ RP2350 · R02-003） |
| [r02-rp2040-rp2350-cross-wiring-004.md](./r02-rp2040-rp2350-cross-wiring-004.md) | 模块接线 | rp2040-rp2350-cross | 旋转编码器 + 定时器正交解码 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：旋转编码器 + 定时器正交解码（RP2040 ↔ RP2350 · R02-004） |
| [r02-rp2040-rp2350-cross-wiring-005.md](./r02-rp2040-rp2350-cross-wiring-005.md) | 模块接线 | rp2040-rp2350-cross | 中断按键与低功耗唤醒 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：中断按键与低功耗唤醒（RP2040 ↔ RP2350 · R02-005） |
| [r02-rp2040-rp2350-cross-toolchain-001.md](./r02-rp2040-rp2350-cross-toolchain-001.md) | 工具链命令 | rp2040-rp2350-cross | CMake/Kconfig 配置 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：CMake/Kconfig 配置（RP2040 ↔ RP2350 · R02-001） |
| [r02-rp2040-rp2350-cross-toolchain-002.md](./r02-rp2040-rp2350-cross-toolchain-002.md) | 工具链命令 | rp2040-rp2350-cross | OpenOCD/GDB 脚本 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：OpenOCD/GDB 脚本（RP2040 ↔ RP2350 · R02-002） |
| [r02-rp2040-rp2350-cross-toolchain-003.md](./r02-rp2040-rp2350-cross-toolchain-003.md) | 工具链命令 | rp2040-rp2350-cross | USB/串口设备权限排查 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：USB/串口设备权限排查（RP2040 ↔ RP2350 · R02-003） |
| [r02-rp2040-rp2350-cross-toolchain-004.md](./r02-rp2040-rp2350-cross-toolchain-004.md) | 工具链命令 | rp2040-rp2350-cross | 批量编译与复现构建 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：批量编译与复现构建（RP2040 ↔ RP2350 · R02-004） |
| [r02-rp2040-rp2350-cross-toolchain-005.md](./r02-rp2040-rp2350-cross-toolchain-005.md) | 工具链命令 | rp2040-rp2350-cross | 迁移后的工具链切换 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：迁移后的工具链切换（RP2040 ↔ RP2350 · R02-005） |
| [r02-rp2040-rp2350-cross-toolchain-006.md](./r02-rp2040-rp2350-cross-toolchain-006.md) | 工具链命令 | rp2040-rp2350-cross | SDK 安装与版本检查 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：SDK 安装与版本检查（RP2040 ↔ RP2350 · R02-006） |
| [r02-rp2040-rp2350-cross-error-001.md](./r02-rp2040-rp2350-cross-error-001.md) | 错误码 | rp2040-rp2350-cross | panic/崩溃与栈溢出 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：panic/崩溃与栈溢出（RP2040 ↔ RP2350 · R02-001） |
| [r02-rp2040-rp2350-cross-error-002.md](./r02-rp2040-rp2350-cross-error-002.md) | 错误码 | rp2040-rp2350-cross | GPIO 输出无效/引脚占用 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：GPIO 输出无效/引脚占用（RP2040 ↔ RP2350 · R02-002） |
| [r02-rp2040-rp2350-cross-error-003.md](./r02-rp2040-rp2350-cross-error-003.md) | 错误码 | rp2040-rp2350-cross | 中断不进与中断风暴 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：中断不进与中断风暴（RP2040 ↔ RP2350 · R02-003） |
| [r02-rp2040-rp2350-cross-error-004.md](./r02-rp2040-rp2350-cross-error-004.md) | 错误码 | rp2040-rp2350-cross | 定时器/PWM 无输出 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：定时器/PWM 无输出（RP2040 ↔ RP2350 · R02-004） |
| [r02-rp2040-rp2350-cross-error-005.md](./r02-rp2040-rp2350-cross-error-005.md) | 错误码 | rp2040-rp2350-cross | 时钟/波特率偏差 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：时钟/波特率偏差（RP2040 ↔ RP2350 · R02-005） |
| [r02-rp2040-rp2350-cross-api-001.md](./r02-rp2040-rp2350-cross-api-001.md) | API 对照 | rp2040-rp2350-cross | 低功耗进入与唤醒 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：低功耗进入与唤醒 API（RP2040 ↔ RP2350 · R02-001） |
| [r02-rp2040-rp2350-cross-api-002.md](./r02-rp2040-rp2350-cross-api-002.md) | API 对照 | rp2040-rp2350-cross | 看门狗 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：看门狗 API（RP2040 ↔ RP2350 · R02-002） |
| [r02-rp2040-rp2350-cross-api-003.md](./r02-rp2040-rp2350-cross-api-003.md) | API 对照 | rp2040-rp2350-cross | RTC/低功耗定时 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：RTC/低功耗定时 API（RP2040 ↔ RP2350 · R02-003） |
| [r02-rp2040-rp2350-cross-api-004.md](./r02-rp2040-rp2350-cross-api-004.md) | API 对照 | rp2040-rp2350-cross | 外设时钟配置 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：外设时钟配置 API（RP2040 ↔ RP2350 · R02-004） |
| [r02-rp2040-rp2350-cross-api-005.md](./r02-rp2040-rp2350-cross-api-005.md) | API 对照 | rp2040-rp2350-cross | GPIO 复用/引脚配置 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：GPIO 复用/引脚配置 API（RP2040 ↔ RP2350 · R02-005） |
| [r02-rp2040-rp2350-cross-porting-001.md](./r02-rp2040-rp2350-cross-porting-001.md) | 移植/验证 | rp2040-rp2350-cross | 引脚复用与启动约束迁移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——引脚复用与启动约束迁移（RP2040 ↔ RP2350 · R02-001） |
| [r02-rp2040-rp2350-cross-porting-002.md](./r02-rp2040-rp2350-cross-porting-002.md) | 移植/验证 | rp2040-rp2350-cross | RTOS/SDK 适配迁移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——RTOS/SDK 适配迁移（RP2040 ↔ RP2350 · R02-002） |
| [r02-rp2040-rp2350-cross-porting-003.md](./r02-rp2040-rp2350-cross-porting-003.md) | 移植/验证 | rp2040-rp2350-cross | 调试引脚与烧录接口迁移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——调试引脚与烧录接口迁移（RP2040 ↔ RP2350 · R02-003） |
| [r02-rp2350-pinout-001.md](./r02-rp2350-pinout-001.md) | 引脚映射 | rp2350 | GPIO 输入输出与上下拉 | RP2350 引脚映射速查表：GPIO 输入输出与上下拉（Raspberry Pi Pico 2 · R02-001） |
| [r02-rp2350-pinout-002.md](./r02-rp2350-pinout-002.md) | 引脚映射 | rp2350 | 中断引脚与边沿触发映射 | RP2350 引脚映射速查表：中断引脚与边沿触发映射（Raspberry Pi Pico 2 W · R02-002） |
| [r02-rp2350-pinout-003.md](./r02-rp2350-pinout-003.md) | 引脚映射 | rp2350 | 定时器通道与 PWM 输出引脚 | RP2350 引脚映射速查表：定时器通道与 PWM 输出引脚（RP2350-Zero · R02-003） |
| [r02-rp2350-pinout-004.md](./r02-rp2350-pinout-004.md) | 引脚映射 | rp2350 | GPIO FUNCSEL 复用与调试引脚 | RP2350 引脚映射速查表：GPIO FUNCSEL 复用与调试引脚（Adafruit Feather RP2350 · R02-004） |
| [r02-rp2350-pinout-005.md](./r02-rp2350-pinout-005.md) | 引脚映射 | rp2350 | 低功耗唤醒引脚 | RP2350 引脚映射速查表：低功耗唤醒引脚（Pimoroni Pico Plus 2 · R02-005） |
| [r02-rp2350-pinout-006.md](./r02-rp2350-pinout-006.md) | 引脚映射 | rp2350 | 启动/Strapping 与复位引脚 | RP2350 引脚映射速查表：启动/Strapping 与复位引脚（Raspberry Pi Pico 2 · R02-006） |
| [r02-rp2350-pinout-007.md](./r02-rp2350-pinout-007.md) | 引脚映射 | rp2350 | ADC/模拟输入与参考电压 | RP2350 引脚映射速查表：ADC/模拟输入与参考电压（Raspberry Pi Pico 2 W · R02-007） |
| [r02-rp2350-pinout-008.md](./r02-rp2350-pinout-008.md) | 引脚映射 | rp2350 | I2C/SPI/UART 复用引脚 | RP2350 引脚映射速查表：I2C/SPI/UART 复用引脚（RP2350-Zero · R02-008） |
| [r02-rp2350-pinout-009.md](./r02-rp2350-pinout-009.md) | 引脚映射 | rp2350 | 板载 LED 与按键引脚 | RP2350 引脚映射速查表：板载 LED 与按键引脚（Adafruit Feather RP2350 · R02-009） |
| [r02-rp2350-pinout-010.md](./r02-rp2350-pinout-010.md) | 引脚映射 | rp2350 | 电源、地与去耦引脚 | RP2350 引脚映射速查表：电源、地与去耦引脚（Pimoroni Pico Plus 2 · R02-010） |
| [r02-rp2350-pinout-011.md](./r02-rp2350-pinout-011.md) | 引脚映射 | rp2350 | 晶振与时钟引脚 | RP2350 引脚映射速查表：晶振与时钟引脚（Raspberry Pi Pico 2 · R02-011） |
| [r02-rp2350-pinout-012.md](./r02-rp2350-pinout-012.md) | 引脚映射 | rp2350 | USB/SWD/JTAG/ISP 调试接口 | RP2350 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Raspberry Pi Pico 2 W · R02-012） |
| [r02-rp2350-pinout-013.md](./r02-rp2350-pinout-013.md) | 引脚映射 | rp2350 | Flash/PSRAM 占用引脚 | RP2350 引脚映射速查表：Flash/PSRAM 占用引脚（RP2350-Zero · R02-013） |
| [r02-rp2350-periph-001.md](./r02-rp2350-periph-001.md) | 外设/寄存器 | rp2350 | PWM slice 通道 CC/TOP 寄存器 | RP2350 外设/寄存器速查表：PWM slice 通道 CC/TOP 寄存器（Raspberry Pi Pico 2 · R02-001） |
| [r02-rp2350-periph-002.md](./r02-rp2350-periph-002.md) | 外设/寄存器 | rp2350 | PWM 同步与故障保护边界 | RP2350 外设/寄存器速查表：PWM 同步与故障保护边界（Raspberry Pi Pico 2 W · R02-002） |
| [r02-rp2350-periph-003.md](./r02-rp2350-periph-003.md) | 外设/寄存器 | rp2350 | 低功耗模式与唤醒寄存器 | RP2350 外设/寄存器速查表：低功耗模式与唤醒寄存器（RP2350-Zero · R02-003） |
| [r02-rp2350-periph-004.md](./r02-rp2350-periph-004.md) | 外设/寄存器 | rp2350 | watchdog CTRL/TICK/LOAD 寄存器 | RP2350 外设/寄存器速查表：watchdog CTRL/TICK/LOAD 寄存器（Adafruit Feather RP2350 · R02-004） |
| [r02-rp2350-periph-005.md](./r02-rp2350-periph-005.md) | 外设/寄存器 | rp2350 | 外设时钟使能与复位 | RP2350 外设/寄存器速查表：外设时钟使能与复位（Pimoroni Pico Plus 2 · R02-005） |
| [r02-rp2350-periph-006.md](./r02-rp2350-periph-006.md) | 外设/寄存器 | rp2350 | IO_BANK0 FUNCSEL 复用寄存器 | RP2350 外设/寄存器速查表：IO_BANK0 FUNCSEL 复用寄存器（Raspberry Pi Pico 2 · R02-006） |
| [r02-rp2350-periph-007.md](./r02-rp2350-periph-007.md) | 外设/寄存器 | rp2350 | PIO 输入捕获与正交解码 | RP2350 外设/寄存器速查表：PIO 输入捕获与正交解码（Raspberry Pi Pico 2 W · R02-007） |
| [r02-rp2350-periph-008.md](./r02-rp2350-periph-008.md) | 外设/寄存器 | rp2350 | ADC/比较器触发与采样寄存器 | RP2350 外设/寄存器速查表：ADC/比较器触发与采样寄存器（RP2350-Zero · R02-008） |
| [r02-rp2350-periph-009.md](./r02-rp2350-periph-009.md) | 外设/寄存器 | rp2350 | AON timer/POWMAN 低功耗寄存器 | RP2350 外设/寄存器速查表：AON timer/POWMAN 低功耗寄存器（Adafruit Feather RP2350 · R02-009） |
| [r02-rp2350-periph-010.md](./r02-rp2350-periph-010.md) | 外设/寄存器 | rp2350 | DREQ/PIO 与定时器联动 | RP2350 外设/寄存器速查表：DREQ/PIO 与定时器联动（Pimoroni Pico Plus 2 · R02-010） |
| [r02-rp2350-periph-011.md](./r02-rp2350-periph-011.md) | 外设/寄存器 | rp2350 | 中断优先级与向量表配置 | RP2350 外设/寄存器速查表：中断优先级与向量表配置（Raspberry Pi Pico 2 · R02-011） |
| [r02-rp2350-wiring-001.md](./r02-rp2350-wiring-001.md) | 模块接线 | rp2350 | 光敏/LDR 与 ADC 分压 | RP2350 模块接线速查表：光敏/LDR 与 ADC 分压（Raspberry Pi Pico 2 · R02-001） |
| [r02-rp2350-wiring-002.md](./r02-rp2350-wiring-002.md) | 模块接线 | rp2350 | 1-Wire DS18B20 温度传感器 | RP2350 模块接线速查表：1-Wire DS18B20 温度传感器（Raspberry Pi Pico 2 W · R02-002） |
| [r02-rp2350-wiring-003.md](./r02-rp2350-wiring-003.md) | 模块接线 | rp2350 | 电机驱动 A4988/TB6612 | RP2350 模块接线速查表：电机驱动 A4988/TB6612（RP2350-Zero · R02-003） |
| [r02-rp2350-wiring-004.md](./r02-rp2350-wiring-004.md) | 模块接线 | rp2350 | 旋转编码器 + 定时器正交解码 | RP2350 模块接线速查表：旋转编码器 + 定时器正交解码（Adafruit Feather RP2350 · R02-004） |
| [r02-rp2350-wiring-005.md](./r02-rp2350-wiring-005.md) | 模块接线 | rp2350 | 中断按键与低功耗唤醒 | RP2350 模块接线速查表：中断按键与低功耗唤醒（Pimoroni Pico Plus 2 · R02-005） |
| [r02-rp2350-wiring-006.md](./r02-rp2350-wiring-006.md) | 模块接线 | rp2350 | 多模块共地与电源分配 | RP2350 模块接线速查表：多模块共地与电源分配（Raspberry Pi Pico 2 · R02-006） |
| [r02-rp2350-wiring-007.md](./r02-rp2350-wiring-007.md) | 模块接线 | rp2350 | 电平转换 3.3V/5V 模块 | RP2350 模块接线速查表：电平转换 3.3V/5V 模块（Raspberry Pi Pico 2 W · R02-007） |
| [r02-rp2350-toolchain-001.md](./r02-rp2350-toolchain-001.md) | 工具链命令 | rp2350 | CMake/Kconfig 配置 | RP2350 工具链命令速查表：CMake/Kconfig 配置（Raspberry Pi Pico 2 · R02-001） |
| [r02-rp2350-toolchain-002.md](./r02-rp2350-toolchain-002.md) | 工具链命令 | rp2350 | OpenOCD/GDB 脚本 | RP2350 工具链命令速查表：OpenOCD/GDB 脚本（Raspberry Pi Pico 2 W · R02-002） |
| [r02-rp2350-toolchain-003.md](./r02-rp2350-toolchain-003.md) | 工具链命令 | rp2350 | USB/串口设备权限排查 | RP2350 工具链命令速查表：USB/串口设备权限排查（RP2350-Zero · R02-003） |
| [r02-rp2350-toolchain-004.md](./r02-rp2350-toolchain-004.md) | 工具链命令 | rp2350 | 批量编译与复现构建 | RP2350 工具链命令速查表：批量编译与复现构建（Adafruit Feather RP2350 · R02-004） |
| [r02-rp2350-toolchain-005.md](./r02-rp2350-toolchain-005.md) | 工具链命令 | rp2350 | 迁移后的工具链切换 | RP2350 工具链命令速查表：迁移后的工具链切换（Pimoroni Pico Plus 2 · R02-005） |
| [r02-rp2350-toolchain-006.md](./r02-rp2350-toolchain-006.md) | 工具链命令 | rp2350 | SDK 安装与版本检查 | RP2350 工具链命令速查表：SDK 安装与版本检查（Raspberry Pi Pico 2 · R02-006） |
| [r02-rp2350-toolchain-007.md](./r02-rp2350-toolchain-007.md) | 工具链命令 | rp2350 | 目标芯片/板级选择 | RP2350 工具链命令速查表：目标芯片/板级选择（Raspberry Pi Pico 2 W · R02-007） |
| [r02-rp2350-toolchain-008.md](./r02-rp2350-toolchain-008.md) | 工具链命令 | rp2350 | 构建与编译命令 | RP2350 工具链命令速查表：构建与编译命令（RP2350-Zero · R02-008） |
| [r02-rp2350-toolchain-009.md](./r02-rp2350-toolchain-009.md) | 工具链命令 | rp2350 | 烧录与下载命令 | RP2350 工具链命令速查表：烧录与下载命令（Adafruit Feather RP2350 · R02-009） |
| [r02-rp2350-toolchain-010.md](./r02-rp2350-toolchain-010.md) | 工具链命令 | rp2350 | 调试器连接与 GDB | RP2350 工具链命令速查表：调试器连接与 GDB（Pimoroni Pico Plus 2 · R02-010） |
| [r02-rp2350-error-001.md](./r02-rp2350-error-001.md) | 错误码 | rp2350 | panic/崩溃与栈溢出 | RP2350 错误码速查表：panic/崩溃与栈溢出（Raspberry Pi Pico 2 · R02-001） |
| [r02-rp2350-error-002.md](./r02-rp2350-error-002.md) | 错误码 | rp2350 | GPIO 输出无效/引脚占用 | RP2350 错误码速查表：GPIO 输出无效/引脚占用（Raspberry Pi Pico 2 W · R02-002） |
| [r02-rp2350-error-003.md](./r02-rp2350-error-003.md) | 错误码 | rp2350 | 中断不进与中断风暴 | RP2350 错误码速查表：中断不进与中断风暴（RP2350-Zero · R02-003） |
| [r02-rp2350-error-004.md](./r02-rp2350-error-004.md) | 错误码 | rp2350 | 定时器/PWM 无输出 | RP2350 错误码速查表：定时器/PWM 无输出（Adafruit Feather RP2350 · R02-004） |
| [r02-rp2350-error-005.md](./r02-rp2350-error-005.md) | 错误码 | rp2350 | 时钟/波特率偏差 | RP2350 错误码速查表：时钟/波特率偏差（Pimoroni Pico Plus 2 · R02-005） |
| [r02-rp2350-error-006.md](./r02-rp2350-error-006.md) | 错误码 | rp2350 | 低功耗无法唤醒/电流偏高 | RP2350 错误码速查表：低功耗无法唤醒/电流偏高（Raspberry Pi Pico 2 · R02-006） |
| [r02-rp2350-error-007.md](./r02-rp2350-error-007.md) | 错误码 | rp2350 | 看门狗复位循环 | RP2350 错误码速查表：看门狗复位循环（Raspberry Pi Pico 2 W · R02-007） |
| [r02-rp2350-api-001.md](./r02-rp2350-api-001.md) | API 对照 | rp2350 | 低功耗进入与唤醒 API | RP2350 API 对照速查表：低功耗进入与唤醒 API（Raspberry Pi Pico 2 · R02-001） |
| [r02-rp2350-api-002.md](./r02-rp2350-api-002.md) | API 对照 | rp2350 | 看门狗 API | RP2350 API 对照速查表：看门狗 API（Raspberry Pi Pico 2 W · R02-002） |
| [r02-rp2350-api-003.md](./r02-rp2350-api-003.md) | API 对照 | rp2350 | RTC/低功耗定时 API | RP2350 API 对照速查表：RTC/低功耗定时 API（RP2350-Zero · R02-003） |
| [r02-rp2350-api-004.md](./r02-rp2350-api-004.md) | API 对照 | rp2350 | 外设时钟配置 API | RP2350 API 对照速查表：外设时钟配置 API（Adafruit Feather RP2350 · R02-004） |
| [r02-rp2350-api-005.md](./r02-rp2350-api-005.md) | API 对照 | rp2350 | GPIO 复用/引脚配置 API | RP2350 API 对照速查表：GPIO 复用/引脚配置 API（Pimoroni Pico Plus 2 · R02-005） |
| [r02-rp2350-api-006.md](./r02-rp2350-api-006.md) | API 对照 | rp2350 | NVIC/IRQ 优先级 API | RP2350 API 对照速查表：NVIC/IRQ 优先级 API（Raspberry Pi Pico 2 · R02-006） |
| [r02-rp2350-api-007.md](./r02-rp2350-api-007.md) | API 对照 | rp2350 | 延时/系统时基 API | RP2350 API 对照速查表：延时/系统时基 API（Raspberry Pi Pico 2 W · R02-007） |
| [r02-rp2350-porting-001.md](./r02-rp2350-porting-001.md) | 移植/验证 | rp2350 | 引脚复用与启动约束迁移 | RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——引脚复用与启动约束迁移（ESP32-S3 → RP2350 · R02-001） |
| [r02-rp2350-porting-002.md](./r02-rp2350-porting-002.md) | 移植/验证 | rp2350 | RTOS/SDK 适配迁移 | RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——RTOS/SDK 适配迁移（RP2040 → RP2350 · R02-002） |
| [r02-rp2350-porting-003.md](./r02-rp2350-porting-003.md) | 移植/验证 | rp2350 | 调试引脚与烧录接口迁移 | RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——调试引脚与烧录接口迁移（RP2040 → RP2350 · R02-003） |
| [r02-rp2350-porting-004.md](./r02-rp2350-porting-004.md) | 移植/验证 | rp2350 | RTC/低功耗定时迁移 | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——RTC/低功耗定时迁移（STM32F4 → RP2350 · R02-004） |
| [r02-rp2350-porting-005.md](./r02-rp2350-porting-005.md) | 移植/验证 | rp2350 | ADC/比较器迁移 | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——ADC/比较器迁移（STM32F4 → RP2350 · R02-005） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 250 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 3 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rp2040 | 150 | 引脚映射 33、外设/寄存器 27、模块接线 18、工具链命令 24、错误码 18、API 对照 18、移植/验证 12 |
| rp2350 | 60 | 引脚映射 13、外设/寄存器 11、模块接线 7、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| rp2040-rp2350-cross | 40 | 引脚映射 9、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-rp2040-pinout-001.md](./r03-rp2040-pinout-001.md) | 引脚映射 | rp2040 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | RP2040 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（Raspberry Pi Pico · R03-001） |
| [r03-rp2040-pinout-002.md](./r03-rp2040-pinout-002.md) | 引脚映射 | rp2040 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | RP2040 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（Raspberry Pi Pico W · R03-002） |
| [r03-rp2040-pinout-003.md](./r03-rp2040-pinout-003.md) | 引脚映射 | rp2040 | SPI：SPI 多从机 CS 引脚与片选扩展 | RP2040 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（Pico WH · R03-003） |
| [r03-rp2040-pinout-004.md](./r03-rp2040-pinout-004.md) | 引脚映射 | rp2040 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | RP2040 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（RP2040-Zero · R03-004） |
| [r03-rp2040-pinout-005.md](./r03-rp2040-pinout-005.md) | 引脚映射 | rp2040 | SPI：SPI DMA 通道与引脚复用 | RP2040 引脚映射速查表：SPI DMA 通道与引脚复用（XIAO RP2040 · R03-005） |
| [r03-rp2040-pinout-006.md](./r03-rp2040-pinout-006.md) | 引脚映射 | rp2040 | SPI：SPI Flash/存储启动占用引脚避让 | RP2040 引脚映射速查表：SPI Flash/存储启动占用引脚避让（Adafruit Feather RP2040 · R03-006） |
| [r03-rp2040-pinout-007.md](./r03-rp2040-pinout-007.md) | 引脚映射 | rp2040 | SPI：SPI 串联电阻与电平转换引脚 | RP2040 引脚映射速查表：SPI 串联电阻与电平转换引脚（Raspberry Pi Pico · R03-007） |
| [r03-rp2040-pinout-008.md](./r03-rp2040-pinout-008.md) | 引脚映射 | rp2040 | SPI：SPI 菊花链与移位寄存器接线引脚 | RP2040 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（Raspberry Pi Pico W · R03-008） |
| [r03-rp2040-pinout-009.md](./r03-rp2040-pinout-009.md) | 引脚映射 | rp2040 | UART：UART TX/RX 交叉与调试串口引脚 | RP2040 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（Pico WH · R03-009） |
| [r03-rp2040-pinout-010.md](./r03-rp2040-pinout-010.md) | 引脚映射 | rp2040 | UART：UART RTS/CTS 硬件流控引脚 | RP2040 引脚映射速查表：UART RTS/CTS 硬件流控引脚（RP2040-Zero · R03-010） |
| [r03-rp2040-pinout-011.md](./r03-rp2040-pinout-011.md) | 引脚映射 | rp2040 | UART：UART RS232/RS485 收发器与方向引脚 | RP2040 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（XIAO RP2040 · R03-011） |
| [r03-rp2040-pinout-012.md](./r03-rp2040-pinout-012.md) | 引脚映射 | rp2040 | UART：UART 自动下载与 BOOT 控制引脚 | RP2040 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Adafruit Feather RP2040 · R03-012） |
| [r03-rp2040-pinout-013.md](./r03-rp2040-pinout-013.md) | 引脚映射 | rp2040 | UART：LPUART/低功耗串口引脚与唤醒 | RP2040 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（Raspberry Pi Pico · R03-013） |
| [r03-rp2040-pinout-014.md](./r03-rp2040-pinout-014.md) | 引脚映射 | rp2040 | UART：UART 多实例复用与引脚重映射 | RP2040 引脚映射速查表：UART 多实例复用与引脚重映射（Raspberry Pi Pico W · R03-014） |
| [r03-rp2040-pinout-015.md](./r03-rp2040-pinout-015.md) | 引脚映射 | rp2040 | UART：UART 隔离/浪涌保护与共地引脚 | RP2040 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（Pico WH · R03-015） |
| [r03-rp2040-pinout-016.md](./r03-rp2040-pinout-016.md) | 引脚映射 | rp2040 | UART：UART 波特率误差与晶振时钟引脚 | RP2040 引脚映射速查表：UART 波特率误差与晶振时钟引脚（RP2040-Zero · R03-016） |
| [r03-rp2040-pinout-017.md](./r03-rp2040-pinout-017.md) | 引脚映射 | rp2040 | CAN：CAN TX/RX 收发器引脚与终端电阻 | RP2040 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（XIAO RP2040 · R03-017） |
| [r03-rp2040-pinout-018.md](./r03-rp2040-pinout-018.md) | 引脚映射 | rp2040 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | RP2040 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（Adafruit Feather RP2040 · R03-018） |
| [r03-rp2040-pinout-019.md](./r03-rp2040-pinout-019.md) | 引脚映射 | rp2040 | CAN：CAN 隔离收发器与共模电感引脚 | RP2040 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Raspberry Pi Pico · R03-019） |
| [r03-rp2040-pinout-020.md](./r03-rp2040-pinout-020.md) | 引脚映射 | rp2040 | CAN：CAN 位定时与采样点时钟源引脚 | RP2040 引脚映射速查表：CAN 位定时与采样点时钟源引脚（Raspberry Pi Pico W · R03-020） |
| [r03-rp2040-pinout-021.md](./r03-rp2040-pinout-021.md) | 引脚映射 | rp2040 | CAN：CAN 过滤器与接收引脚复用 | RP2040 引脚映射速查表：CAN 过滤器与接收引脚复用（Pico WH · R03-021） |
| [r03-rp2040-pinout-022.md](./r03-rp2040-pinout-022.md) | 引脚映射 | rp2040 | CAN：CAN 低功耗唤醒与待机控制引脚 | RP2040 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（RP2040-Zero · R03-022） |
| [r03-rp2040-pinout-023.md](./r03-rp2040-pinout-023.md) | 引脚映射 | rp2040 | CAN：CAN 总线拓扑、分支长度与终端测量 | RP2040 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（XIAO RP2040 · R03-023） |
| [r03-rp2040-pinout-024.md](./r03-rp2040-pinout-024.md) | 引脚映射 | rp2040 | CAN：CAN 错误帧与总线故障引脚排查 | RP2040 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Adafruit Feather RP2040 · R03-024） |
| [r03-rp2040-pinout-025.md](./r03-rp2040-pinout-025.md) | 引脚映射 | rp2040 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | RP2040 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（Raspberry Pi Pico · R03-025） |
| [r03-rp2040-pinout-026.md](./r03-rp2040-pinout-026.md) | 引脚映射 | rp2040 | I2C：I2C 多实例引脚复用与重映射 | RP2040 引脚映射速查表：I2C 多实例引脚复用与重映射（Raspberry Pi Pico W · R03-026） |
| [r03-rp2040-pinout-027.md](./r03-rp2040-pinout-027.md) | 引脚映射 | rp2040 | I2C：I2C 开漏输出与 5V 电平转换引脚 | RP2040 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（Pico WH · R03-027） |
| [r03-rp2040-pinout-028.md](./r03-rp2040-pinout-028.md) | 引脚映射 | rp2040 | I2C：I2C 时钟拉伸与总线恢复引脚 | RP2040 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（RP2040-Zero · R03-028） |
| [r03-rp2040-pinout-029.md](./r03-rp2040-pinout-029.md) | 引脚映射 | rp2040 | I2C：I2C 地址扫描与冲突排查引脚 | RP2040 引脚映射速查表：I2C 地址扫描与冲突排查引脚（XIAO RP2040 · R03-029） |
| [r03-rp2040-pinout-030.md](./r03-rp2040-pinout-030.md) | 引脚映射 | rp2040 | I2C：I2C 主机/从机引脚角色与地址脚 | RP2040 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（Adafruit Feather RP2040 · R03-030） |
| [r03-rp2040-pinout-031.md](./r03-rp2040-pinout-031.md) | 引脚映射 | rp2040 | I2C：I2C 总线电容与上拉电阻核算 | RP2040 引脚映射速查表：I2C 总线电容与上拉电阻核算（Raspberry Pi Pico · R03-031） |
| [r03-rp2040-pinout-032.md](./r03-rp2040-pinout-032.md) | 引脚映射 | rp2040 | I2C：I2C 400kHz/1MHz 模式引脚电气 | RP2040 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（Raspberry Pi Pico W · R03-032） |
| [r03-rp2040-pinout-033.md](./r03-rp2040-pinout-033.md) | 引脚映射 | rp2040 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | RP2040 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（Pico WH · R03-033） |
| [r03-rp2040-periph-001.md](./r03-rp2040-periph-001.md) | 外设/寄存器 | rp2040 | UART：UART 控制寄存器与使能位配置 | RP2040 外设/寄存器速查表：UART 控制寄存器与使能位配置（Raspberry Pi Pico · R03-001） |
| [r03-rp2040-periph-002.md](./r03-rp2040-periph-002.md) | 外设/寄存器 | rp2040 | UART：UART 波特率寄存器与误差计算 | RP2040 外设/寄存器速查表：UART 波特率寄存器与误差计算（Raspberry Pi Pico W · R03-002） |
| [r03-rp2040-periph-003.md](./r03-rp2040-periph-003.md) | 外设/寄存器 | rp2040 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | RP2040 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（Pico WH · R03-003） |
| [r03-rp2040-periph-004.md](./r03-rp2040-periph-004.md) | 外设/寄存器 | rp2040 | UART：UART 中断使能与接收/发送中断 | RP2040 外设/寄存器速查表：UART 中断使能与接收/发送中断（RP2040-Zero · R03-004） |
| [r03-rp2040-periph-005.md](./r03-rp2040-periph-005.md) | 外设/寄存器 | rp2040 | UART：UART DMA 与 IDLE 断帧寄存器 | RP2040 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（XIAO RP2040 · R03-005） |
| [r03-rp2040-periph-006.md](./r03-rp2040-periph-006.md) | 外设/寄存器 | rp2040 | UART：UART 硬件流控 RTS/CTS 寄存器 | RP2040 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（Adafruit Feather RP2040 · R03-006） |
| [r03-rp2040-periph-007.md](./r03-rp2040-periph-007.md) | 外设/寄存器 | rp2040 | UART：UART RS485 方向控制寄存器 | RP2040 外设/寄存器速查表：UART RS485 方向控制寄存器（Raspberry Pi Pico · R03-007） |
| [r03-rp2040-periph-008.md](./r03-rp2040-periph-008.md) | 外设/寄存器 | rp2040 | UART：LPUART 低功耗时钟与唤醒寄存器 | RP2040 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（Raspberry Pi Pico W · R03-008） |
| [r03-rp2040-periph-009.md](./r03-rp2040-periph-009.md) | 外设/寄存器 | rp2040 | CAN：CAN 模式寄存器与初始化/正常模式 | RP2040 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Pico WH · R03-009） |
| [r03-rp2040-periph-010.md](./r03-rp2040-periph-010.md) | 外设/寄存器 | rp2040 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | RP2040 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（RP2040-Zero · R03-010） |
| [r03-rp2040-periph-011.md](./r03-rp2040-periph-011.md) | 外设/寄存器 | rp2040 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | RP2040 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（XIAO RP2040 · R03-011） |
| [r03-rp2040-periph-012.md](./r03-rp2040-periph-012.md) | 外设/寄存器 | rp2040 | CAN：CAN 接收过滤器与 FIFO 寄存器 | RP2040 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（Adafruit Feather RP2040 · R03-012） |
| [r03-rp2040-periph-013.md](./r03-rp2040-periph-013.md) | 外设/寄存器 | rp2040 | CAN：CAN 中断使能与错误状态寄存器 | RP2040 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（Raspberry Pi Pico · R03-013） |
| [r03-rp2040-periph-014.md](./r03-rp2040-periph-014.md) | 外设/寄存器 | rp2040 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | RP2040 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（Raspberry Pi Pico W · R03-014） |
| [r03-rp2040-periph-015.md](./r03-rp2040-periph-015.md) | 外设/寄存器 | rp2040 | CAN：CAN 2.0B 位定时与帧格式 | RP2040 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（Pico WH · R03-015） |
| [r03-rp2040-periph-016.md](./r03-rp2040-periph-016.md) | 外设/寄存器 | rp2040 | CAN：CAN 收发器待机/使能与唤醒寄存器 | RP2040 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（RP2040-Zero · R03-016） |
| [r03-rp2040-periph-017.md](./r03-rp2040-periph-017.md) | 外设/寄存器 | rp2040 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | RP2040 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（XIAO RP2040 · R03-017） |
| [r03-rp2040-periph-018.md](./r03-rp2040-periph-018.md) | 外设/寄存器 | rp2040 | I2C：I2C 地址寄存器与读写位配置 | RP2040 外设/寄存器速查表：I2C 地址寄存器与读写位配置（Adafruit Feather RP2040 · R03-018） |
| [r03-rp2040-periph-019.md](./r03-rp2040-periph-019.md) | 外设/寄存器 | rp2040 | I2C：I2C 时钟分频/时序寄存器计算 | RP2040 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（Raspberry Pi Pico · R03-019） |
| [r03-rp2040-periph-020.md](./r03-rp2040-periph-020.md) | 外设/寄存器 | rp2040 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | RP2040 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（Raspberry Pi Pico W · R03-020） |
| [r03-rp2040-periph-021.md](./r03-rp2040-periph-021.md) | 外设/寄存器 | rp2040 | I2C：I2C 中断使能、标志清除与服务函数 | RP2040 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（Pico WH · R03-021） |
| [r03-rp2040-periph-022.md](./r03-rp2040-periph-022.md) | 外设/寄存器 | rp2040 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | RP2040 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（RP2040-Zero · R03-022） |
| [r03-rp2040-periph-023.md](./r03-rp2040-periph-023.md) | 外设/寄存器 | rp2040 | I2C：I2C 时钟拉伸与超时恢复寄存器 | RP2040 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（XIAO RP2040 · R03-023） |
| [r03-rp2040-periph-024.md](./r03-rp2040-periph-024.md) | 外设/寄存器 | rp2040 | I2C：I2C 从机地址过滤与双地址配置 | RP2040 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（Adafruit Feather RP2040 · R03-024） |
| [r03-rp2040-periph-025.md](./r03-rp2040-periph-025.md) | 外设/寄存器 | rp2040 | SPI：SPI 控制寄存器 CR1/CR2 配置 | RP2040 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（Raspberry Pi Pico · R03-025） |
| [r03-rp2040-periph-026.md](./r03-rp2040-periph-026.md) | 外设/寄存器 | rp2040 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | RP2040 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（Raspberry Pi Pico W · R03-026） |
| [r03-rp2040-periph-027.md](./r03-rp2040-periph-027.md) | 外设/寄存器 | rp2040 | SPI：SPI 波特率预分频与时钟模式 | RP2040 外设/寄存器速查表：SPI 波特率预分频与时钟模式（Pico WH · R03-027） |
| [r03-rp2040-wiring-001.md](./r03-rp2040-wiring-001.md) | 模块接线 | rp2040 | CAN：CAN 收发器模块与 120Ω 终端 | RP2040 模块接线速查表：CAN 收发器模块与 120Ω 终端（Raspberry Pi Pico · R03-001） |
| [r03-rp2040-wiring-002.md](./r03-rp2040-wiring-002.md) | 模块接线 | rp2040 | CAN：CAN 2.0B 收发器与分裂终端接线 | RP2040 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（Raspberry Pi Pico W · R03-002） |
| [r03-rp2040-wiring-003.md](./r03-rp2040-wiring-003.md) | 模块接线 | rp2040 | CAN：CAN 隔离收发器与隔离电源接线 | RP2040 模块接线速查表：CAN 隔离收发器与隔离电源接线（Pico WH · R03-003） |
| [r03-rp2040-wiring-004.md](./r03-rp2040-wiring-004.md) | 模块接线 | rp2040 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | RP2040 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（RP2040-Zero · R03-004） |
| [r03-rp2040-wiring-005.md](./r03-rp2040-wiring-005.md) | 模块接线 | rp2040 | CAN：CAN 分支拓扑与终端电阻测量 | RP2040 模块接线速查表：CAN 分支拓扑与终端电阻测量（XIAO RP2040 · R03-005） |
| [r03-rp2040-wiring-006.md](./r03-rp2040-wiring-006.md) | 模块接线 | rp2040 | CAN：CAN 与 MCU 共地/浪涌保护 | RP2040 模块接线速查表：CAN 与 MCU 共地/浪涌保护（Adafruit Feather RP2040 · R03-006） |
| [r03-rp2040-wiring-007.md](./r03-rp2040-wiring-007.md) | 模块接线 | rp2040 | CAN：CAN USB 适配器与上位机接线 | RP2040 模块接线速查表：CAN USB 适配器与上位机接线（Raspberry Pi Pico · R03-007） |
| [r03-rp2040-wiring-008.md](./r03-rp2040-wiring-008.md) | 模块接线 | rp2040 | CAN：CAN 唤醒/待机控制脚接线 | RP2040 模块接线速查表：CAN 唤醒/待机控制脚接线（Raspberry Pi Pico W · R03-008） |
| [r03-rp2040-wiring-009.md](./r03-rp2040-wiring-009.md) | 模块接线 | rp2040 | I2C：I2C OLED/传感器模块接线与上拉 | RP2040 模块接线速查表：I2C OLED/传感器模块接线与上拉（Pico WH · R03-009） |
| [r03-rp2040-wiring-010.md](./r03-rp2040-wiring-010.md) | 模块接线 | rp2040 | I2C：I2C 多从机并联与地址冲突 | RP2040 模块接线速查表：I2C 多从机并联与地址冲突（RP2040-Zero · R03-010） |
| [r03-rp2040-wiring-011.md](./r03-rp2040-wiring-011.md) | 模块接线 | rp2040 | I2C：I2C 电平转换模块 3.3V/5V 接线 | RP2040 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（XIAO RP2040 · R03-011） |
| [r03-rp2040-wiring-012.md](./r03-rp2040-wiring-012.md) | 模块接线 | rp2040 | I2C：I2C 长线延长器/缓冲器接线 | RP2040 模块接线速查表：I2C 长线延长器/缓冲器接线（Adafruit Feather RP2040 · R03-012） |
| [r03-rp2040-wiring-013.md](./r03-rp2040-wiring-013.md) | 模块接线 | rp2040 | I2C：I2C 隔离器与共地处理 | RP2040 模块接线速查表：I2C 隔离器与共地处理（Raspberry Pi Pico · R03-013） |
| [r03-rp2040-wiring-014.md](./r03-rp2040-wiring-014.md) | 模块接线 | rp2040 | I2C：I2C 时钟拉伸模块与挂死恢复 | RP2040 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（Raspberry Pi Pico W · R03-014） |
| [r03-rp2040-wiring-015.md](./r03-rp2040-wiring-015.md) | 模块接线 | rp2040 | I2C：I2C 上拉电阻选型与总线电容 | RP2040 模块接线速查表：I2C 上拉电阻选型与总线电容（Pico WH · R03-015） |
| [r03-rp2040-wiring-016.md](./r03-rp2040-wiring-016.md) | 模块接线 | rp2040 | I2C：I2C 逻辑分析仪抓包接线 | RP2040 模块接线速查表：I2C 逻辑分析仪抓包接线（RP2040-Zero · R03-016） |
| [r03-rp2040-wiring-017.md](./r03-rp2040-wiring-017.md) | 模块接线 | rp2040 | SPI：SPI TFT/OLED 屏模块接线 | RP2040 模块接线速查表：SPI TFT/OLED 屏模块接线（XIAO RP2040 · R03-017） |
| [r03-rp2040-wiring-018.md](./r03-rp2040-wiring-018.md) | 模块接线 | rp2040 | SPI：SPI Flash/EEPROM 模块接线 | RP2040 模块接线速查表：SPI Flash/EEPROM 模块接线（Adafruit Feather RP2040 · R03-018） |
| [r03-rp2040-toolchain-001.md](./r03-rp2040-toolchain-001.md) | 工具链命令 | rp2040 | I2C：I2C 扫描与寄存器读写命令 | RP2040 工具链命令速查表：I2C 扫描与寄存器读写命令（Raspberry Pi Pico · R03-001） |
| [r03-rp2040-toolchain-002.md](./r03-rp2040-toolchain-002.md) | 工具链命令 | rp2040 | I2C：I2C SDK 初始化与设备探测命令 | RP2040 工具链命令速查表：I2C SDK 初始化与设备探测命令（Raspberry Pi Pico W · R03-002） |
| [r03-rp2040-toolchain-003.md](./r03-rp2040-toolchain-003.md) | 工具链命令 | rp2040 | I2C：I2C 时钟/上拉测量与波形捕获 | RP2040 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（Pico WH · R03-003） |
| [r03-rp2040-toolchain-004.md](./r03-rp2040-toolchain-004.md) | 工具链命令 | rp2040 | I2C：I2C 总线恢复 9 时钟命令与脚本 | RP2040 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（RP2040-Zero · R03-004） |
| [r03-rp2040-toolchain-005.md](./r03-rp2040-toolchain-005.md) | 工具链命令 | rp2040 | I2C：I2C 逻辑分析仪解码与导出 | RP2040 工具链命令速查表：I2C 逻辑分析仪解码与导出（XIAO RP2040 · R03-005） |
| [r03-rp2040-toolchain-006.md](./r03-rp2040-toolchain-006.md) | 工具链命令 | rp2040 | I2C：I2C 驱动编译与日志过滤命令 | RP2040 工具链命令速查表：I2C 驱动编译与日志过滤命令（Adafruit Feather RP2040 · R03-006） |
| [r03-rp2040-toolchain-007.md](./r03-rp2040-toolchain-007.md) | 工具链命令 | rp2040 | I2C：I2C 从机地址扫描批量脚本 | RP2040 工具链命令速查表：I2C 从机地址扫描批量脚本（Raspberry Pi Pico · R03-007） |
| [r03-rp2040-toolchain-008.md](./r03-rp2040-toolchain-008.md) | 工具链命令 | rp2040 | I2C：I2C 超时/错误码回归测试命令 | RP2040 工具链命令速查表：I2C 超时/错误码回归测试命令（Raspberry Pi Pico W · R03-008） |
| [r03-rp2040-toolchain-009.md](./r03-rp2040-toolchain-009.md) | 工具链命令 | rp2040 | SPI：SPI 回环/读写测试命令 | RP2040 工具链命令速查表：SPI 回环/读写测试命令（Pico WH · R03-009） |
| [r03-rp2040-toolchain-010.md](./r03-rp2040-toolchain-010.md) | 工具链命令 | rp2040 | SPI：SPI SDK 主机初始化与传输命令 | RP2040 工具链命令速查表：SPI SDK 主机初始化与传输命令（RP2040-Zero · R03-010） |
| [r03-rp2040-toolchain-011.md](./r03-rp2040-toolchain-011.md) | 工具链命令 | rp2040 | SPI：SPI 逻辑分析仪模式解码命令 | RP2040 工具链命令速查表：SPI 逻辑分析仪模式解码命令（XIAO RP2040 · R03-011） |
| [r03-rp2040-toolchain-012.md](./r03-rp2040-toolchain-012.md) | 工具链命令 | rp2040 | SPI：SPI Flash ID/读写擦除命令 | RP2040 工具链命令速查表：SPI Flash ID/读写擦除命令（Adafruit Feather RP2040 · R03-012） |
| [r03-rp2040-toolchain-013.md](./r03-rp2040-toolchain-013.md) | 工具链命令 | rp2040 | SPI：SPI 时钟/CS 波形与示波器测量 | RP2040 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（Raspberry Pi Pico · R03-013） |
| [r03-rp2040-toolchain-014.md](./r03-rp2040-toolchain-014.md) | 工具链命令 | rp2040 | SPI：SPI DMA 吞吐测试与性能命令 | RP2040 工具链命令速查表：SPI DMA 吞吐测试与性能命令（Raspberry Pi Pico W · R03-014） |
| [r03-rp2040-toolchain-015.md](./r03-rp2040-toolchain-015.md) | 工具链命令 | rp2040 | SPI：SPI 设备树/spidev 测试命令 | RP2040 工具链命令速查表：SPI 设备树/spidev 测试命令（Pico WH · R03-015） |
| [r03-rp2040-toolchain-016.md](./r03-rp2040-toolchain-016.md) | 工具链命令 | rp2040 | SPI：SPI 错误日志与寄存器 dump 命令 | RP2040 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（RP2040-Zero · R03-016） |
| [r03-rp2040-toolchain-017.md](./r03-rp2040-toolchain-017.md) | 工具链命令 | rp2040 | UART：UART 串口工具与波特率测试命令 | RP2040 工具链命令速查表：UART 串口工具与波特率测试命令（XIAO RP2040 · R03-017） |
| [r03-rp2040-toolchain-018.md](./r03-rp2040-toolchain-018.md) | 工具链命令 | rp2040 | UART：UART 日志捕获与时间戳命令 | RP2040 工具链命令速查表：UART 日志捕获与时间戳命令（Adafruit Feather RP2040 · R03-018） |
| [r03-rp2040-toolchain-019.md](./r03-rp2040-toolchain-019.md) | 工具链命令 | rp2040 | UART：UART 回环/收发压力测试命令 | RP2040 工具链命令速查表：UART 回环/收发压力测试命令（Raspberry Pi Pico · R03-019） |
| [r03-rp2040-toolchain-020.md](./r03-rp2040-toolchain-020.md) | 工具链命令 | rp2040 | UART：UART RS485 方向切换测试命令 | RP2040 工具链命令速查表：UART RS485 方向切换测试命令（Raspberry Pi Pico W · R03-020） |
| [r03-rp2040-toolchain-021.md](./r03-rp2040-toolchain-021.md) | 工具链命令 | rp2040 | UART：UART DMA/中断吞吐测试命令 | RP2040 工具链命令速查表：UART DMA/中断吞吐测试命令（Pico WH · R03-021） |
| [r03-rp2040-toolchain-022.md](./r03-rp2040-toolchain-022.md) | 工具链命令 | rp2040 | UART：UART 固件烧录与自动下载命令 | RP2040 工具链命令速查表：UART 固件烧录与自动下载命令（RP2040-Zero · R03-022） |
| [r03-rp2040-toolchain-023.md](./r03-rp2040-toolchain-023.md) | 工具链命令 | rp2040 | UART：UART 线序/电平测量命令 | RP2040 工具链命令速查表：UART 线序/电平测量命令（XIAO RP2040 · R03-023） |
| [r03-rp2040-toolchain-024.md](./r03-rp2040-toolchain-024.md) | 工具链命令 | rp2040 | UART：UART 协议解析与校验脚本命令 | RP2040 工具链命令速查表：UART 协议解析与校验脚本命令（Adafruit Feather RP2040 · R03-024） |
| [r03-rp2040-error-001.md](./r03-rp2040-error-001.md) | 错误码 | rp2040 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | RP2040 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（Raspberry Pi Pico · R03-001） |
| [r03-rp2040-error-002.md](./r03-rp2040-error-002.md) | 错误码 | rp2040 | SPI：SPI 片选 CS 错误与 MODF | RP2040 错误码速查表：SPI 片选 CS 错误与 MODF（Raspberry Pi Pico W · R03-002） |
| [r03-rp2040-error-003.md](./r03-rp2040-error-003.md) | 错误码 | rp2040 | SPI：SPI 时钟过高/走线导致的误码 | RP2040 错误码速查表：SPI 时钟过高/走线导致的误码（Pico WH · R03-003） |
| [r03-rp2040-error-004.md](./r03-rp2040-error-004.md) | 错误码 | rp2040 | SPI：SPI 接收溢出 OVR 与数据丢失 | RP2040 错误码速查表：SPI 接收溢出 OVR 与数据丢失（RP2040-Zero · R03-004） |
| [r03-rp2040-error-005.md](./r03-rp2040-error-005.md) | 错误码 | rp2040 | SPI：SPI DMA 缓冲/缓存一致性错误 | RP2040 错误码速查表：SPI DMA 缓冲/缓存一致性错误（XIAO RP2040 · R03-005） |
| [r03-rp2040-error-006.md](./r03-rp2040-error-006.md) | 错误码 | rp2040 | SPI：SPI 多从机冲突与 MISO 争用 | RP2040 错误码速查表：SPI 多从机冲突与 MISO 争用（Adafruit Feather RP2040 · R03-006） |
| [r03-rp2040-error-007.md](./r03-rp2040-error-007.md) | 错误码 | rp2040 | SPI：SPI Flash/屏初始化失败错误 | RP2040 错误码速查表：SPI Flash/屏初始化失败错误（Raspberry Pi Pico · R03-007） |
| [r03-rp2040-error-008.md](./r03-rp2040-error-008.md) | 错误码 | rp2040 | SPI：SPI 电平转换/供电导致读回 0xFF | RP2040 错误码速查表：SPI 电平转换/供电导致读回 0xFF（Raspberry Pi Pico W · R03-008） |
| [r03-rp2040-error-009.md](./r03-rp2040-error-009.md) | 错误码 | rp2040 | UART：UART 帧错误 FE/噪声 NE 错误 | RP2040 错误码速查表：UART 帧错误 FE/噪声 NE 错误（Pico WH · R03-009） |
| [r03-rp2040-error-010.md](./r03-rp2040-error-010.md) | 错误码 | rp2040 | UART：UART 溢出 ORE/接收丢失 | RP2040 错误码速查表：UART 溢出 ORE/接收丢失（RP2040-Zero · R03-010） |
| [r03-rp2040-error-011.md](./r03-rp2040-error-011.md) | 错误码 | rp2040 | UART：UART 校验错误 PE 与配置不匹配 | RP2040 错误码速查表：UART 校验错误 PE 与配置不匹配（XIAO RP2040 · R03-011） |
| [r03-rp2040-error-012.md](./r03-rp2040-error-012.md) | 错误码 | rp2040 | UART：UART 波特率误差/乱码错误 | RP2040 错误码速查表：UART 波特率误差/乱码错误（Adafruit Feather RP2040 · R03-012） |
| [r03-rp2040-error-013.md](./r03-rp2040-error-013.md) | 错误码 | rp2040 | UART：UART TX/RX 接反/未共地错误 | RP2040 错误码速查表：UART TX/RX 接反/未共地错误（Raspberry Pi Pico · R03-013） |
| [r03-rp2040-error-014.md](./r03-rp2040-error-014.md) | 错误码 | rp2040 | UART：UART 流控 CTS 阻塞/死锁 | RP2040 错误码速查表：UART 流控 CTS 阻塞/死锁（Raspberry Pi Pico W · R03-014） |
| [r03-rp2040-error-015.md](./r03-rp2040-error-015.md) | 错误码 | rp2040 | UART：UART DMA+IDLE 丢帧/分包错误 | RP2040 错误码速查表：UART DMA+IDLE 丢帧/分包错误（Pico WH · R03-015） |
| [r03-rp2040-error-016.md](./r03-rp2040-error-016.md) | 错误码 | rp2040 | UART：UART RS485 方向切换丢包错误 | RP2040 错误码速查表：UART RS485 方向切换丢包错误（RP2040-Zero · R03-016） |
| [r03-rp2040-error-017.md](./r03-rp2040-error-017.md) | 错误码 | rp2040 | CAN：CAN 无 ACK/错误帧与总线关闭 | RP2040 错误码速查表：CAN 无 ACK/错误帧与总线关闭（XIAO RP2040 · R03-017） |
| [r03-rp2040-error-018.md](./r03-rp2040-error-018.md) | 错误码 | rp2040 | CAN：CAN 终端缺失与反射错误 | RP2040 错误码速查表：CAN 终端缺失与反射错误（Adafruit Feather RP2040 · R03-018） |
| [r03-rp2040-api-001.md](./r03-rp2040-api-001.md) | API 对照 | rp2040 | UART：UART 初始化与引脚配置 API | RP2040 API 对照速查表：UART 初始化与引脚配置 API（Raspberry Pi Pico · R03-001） |
| [r03-rp2040-api-002.md](./r03-rp2040-api-002.md) | API 对照 | rp2040 | UART：UART 轮询/中断收发 API | RP2040 API 对照速查表：UART 轮询/中断收发 API（Raspberry Pi Pico W · R03-002） |
| [r03-rp2040-api-003.md](./r03-rp2040-api-003.md) | API 对照 | rp2040 | UART：UART DMA 收发与空闲检测 API | RP2040 API 对照速查表：UART DMA 收发与空闲检测 API（Pico WH · R03-003） |
| [r03-rp2040-api-004.md](./r03-rp2040-api-004.md) | API 对照 | rp2040 | UART：UART 流控/RS485 方向 API | RP2040 API 对照速查表：UART 流控/RS485 方向 API（RP2040-Zero · R03-004） |
| [r03-rp2040-api-005.md](./r03-rp2040-api-005.md) | API 对照 | rp2040 | UART：UART 错误回调与标志清除 API | RP2040 API 对照速查表：UART 错误回调与标志清除 API（XIAO RP2040 · R03-005） |
| [r03-rp2040-api-006.md](./r03-rp2040-api-006.md) | API 对照 | rp2040 | UART：UART 环形缓冲/非阻塞 API | RP2040 API 对照速查表：UART 环形缓冲/非阻塞 API（Adafruit Feather RP2040 · R03-006） |
| [r03-rp2040-api-007.md](./r03-rp2040-api-007.md) | API 对照 | rp2040 | UART：UART 低功耗唤醒 API | RP2040 API 对照速查表：UART 低功耗唤醒 API（Raspberry Pi Pico · R03-007） |
| [r03-rp2040-api-008.md](./r03-rp2040-api-008.md) | API 对照 | rp2040 | UART：UART 不同 SDK 版本 API 差异 | RP2040 API 对照速查表：UART 不同 SDK 版本 API 差异（Raspberry Pi Pico W · R03-008） |
| [r03-rp2040-api-009.md](./r03-rp2040-api-009.md) | API 对照 | rp2040 | CAN：CAN 控制器初始化与位定时 API | RP2040 API 对照速查表：CAN 控制器初始化与位定时 API（Pico WH · R03-009） |
| [r03-rp2040-api-010.md](./r03-rp2040-api-010.md) | API 对照 | rp2040 | CAN：CAN 报文发送 API | RP2040 API 对照速查表：CAN 报文发送 API（RP2040-Zero · R03-010） |
| [r03-rp2040-api-011.md](./r03-rp2040-api-011.md) | API 对照 | rp2040 | CAN：CAN 报文接收与过滤器 API | RP2040 API 对照速查表：CAN 报文接收与过滤器 API（XIAO RP2040 · R03-011） |
| [r03-rp2040-api-012.md](./r03-rp2040-api-012.md) | API 对照 | rp2040 | CAN：CAN 中断/回调与错误处理 API | RP2040 API 对照速查表：CAN 中断/回调与错误处理 API（Adafruit Feather RP2040 · R03-012） |
| [r03-rp2040-api-013.md](./r03-rp2040-api-013.md) | API 对照 | rp2040 | CAN：CAN 错误状态/恢复 API | RP2040 API 对照速查表：CAN 错误状态/恢复 API（Raspberry Pi Pico · R03-013） |
| [r03-rp2040-api-014.md](./r03-rp2040-api-014.md) | API 对照 | rp2040 | CAN：CAN 2.0B 帧格式与发送 API | RP2040 API 对照速查表：CAN 2.0B 帧格式与发送 API（Raspberry Pi Pico W · R03-014） |
| [r03-rp2040-api-015.md](./r03-rp2040-api-015.md) | API 对照 | rp2040 | CAN：CAN 收发器控制/低功耗 API | RP2040 API 对照速查表：CAN 收发器控制/低功耗 API（Pico WH · R03-015） |
| [r03-rp2040-api-016.md](./r03-rp2040-api-016.md) | API 对照 | rp2040 | CAN：CAN 不同 SDK/协议栈 API 差异 | RP2040 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（RP2040-Zero · R03-016） |
| [r03-rp2040-api-017.md](./r03-rp2040-api-017.md) | API 对照 | rp2040 | I2C：I2C 主机初始化与写寄存器 API | RP2040 API 对照速查表：I2C 主机初始化与写寄存器 API（XIAO RP2040 · R03-017） |
| [r03-rp2040-api-018.md](./r03-rp2040-api-018.md) | API 对照 | rp2040 | I2C：I2C 读寄存器/批量读写 API | RP2040 API 对照速查表：I2C 读寄存器/批量读写 API（Adafruit Feather RP2040 · R03-018） |
| [r03-rp2040-porting-001.md](./r03-rp2040-porting-001.md) | 移植/验证 | rp2040 | CAN：CAN 控制器/BTR 位定时迁移 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——CAN 控制器/BTR 位定时迁移（ESP32-S3 → RP2040 · R03-001） |
| [r03-rp2040-porting-002.md](./r03-rp2040-porting-002.md) | 移植/验证 | rp2040 | CAN：CAN 过滤器/邮箱/FIFO 迁移 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——CAN 过滤器/邮箱/FIFO 迁移（ESP32-S3 → RP2040 · R03-002） |
| [r03-rp2040-porting-003.md](./r03-rp2040-porting-003.md) | 移植/验证 | rp2040 | CAN：CAN 收发器/终端/隔离迁移 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——CAN 收发器/终端/隔离迁移（RP2350 → RP2040 · R03-003） |
| [r03-rp2040-porting-004.md](./r03-rp2040-porting-004.md) | 移植/验证 | rp2040 | CAN：CAN 中断/错误状态迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——CAN 中断/错误状态迁移（nRF52 → RP2040 · R03-004） |
| [r03-rp2040-porting-005.md](./r03-rp2040-porting-005.md) | 移植/验证 | rp2040 | CAN：CAN 2.0B 升级迁移 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——CAN 2.0B 升级迁移（STM32F4 → RP2040 · R03-005） |
| [r03-rp2040-porting-006.md](./r03-rp2040-porting-006.md) | 移植/验证 | rp2040 | CAN：CAN 协议栈/CANopen/UDS 迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——CAN 协议栈/CANopen/UDS 迁移（nRF52 → RP2040 · R03-006） |
| [r03-rp2040-porting-007.md](./r03-rp2040-porting-007.md) | 移植/验证 | rp2040 | CAN：CAN 收发器待机/低功耗迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——CAN 收发器待机/低功耗迁移（nRF52 → RP2040 · R03-007） |
| [r03-rp2040-porting-008.md](./r03-rp2040-porting-008.md) | 移植/验证 | rp2040 | CAN：CAN 错误恢复/总线关闭迁移 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——CAN 错误恢复/总线关闭迁移（STM32F4 → RP2040 · R03-008） |
| [r03-rp2040-porting-009.md](./r03-rp2040-porting-009.md) | 移植/验证 | rp2040 | I2C：I2C 主机 API/寄存器迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——I2C 主机 API/寄存器迁移（nRF52 → RP2040 · R03-009） |
| [r03-rp2040-porting-010.md](./r03-rp2040-porting-010.md) | 移植/验证 | rp2040 | I2C：I2C 引脚/上拉/电平迁移 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——I2C 引脚/上拉/电平迁移（RP2350 → RP2040 · R03-010） |
| [r03-rp2040-porting-011.md](./r03-rp2040-porting-011.md) | 移植/验证 | rp2040 | I2C：I2C 时钟/时序与地址迁移 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——I2C 时钟/时序与地址迁移（nRF52 → RP2040 · R03-011） |
| [r03-rp2040-porting-012.md](./r03-rp2040-porting-012.md) | 移植/验证 | rp2040 | I2C：I2C 中断/DMA 迁移 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——I2C 中断/DMA 迁移（STM32F4 → RP2040 · R03-012） |
| [r03-rp2040-rp2350-cross-pinout-001.md](./r03-rp2040-rp2350-cross-pinout-001.md) | 引脚映射 | rp2040-rp2350-cross | I2C：I2C 总线电容与上拉电阻核算 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：I2C 总线电容与上拉电阻核算（RP2040 ↔ RP2350 · R03-001） |
| [r03-rp2040-rp2350-cross-pinout-002.md](./r03-rp2040-rp2350-cross-pinout-002.md) | 引脚映射 | rp2040-rp2350-cross | I2C：I2C 400kHz/1MHz 模式引脚电气 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（RP2040 ↔ RP2350 · R03-002） |
| [r03-rp2040-rp2350-cross-pinout-003.md](./r03-rp2040-rp2350-cross-pinout-003.md) | 引脚映射 | rp2040-rp2350-cross | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（RP2040 ↔ RP2350 · R03-003） |
| [r03-rp2040-rp2350-cross-pinout-004.md](./r03-rp2040-rp2350-cross-pinout-004.md) | 引脚映射 | rp2040-rp2350-cross | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（RP2040 ↔ RP2350 · R03-004） |
| [r03-rp2040-rp2350-cross-pinout-005.md](./r03-rp2040-rp2350-cross-pinout-005.md) | 引脚映射 | rp2040-rp2350-cross | SPI：SPI 多从机 CS 引脚与片选扩展 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（RP2040 ↔ RP2350 · R03-005） |
| [r03-rp2040-rp2350-cross-pinout-006.md](./r03-rp2040-rp2350-cross-pinout-006.md) | 引脚映射 | rp2040-rp2350-cross | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（RP2040 ↔ RP2350 · R03-006） |
| [r03-rp2040-rp2350-cross-pinout-007.md](./r03-rp2040-rp2350-cross-pinout-007.md) | 引脚映射 | rp2040-rp2350-cross | SPI：SPI DMA 通道与引脚复用 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI DMA 通道与引脚复用（RP2040 ↔ RP2350 · R03-007） |
| [r03-rp2040-rp2350-cross-pinout-008.md](./r03-rp2040-rp2350-cross-pinout-008.md) | 引脚映射 | rp2040-rp2350-cross | SPI：SPI Flash/存储启动占用引脚避让 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI Flash/存储启动占用引脚避让（RP2040 ↔ RP2350 · R03-008） |
| [r03-rp2040-rp2350-cross-pinout-009.md](./r03-rp2040-rp2350-cross-pinout-009.md) | 引脚映射 | rp2040-rp2350-cross | SPI：SPI 串联电阻与电平转换引脚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 串联电阻与电平转换引脚（RP2040 ↔ RP2350 · R03-009） |
| [r03-rp2040-rp2350-cross-periph-001.md](./r03-rp2040-rp2350-cross-periph-001.md) | 外设/寄存器 | rp2040-rp2350-cross | SPI：SPI CRC/校验与错误标志寄存器 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（RP2040 ↔ RP2350 · R03-001） |
| [r03-rp2040-rp2350-cross-periph-002.md](./r03-rp2040-rp2350-cross-periph-002.md) | 外设/寄存器 | rp2040-rp2350-cross | SPI：SPI 四线 QSPI 控制与地址模式 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（RP2040 ↔ RP2350 · R03-002） |
| [r03-rp2040-rp2350-cross-periph-003.md](./r03-rp2040-rp2350-cross-periph-003.md) | 外设/寄存器 | rp2040-rp2350-cross | UART：UART 控制寄存器与使能位配置 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART 控制寄存器与使能位配置（RP2040 ↔ RP2350 · R03-003） |
| [r03-rp2040-rp2350-cross-periph-004.md](./r03-rp2040-rp2350-cross-periph-004.md) | 外设/寄存器 | rp2040-rp2350-cross | UART：UART 波特率寄存器与误差计算 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART 波特率寄存器与误差计算（RP2040 ↔ RP2350 · R03-004） |
| [r03-rp2040-rp2350-cross-periph-005.md](./r03-rp2040-rp2350-cross-periph-005.md) | 外设/寄存器 | rp2040-rp2350-cross | UART：UART 状态寄存器与 ORE/FE/PE 标志 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（RP2040 ↔ RP2350 · R03-005） |
| [r03-rp2040-rp2350-cross-periph-006.md](./r03-rp2040-rp2350-cross-periph-006.md) | 外设/寄存器 | rp2040-rp2350-cross | UART：UART 中断使能与接收/发送中断 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART 中断使能与接收/发送中断（RP2040 ↔ RP2350 · R03-006） |
| [r03-rp2040-rp2350-cross-periph-007.md](./r03-rp2040-rp2350-cross-periph-007.md) | 外设/寄存器 | rp2040-rp2350-cross | UART：UART DMA 与 IDLE 断帧寄存器 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（RP2040 ↔ RP2350 · R03-007） |
| [r03-rp2040-rp2350-cross-wiring-001.md](./r03-rp2040-rp2350-cross-wiring-001.md) | 模块接线 | rp2040-rp2350-cross | UART：UART 逻辑分析仪解码接线 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：UART 逻辑分析仪解码接线（RP2040 ↔ RP2350 · R03-001） |
| [r03-rp2040-rp2350-cross-wiring-002.md](./r03-rp2040-rp2350-cross-wiring-002.md) | 模块接线 | rp2040-rp2350-cross | UART：UART 多机通信与地址接线 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：UART 多机通信与地址接线（RP2040 ↔ RP2350 · R03-002） |
| [r03-rp2040-rp2350-cross-wiring-003.md](./r03-rp2040-rp2350-cross-wiring-003.md) | 模块接线 | rp2040-rp2350-cross | CAN：CAN 收发器模块与 120Ω 终端 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：CAN 收发器模块与 120Ω 终端（RP2040 ↔ RP2350 · R03-003） |
| [r03-rp2040-rp2350-cross-wiring-004.md](./r03-rp2040-rp2350-cross-wiring-004.md) | 模块接线 | rp2040-rp2350-cross | CAN：CAN/CAN FD 收发器与分裂终端接线 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（RP2040 ↔ RP2350 · R03-004） |
| [r03-rp2040-rp2350-cross-wiring-005.md](./r03-rp2040-rp2350-cross-wiring-005.md) | 模块接线 | rp2040-rp2350-cross | CAN：CAN 隔离收发器与隔离电源接线 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：CAN 隔离收发器与隔离电源接线（RP2040 ↔ RP2350 · R03-005） |
| [r03-rp2040-rp2350-cross-toolchain-001.md](./r03-rp2040-rp2350-cross-toolchain-001.md) | 工具链命令 | rp2040-rp2350-cross | CAN：CAN 日志回放与总线负载测试 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：CAN 日志回放与总线负载测试（RP2040 ↔ RP2350 · R03-001） |
| [r03-rp2040-rp2350-cross-toolchain-002.md](./r03-rp2040-rp2350-cross-toolchain-002.md) | 工具链命令 | rp2040-rp2350-cross | CAN：CAN 固件烧录与回环测试命令 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：CAN 固件烧录与回环测试命令（RP2040 ↔ RP2350 · R03-002） |
| [r03-rp2040-rp2350-cross-toolchain-003.md](./r03-rp2040-rp2350-cross-toolchain-003.md) | 工具链命令 | rp2040-rp2350-cross | I2C：I2C 扫描与寄存器读写命令 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：I2C 扫描与寄存器读写命令（RP2040 ↔ RP2350 · R03-003） |
| [r03-rp2040-rp2350-cross-toolchain-004.md](./r03-rp2040-rp2350-cross-toolchain-004.md) | 工具链命令 | rp2040-rp2350-cross | I2C：I2C SDK 初始化与设备探测命令 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：I2C SDK 初始化与设备探测命令（RP2040 ↔ RP2350 · R03-004） |
| [r03-rp2040-rp2350-cross-toolchain-005.md](./r03-rp2040-rp2350-cross-toolchain-005.md) | 工具链命令 | rp2040-rp2350-cross | I2C：I2C 时钟/上拉测量与波形捕获 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（RP2040 ↔ RP2350 · R03-005） |
| [r03-rp2040-rp2350-cross-toolchain-006.md](./r03-rp2040-rp2350-cross-toolchain-006.md) | 工具链命令 | rp2040-rp2350-cross | I2C：I2C 总线恢复 9 时钟命令与脚本 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（RP2040 ↔ RP2350 · R03-006） |
| [r03-rp2040-rp2350-cross-error-001.md](./r03-rp2040-rp2350-cross-error-001.md) | 错误码 | rp2040-rp2350-cross | I2C：I2C DMA/中断标志未清错误 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：I2C DMA/中断标志未清错误（RP2040 ↔ RP2350 · R03-001） |
| [r03-rp2040-rp2350-cross-error-002.md](./r03-rp2040-rp2350-cross-error-002.md) | 错误码 | rp2040-rp2350-cross | I2C：I2C 电平/ESD 导致的随机错误 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：I2C 电平/ESD 导致的随机错误（RP2040 ↔ RP2350 · R03-002） |
| [r03-rp2040-rp2350-cross-error-003.md](./r03-rp2040-rp2350-cross-error-003.md) | 错误码 | rp2040-rp2350-cross | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（RP2040 ↔ RP2350 · R03-003） |
| [r03-rp2040-rp2350-cross-error-004.md](./r03-rp2040-rp2350-cross-error-004.md) | 错误码 | rp2040-rp2350-cross | SPI：SPI 片选 CS 错误与 MODF | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：SPI 片选 CS 错误与 MODF（RP2040 ↔ RP2350 · R03-004） |
| [r03-rp2040-rp2350-cross-error-005.md](./r03-rp2040-rp2350-cross-error-005.md) | 错误码 | rp2040-rp2350-cross | SPI：SPI 时钟过高/走线导致的误码 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：SPI 时钟过高/走线导致的误码（RP2040 ↔ RP2350 · R03-005） |
| [r03-rp2040-rp2350-cross-api-001.md](./r03-rp2040-rp2350-cross-api-001.md) | API 对照 | rp2040-rp2350-cross | SPI：SPI 从机模式 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：SPI 从机模式 API（RP2040 ↔ RP2350 · R03-001） |
| [r03-rp2040-rp2350-cross-api-002.md](./r03-rp2040-rp2350-cross-api-002.md) | API 对照 | rp2040-rp2350-cross | SPI：SPI 不同 SDK 版本 API 差异 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：SPI 不同 SDK 版本 API 差异（RP2040 ↔ RP2350 · R03-002） |
| [r03-rp2040-rp2350-cross-api-003.md](./r03-rp2040-rp2350-cross-api-003.md) | API 对照 | rp2040-rp2350-cross | UART：UART 初始化与引脚配置 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：UART 初始化与引脚配置 API（RP2040 ↔ RP2350 · R03-003） |
| [r03-rp2040-rp2350-cross-api-004.md](./r03-rp2040-rp2350-cross-api-004.md) | API 对照 | rp2040-rp2350-cross | UART：UART 轮询/中断收发 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：UART 轮询/中断收发 API（RP2040 ↔ RP2350 · R03-004） |
| [r03-rp2040-rp2350-cross-api-005.md](./r03-rp2040-rp2350-cross-api-005.md) | API 对照 | rp2040-rp2350-cross | UART：UART DMA 收发与空闲检测 API | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：UART DMA 收发与空闲检测 API（RP2040 ↔ RP2350 · R03-005） |
| [r03-rp2040-rp2350-cross-porting-001.md](./r03-rp2040-rp2350-cross-porting-001.md) | 移植/验证 | rp2040-rp2350-cross | UART：UART 自动下载/调试口迁移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——UART 自动下载/调试口迁移（RP2040 ↔ RP2350 · R03-001） |
| [r03-rp2040-rp2350-cross-porting-002.md](./r03-rp2040-rp2350-cross-porting-002.md) | 移植/验证 | rp2040-rp2350-cross | UART：UART 低功耗/LPUART 迁移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——UART 低功耗/LPUART 迁移（RP2040 ↔ RP2350 · R03-002） |
| [r03-rp2040-rp2350-cross-porting-003.md](./r03-rp2040-rp2350-cross-porting-003.md) | 移植/验证 | rp2040-rp2350-cross | CAN：CAN 控制器/BTR 位定时迁移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——CAN 控制器/BTR 位定时迁移（RP2040 ↔ RP2350 · R03-003） |
| [r03-rp2350-pinout-001.md](./r03-rp2350-pinout-001.md) | 引脚映射 | rp2350 | I2C：I2C 开漏输出与 5V 电平转换引脚 | RP2350 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（Raspberry Pi Pico 2 · R03-001） |
| [r03-rp2350-pinout-002.md](./r03-rp2350-pinout-002.md) | 引脚映射 | rp2350 | I2C：I2C 时钟拉伸与总线恢复引脚 | RP2350 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（Raspberry Pi Pico 2 W · R03-002） |
| [r03-rp2350-pinout-003.md](./r03-rp2350-pinout-003.md) | 引脚映射 | rp2350 | I2C：I2C 地址扫描与冲突排查引脚 | RP2350 引脚映射速查表：I2C 地址扫描与冲突排查引脚（RP2350-Zero · R03-003） |
| [r03-rp2350-pinout-004.md](./r03-rp2350-pinout-004.md) | 引脚映射 | rp2350 | I2C：I2C 主机/从机引脚角色与地址脚 | RP2350 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（Adafruit Feather RP2350 · R03-004） |
| [r03-rp2350-pinout-005.md](./r03-rp2350-pinout-005.md) | 引脚映射 | rp2350 | I2C：I2C 总线电容与上拉电阻核算 | RP2350 引脚映射速查表：I2C 总线电容与上拉电阻核算（Pimoroni Pico Plus 2 · R03-005） |
| [r03-rp2350-pinout-006.md](./r03-rp2350-pinout-006.md) | 引脚映射 | rp2350 | I2C：I2C 400kHz/1MHz 模式引脚电气 | RP2350 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（Raspberry Pi Pico 2 · R03-006） |
| [r03-rp2350-pinout-007.md](./r03-rp2350-pinout-007.md) | 引脚映射 | rp2350 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | RP2350 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（Raspberry Pi Pico 2 W · R03-007） |
| [r03-rp2350-pinout-008.md](./r03-rp2350-pinout-008.md) | 引脚映射 | rp2350 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | RP2350 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（RP2350-Zero · R03-008） |
| [r03-rp2350-pinout-009.md](./r03-rp2350-pinout-009.md) | 引脚映射 | rp2350 | SPI：SPI 多从机 CS 引脚与片选扩展 | RP2350 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（Adafruit Feather RP2350 · R03-009） |
| [r03-rp2350-pinout-010.md](./r03-rp2350-pinout-010.md) | 引脚映射 | rp2350 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | RP2350 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Pimoroni Pico Plus 2 · R03-010） |
| [r03-rp2350-pinout-011.md](./r03-rp2350-pinout-011.md) | 引脚映射 | rp2350 | SPI：SPI DMA 通道与引脚复用 | RP2350 引脚映射速查表：SPI DMA 通道与引脚复用（Raspberry Pi Pico 2 · R03-011） |
| [r03-rp2350-pinout-012.md](./r03-rp2350-pinout-012.md) | 引脚映射 | rp2350 | SPI：SPI Flash/存储启动占用引脚避让 | RP2350 引脚映射速查表：SPI Flash/存储启动占用引脚避让（Raspberry Pi Pico 2 W · R03-012） |
| [r03-rp2350-pinout-013.md](./r03-rp2350-pinout-013.md) | 引脚映射 | rp2350 | SPI：SPI 串联电阻与电平转换引脚 | RP2350 引脚映射速查表：SPI 串联电阻与电平转换引脚（RP2350-Zero · R03-013） |
| [r03-rp2350-periph-001.md](./r03-rp2350-periph-001.md) | 外设/寄存器 | rp2350 | SPI：SPI 波特率预分频与时钟模式 | RP2350 外设/寄存器速查表：SPI 波特率预分频与时钟模式（Raspberry Pi Pico 2 · R03-001） |
| [r03-rp2350-periph-002.md](./r03-rp2350-periph-002.md) | 外设/寄存器 | rp2350 | SPI：SPI 数据寄存器与 8/16 位帧 | RP2350 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（Raspberry Pi Pico 2 W · R03-002） |
| [r03-rp2350-periph-003.md](./r03-rp2350-periph-003.md) | 外设/寄存器 | rp2350 | SPI：SPI DMA 发送/接收与中断标志 | RP2350 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（RP2350-Zero · R03-003） |
| [r03-rp2350-periph-004.md](./r03-rp2350-periph-004.md) | 外设/寄存器 | rp2350 | SPI：SPI 片选软件/硬件管理与 MODF | RP2350 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（Adafruit Feather RP2350 · R03-004） |
| [r03-rp2350-periph-005.md](./r03-rp2350-periph-005.md) | 外设/寄存器 | rp2350 | SPI：SPI CRC/校验与错误标志寄存器 | RP2350 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（Pimoroni Pico Plus 2 · R03-005） |
| [r03-rp2350-periph-006.md](./r03-rp2350-periph-006.md) | 外设/寄存器 | rp2350 | SPI：SPI 四线 QSPI 控制与地址模式 | RP2350 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（Raspberry Pi Pico 2 · R03-006） |
| [r03-rp2350-periph-007.md](./r03-rp2350-periph-007.md) | 外设/寄存器 | rp2350 | UART：UART 控制寄存器与使能位配置 | RP2350 外设/寄存器速查表：UART 控制寄存器与使能位配置（Raspberry Pi Pico 2 W · R03-007） |
| [r03-rp2350-periph-008.md](./r03-rp2350-periph-008.md) | 外设/寄存器 | rp2350 | UART：UART 波特率寄存器与误差计算 | RP2350 外设/寄存器速查表：UART 波特率寄存器与误差计算（RP2350-Zero · R03-008） |
| [r03-rp2350-periph-009.md](./r03-rp2350-periph-009.md) | 外设/寄存器 | rp2350 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | RP2350 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（Adafruit Feather RP2350 · R03-009） |
| [r03-rp2350-periph-010.md](./r03-rp2350-periph-010.md) | 外设/寄存器 | rp2350 | UART：UART 中断使能与接收/发送中断 | RP2350 外设/寄存器速查表：UART 中断使能与接收/发送中断（Pimoroni Pico Plus 2 · R03-010） |
| [r03-rp2350-periph-011.md](./r03-rp2350-periph-011.md) | 外设/寄存器 | rp2350 | UART：UART DMA 与 IDLE 断帧寄存器 | RP2350 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Raspberry Pi Pico 2 · R03-011） |
| [r03-rp2350-wiring-001.md](./r03-rp2350-wiring-001.md) | 模块接线 | rp2350 | UART：UART RS232 电平转换接线 | RP2350 模块接线速查表：UART RS232 电平转换接线（Raspberry Pi Pico 2 · R03-001） |
| [r03-rp2350-wiring-002.md](./r03-rp2350-wiring-002.md) | 模块接线 | rp2350 | UART：UART RS485 半双工接线与终端 | RP2350 模块接线速查表：UART RS485 半双工接线与终端（Raspberry Pi Pico 2 W · R03-002） |
| [r03-rp2350-wiring-003.md](./r03-rp2350-wiring-003.md) | 模块接线 | rp2350 | UART：UART 自动下载/一键烧录接线 | RP2350 模块接线速查表：UART 自动下载/一键烧录接线（RP2350-Zero · R03-003） |
| [r03-rp2350-wiring-004.md](./r03-rp2350-wiring-004.md) | 模块接线 | rp2350 | UART：UART 隔离串口与浪涌保护 | RP2350 模块接线速查表：UART 隔离串口与浪涌保护（Adafruit Feather RP2350 · R03-004） |
| [r03-rp2350-wiring-005.md](./r03-rp2350-wiring-005.md) | 模块接线 | rp2350 | UART：UART 逻辑分析仪解码接线 | RP2350 模块接线速查表：UART 逻辑分析仪解码接线（Pimoroni Pico Plus 2 · R03-005） |
| [r03-rp2350-wiring-006.md](./r03-rp2350-wiring-006.md) | 模块接线 | rp2350 | UART：UART 多机通信与地址接线 | RP2350 模块接线速查表：UART 多机通信与地址接线（Raspberry Pi Pico 2 · R03-006） |
| [r03-rp2350-wiring-007.md](./r03-rp2350-wiring-007.md) | 模块接线 | rp2350 | CAN：CAN 收发器模块与 120Ω 终端 | RP2350 模块接线速查表：CAN 收发器模块与 120Ω 终端（Raspberry Pi Pico 2 W · R03-007） |
| [r03-rp2350-toolchain-001.md](./r03-rp2350-toolchain-001.md) | 工具链命令 | rp2350 | CAN：CAN 错误计数与状态查询命令 | RP2350 工具链命令速查表：CAN 错误计数与状态查询命令（Raspberry Pi Pico 2 · R03-001） |
| [r03-rp2350-toolchain-002.md](./r03-rp2350-toolchain-002.md) | 工具链命令 | rp2350 | CAN：CAN 2.0B 配置与 mtu 设置命令 | RP2350 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（Raspberry Pi Pico 2 W · R03-002） |
| [r03-rp2350-toolchain-003.md](./r03-rp2350-toolchain-003.md) | 工具链命令 | rp2350 | CAN：CAN 位定时/采样点计算命令 | RP2350 工具链命令速查表：CAN 位定时/采样点计算命令（RP2350-Zero · R03-003） |
| [r03-rp2350-toolchain-004.md](./r03-rp2350-toolchain-004.md) | 工具链命令 | rp2350 | CAN：CAN 终端电阻测量与拓扑检查 | RP2350 工具链命令速查表：CAN 终端电阻测量与拓扑检查（Adafruit Feather RP2350 · R03-004） |
| [r03-rp2350-toolchain-005.md](./r03-rp2350-toolchain-005.md) | 工具链命令 | rp2350 | CAN：CAN 日志回放与总线负载测试 | RP2350 工具链命令速查表：CAN 日志回放与总线负载测试（Pimoroni Pico Plus 2 · R03-005） |
| [r03-rp2350-toolchain-006.md](./r03-rp2350-toolchain-006.md) | 工具链命令 | rp2350 | CAN：CAN 固件烧录与回环测试命令 | RP2350 工具链命令速查表：CAN 固件烧录与回环测试命令（Raspberry Pi Pico 2 · R03-006） |
| [r03-rp2350-toolchain-007.md](./r03-rp2350-toolchain-007.md) | 工具链命令 | rp2350 | I2C：I2C 扫描与寄存器读写命令 | RP2350 工具链命令速查表：I2C 扫描与寄存器读写命令（Raspberry Pi Pico 2 W · R03-007） |
| [r03-rp2350-toolchain-008.md](./r03-rp2350-toolchain-008.md) | 工具链命令 | rp2350 | I2C：I2C SDK 初始化与设备探测命令 | RP2350 工具链命令速查表：I2C SDK 初始化与设备探测命令（RP2350-Zero · R03-008） |
| [r03-rp2350-toolchain-009.md](./r03-rp2350-toolchain-009.md) | 工具链命令 | rp2350 | I2C：I2C 时钟/上拉测量与波形捕获 | RP2350 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（Adafruit Feather RP2350 · R03-009） |
| [r03-rp2350-toolchain-010.md](./r03-rp2350-toolchain-010.md) | 工具链命令 | rp2350 | I2C：I2C 总线恢复 9 时钟命令与脚本 | RP2350 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Pimoroni Pico Plus 2 · R03-010） |
| [r03-rp2350-error-001.md](./r03-rp2350-error-001.md) | 错误码 | rp2350 | I2C：I2C 总线忙/SCL 被拉低超时 | RP2350 错误码速查表：I2C 总线忙/SCL 被拉低超时（Raspberry Pi Pico 2 · R03-001） |
| [r03-rp2350-error-002.md](./r03-rp2350-error-002.md) | 错误码 | rp2350 | I2C：I2C 时钟拉伸超时与恢复失败 | RP2350 错误码速查表：I2C 时钟拉伸超时与恢复失败（Raspberry Pi Pico 2 W · R03-002） |
| [r03-rp2350-error-003.md](./r03-rp2350-error-003.md) | 错误码 | rp2350 | I2C：I2C FIFO 溢出/接收丢失 | RP2350 错误码速查表：I2C FIFO 溢出/接收丢失（RP2350-Zero · R03-003） |
| [r03-rp2350-error-004.md](./r03-rp2350-error-004.md) | 错误码 | rp2350 | I2C：I2C 引脚复用/上拉导致的电平错误 | RP2350 错误码速查表：I2C 引脚复用/上拉导致的电平错误（Adafruit Feather RP2350 · R03-004） |
| [r03-rp2350-error-005.md](./r03-rp2350-error-005.md) | 错误码 | rp2350 | I2C：I2C DMA/中断标志未清错误 | RP2350 错误码速查表：I2C DMA/中断标志未清错误（Pimoroni Pico Plus 2 · R03-005） |
| [r03-rp2350-error-006.md](./r03-rp2350-error-006.md) | 错误码 | rp2350 | I2C：I2C 电平/ESD 导致的随机错误 | RP2350 错误码速查表：I2C 电平/ESD 导致的随机错误（Raspberry Pi Pico 2 · R03-006） |
| [r03-rp2350-error-007.md](./r03-rp2350-error-007.md) | 错误码 | rp2350 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | RP2350 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（Raspberry Pi Pico 2 W · R03-007） |
| [r03-rp2350-api-001.md](./r03-rp2350-api-001.md) | API 对照 | rp2350 | SPI：SPI DMA/中断传输 API | RP2350 API 对照速查表：SPI DMA/中断传输 API（Raspberry Pi Pico 2 · R03-001） |
| [r03-rp2350-api-002.md](./r03-rp2350-api-002.md) | API 对照 | rp2350 | SPI：SPI 多从机设备添加/片选 API | RP2350 API 对照速查表：SPI 多从机设备添加/片选 API（Raspberry Pi Pico 2 W · R03-002） |
| [r03-rp2350-api-003.md](./r03-rp2350-api-003.md) | API 对照 | rp2350 | SPI：SPI 传输超时/错误处理 API | RP2350 API 对照速查表：SPI 传输超时/错误处理 API（RP2350-Zero · R03-003） |
| [r03-rp2350-api-004.md](./r03-rp2350-api-004.md) | API 对照 | rp2350 | SPI：SPI QSPI/四线模式 API | RP2350 API 对照速查表：SPI QSPI/四线模式 API（Adafruit Feather RP2350 · R03-004） |
| [r03-rp2350-api-005.md](./r03-rp2350-api-005.md) | API 对照 | rp2350 | SPI：SPI 从机模式 API | RP2350 API 对照速查表：SPI 从机模式 API（Pimoroni Pico Plus 2 · R03-005） |
| [r03-rp2350-api-006.md](./r03-rp2350-api-006.md) | API 对照 | rp2350 | SPI：SPI 不同 SDK 版本 API 差异 | RP2350 API 对照速查表：SPI 不同 SDK 版本 API 差异（Raspberry Pi Pico 2 · R03-006） |
| [r03-rp2350-api-007.md](./r03-rp2350-api-007.md) | API 对照 | rp2350 | UART：UART 初始化与引脚配置 API | RP2350 API 对照速查表：UART 初始化与引脚配置 API（Raspberry Pi Pico 2 W · R03-007） |
| [r03-rp2350-porting-001.md](./r03-rp2350-porting-001.md) | 移植/验证 | rp2350 | UART：UART 中断/DMA/IDLE 迁移 | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——UART 中断/DMA/IDLE 迁移（STM32F4 → RP2350 · R03-001） |
| [r03-rp2350-porting-002.md](./r03-rp2350-porting-002.md) | 移植/验证 | rp2350 | UART：UART RS485 方向控制迁移 | RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——UART RS485 方向控制迁移（RP2040 → RP2350 · R03-002） |
| [r03-rp2350-porting-003.md](./r03-rp2350-porting-003.md) | 移植/验证 | rp2350 | UART：UART 错误回调迁移 | RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——UART 错误回调迁移（ESP32-S3 → RP2350 · R03-003） |
| [r03-rp2350-porting-004.md](./r03-rp2350-porting-004.md) | 移植/验证 | rp2350 | UART：UART 日志/协议栈迁移 | RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——UART 日志/协议栈迁移（ESP32-S3 → RP2350 · R03-004） |
| [r03-rp2350-porting-005.md](./r03-rp2350-porting-005.md) | 移植/验证 | rp2350 | UART：UART 自动下载/调试口迁移 | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——UART 自动下载/调试口迁移（nRF52 → RP2350 · R03-005） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 250 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 3 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 43 |
| PWM/定时输出 | 65 |
| 电源/低功耗 | 59 |
| 电机/执行器 | 55 |
| 电池/充电管理 | 28 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rp2040 | 150 | 引脚映射 33、外设/寄存器 27、模块接线 18、工具链命令 24、错误码 18、API 对照 18、移植/验证 12 |
| rp2350 | 60 | 引脚映射 13、外设/寄存器 11、模块接线 7、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| rp2040-rp2350-cross | 40 | 引脚映射 9、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-rp2040-pinout-001.md](./r04-rp2040-pinout-001.md) | 引脚映射 | rp2040 | 电机/执行器：限位开关与急停输入（引脚与电气） | RP2040 引脚映射速查表：限位开关与急停输入（引脚与电气）（Raspberry Pi Pico · R04-001） |
| [r04-rp2040-pinout-002.md](./r04-rp2040-pinout-002.md) | 引脚映射 | rp2040 | 电机/执行器：舵机供电与 PWM（引脚与电气） | RP2040 引脚映射速查表：舵机供电与 PWM（引脚与电气）（Raspberry Pi Pico W · R04-002） |
| [r04-rp2040-pinout-003.md](./r04-rp2040-pinout-003.md) | 引脚映射 | rp2040 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | RP2040 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（Pico WH · R04-003） |
| [r04-rp2040-pinout-004.md](./r04-rp2040-pinout-004.md) | 引脚映射 | rp2040 | 电池/充电管理：电池电压采样与分压（引脚与电气） | RP2040 引脚映射速查表：电池电压采样与分压（引脚与电气）（RP2040-Zero · R04-004） |
| [r04-rp2040-pinout-005.md](./r04-rp2040-pinout-005.md) | 引脚映射 | rp2040 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | RP2040 引脚映射速查表：充电芯片使能与状态（引脚与电气）（XIAO RP2040 · R04-005） |
| [r04-rp2040-pinout-006.md](./r04-rp2040-pinout-006.md) | 引脚映射 | rp2040 | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | RP2040 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Adafruit Feather RP2040 · R04-006） |
| [r04-rp2040-pinout-007.md](./r04-rp2040-pinout-007.md) | 引脚映射 | rp2040 | 电池/充电管理：NTC 温度采样（引脚与电气） | RP2040 引脚映射速查表：NTC 温度采样（引脚与电气）（Raspberry Pi Pico · R04-007） |
| [r04-rp2040-pinout-008.md](./r04-rp2040-pinout-008.md) | 引脚映射 | rp2040 | 电池/充电管理：欠压与过流保护（引脚与电气） | RP2040 引脚映射速查表：欠压与过流保护（引脚与电气）（Raspberry Pi Pico W · R04-008） |
| [r04-rp2040-pinout-009.md](./r04-rp2040-pinout-009.md) | 引脚映射 | rp2040 | 电池/充电管理：电池保护板与均衡（引脚与电气） | RP2040 引脚映射速查表：电池保护板与均衡（引脚与电气）（Pico WH · R04-009） |
| [r04-rp2040-pinout-010.md](./r04-rp2040-pinout-010.md) | 引脚映射 | rp2040 | 电池/充电管理：电源路径与 USB 电池切换（引脚与电气） | RP2040 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（RP2040-Zero · R04-010） |
| [r04-rp2040-pinout-011.md](./r04-rp2040-pinout-011.md) | 引脚映射 | rp2040 | 电池/充电管理：低功耗续航与休眠（引脚与电气） | RP2040 引脚映射速查表：低功耗续航与休眠（引脚与电气）（XIAO RP2040 · R04-011） |
| [r04-rp2040-pinout-012.md](./r04-rp2040-pinout-012.md) | 引脚映射 | rp2040 | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | RP2040 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（Adafruit Feather RP2040 · R04-012） |
| [r04-rp2040-pinout-013.md](./r04-rp2040-pinout-013.md) | 引脚映射 | rp2040 | ADC/模拟采样：ADC 参考电压与去耦（引脚与电气） | RP2040 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（Raspberry Pi Pico · R04-013） |
| [r04-rp2040-pinout-014.md](./r04-rp2040-pinout-014.md) | 引脚映射 | rp2040 | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | RP2040 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（Raspberry Pi Pico W · R04-014） |
| [r04-rp2040-pinout-015.md](./r04-rp2040-pinout-015.md) | 引脚映射 | rp2040 | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | RP2040 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（Pico WH · R04-015） |
| [r04-rp2040-pinout-016.md](./r04-rp2040-pinout-016.md) | 引脚映射 | rp2040 | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | RP2040 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（RP2040-Zero · R04-016） |
| [r04-rp2040-pinout-017.md](./r04-rp2040-pinout-017.md) | 引脚映射 | rp2040 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | RP2040 引脚映射速查表：ADC 校准与线性化（引脚与电气）（XIAO RP2040 · R04-017） |
| [r04-rp2040-pinout-018.md](./r04-rp2040-pinout-018.md) | 引脚映射 | rp2040 | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | RP2040 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（Adafruit Feather RP2040 · R04-018） |
| [r04-rp2040-pinout-019.md](./r04-rp2040-pinout-019.md) | 引脚映射 | rp2040 | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | RP2040 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（Raspberry Pi Pico · R04-019） |
| [r04-rp2040-pinout-020.md](./r04-rp2040-pinout-020.md) | 引脚映射 | rp2040 | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | RP2040 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（Raspberry Pi Pico W · R04-020） |
| [r04-rp2040-pinout-021.md](./r04-rp2040-pinout-021.md) | 引脚映射 | rp2040 | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | RP2040 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（Pico WH · R04-021） |
| [r04-rp2040-pinout-022.md](./r04-rp2040-pinout-022.md) | 引脚映射 | rp2040 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | RP2040 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（RP2040-Zero · R04-022） |
| [r04-rp2040-pinout-023.md](./r04-rp2040-pinout-023.md) | 引脚映射 | rp2040 | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | RP2040 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（XIAO RP2040 · R04-023） |
| [r04-rp2040-pinout-024.md](./r04-rp2040-pinout-024.md) | 引脚映射 | rp2040 | PWM/定时输出：PWM 调光与限流（引脚与电气） | RP2040 引脚映射速查表：PWM 调光与限流（引脚与电气）（Adafruit Feather RP2040 · R04-024） |
| [r04-rp2040-pinout-025.md](./r04-rp2040-pinout-025.md) | 引脚映射 | rp2040 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | RP2040 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（Raspberry Pi Pico · R04-025） |
| [r04-rp2040-pinout-026.md](./r04-rp2040-pinout-026.md) | 引脚映射 | rp2040 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | RP2040 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（Raspberry Pi Pico W · R04-026） |
| [r04-rp2040-pinout-027.md](./r04-rp2040-pinout-027.md) | 引脚映射 | rp2040 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | RP2040 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（Pico WH · R04-027） |
| [r04-rp2040-pinout-028.md](./r04-rp2040-pinout-028.md) | 引脚映射 | rp2040 | 电源/低功耗：主电源输入与稳压（引脚与电气） | RP2040 引脚映射速查表：主电源输入与稳压（引脚与电气）（RP2040-Zero · R04-028） |
| [r04-rp2040-pinout-029.md](./r04-rp2040-pinout-029.md) | 引脚映射 | rp2040 | 电源/低功耗：电源去耦与地回流（引脚与电气） | RP2040 引脚映射速查表：电源去耦与地回流（引脚与电气）（XIAO RP2040 · R04-029） |
| [r04-rp2040-pinout-030.md](./r04-rp2040-pinout-030.md) | 引脚映射 | rp2040 | 电源/低功耗：复位与上电时序（引脚与电气） | RP2040 引脚映射速查表：复位与上电时序（引脚与电气）（Adafruit Feather RP2040 · R04-030） |
| [r04-rp2040-pinout-031.md](./r04-rp2040-pinout-031.md) | 引脚映射 | rp2040 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | RP2040 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Raspberry Pi Pico · R04-031） |
| [r04-rp2040-pinout-032.md](./r04-rp2040-pinout-032.md) | 引脚映射 | rp2040 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | RP2040 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（Raspberry Pi Pico W · R04-032） |
| [r04-rp2040-pinout-033.md](./r04-rp2040-pinout-033.md) | 引脚映射 | rp2040 | 电源/低功耗：核心电压与电源域（引脚与电气） | RP2040 引脚映射速查表：核心电压与电源域（引脚与电气）（Pico WH · R04-033） |
| [r04-rp2040-periph-001.md](./r04-rp2040-periph-001.md) | 外设/寄存器 | rp2040 | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | RP2040 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（Raspberry Pi Pico · R04-001） |
| [r04-rp2040-periph-002.md](./r04-rp2040-periph-002.md) | 外设/寄存器 | rp2040 | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | RP2040 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（Raspberry Pi Pico W · R04-002） |
| [r04-rp2040-periph-003.md](./r04-rp2040-periph-003.md) | 外设/寄存器 | rp2040 | ADC/模拟采样：ADC 多通道扫描与 DMA（寄存器与配置） | RP2040 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（Pico WH · R04-003） |
| [r04-rp2040-periph-004.md](./r04-rp2040-periph-004.md) | 外设/寄存器 | rp2040 | ADC/模拟采样：ADC 校准与线性化（寄存器与配置） | RP2040 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（RP2040-Zero · R04-004） |
| [r04-rp2040-periph-005.md](./r04-rp2040-periph-005.md) | 外设/寄存器 | rp2040 | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | RP2040 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（XIAO RP2040 · R04-005） |
| [r04-rp2040-periph-006.md](./r04-rp2040-periph-006.md) | 外设/寄存器 | rp2040 | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | RP2040 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（Adafruit Feather RP2040 · R04-006） |
| [r04-rp2040-periph-007.md](./r04-rp2040-periph-007.md) | 外设/寄存器 | rp2040 | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | RP2040 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（Raspberry Pi Pico · R04-007） |
| [r04-rp2040-periph-008.md](./r04-rp2040-periph-008.md) | 外设/寄存器 | rp2040 | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | RP2040 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（Raspberry Pi Pico W · R04-008） |
| [r04-rp2040-periph-009.md](./r04-rp2040-periph-009.md) | 外设/寄存器 | rp2040 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | RP2040 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（Pico WH · R04-009） |
| [r04-rp2040-periph-010.md](./r04-rp2040-periph-010.md) | 外设/寄存器 | rp2040 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | RP2040 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（RP2040-Zero · R04-010） |
| [r04-rp2040-periph-011.md](./r04-rp2040-periph-011.md) | 外设/寄存器 | rp2040 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | RP2040 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（XIAO RP2040 · R04-011） |
| [r04-rp2040-periph-012.md](./r04-rp2040-periph-012.md) | 外设/寄存器 | rp2040 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | RP2040 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（Adafruit Feather RP2040 · R04-012） |
| [r04-rp2040-periph-013.md](./r04-rp2040-periph-013.md) | 外设/寄存器 | rp2040 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | RP2040 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Raspberry Pi Pico · R04-013） |
| [r04-rp2040-periph-014.md](./r04-rp2040-periph-014.md) | 外设/寄存器 | rp2040 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | RP2040 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（Raspberry Pi Pico W · R04-014） |
| [r04-rp2040-periph-015.md](./r04-rp2040-periph-015.md) | 外设/寄存器 | rp2040 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | RP2040 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（Pico WH · R04-015） |
| [r04-rp2040-periph-016.md](./r04-rp2040-periph-016.md) | 外设/寄存器 | rp2040 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | RP2040 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（RP2040-Zero · R04-016） |
| [r04-rp2040-periph-017.md](./r04-rp2040-periph-017.md) | 外设/寄存器 | rp2040 | 电源/低功耗：复位与上电时序（寄存器与配置） | RP2040 外设/寄存器速查表：复位与上电时序（寄存器与配置）（XIAO RP2040 · R04-017） |
| [r04-rp2040-periph-018.md](./r04-rp2040-periph-018.md) | 外设/寄存器 | rp2040 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | RP2040 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（Adafruit Feather RP2040 · R04-018） |
| [r04-rp2040-periph-019.md](./r04-rp2040-periph-019.md) | 外设/寄存器 | rp2040 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | RP2040 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（Raspberry Pi Pico · R04-019） |
| [r04-rp2040-periph-020.md](./r04-rp2040-periph-020.md) | 外设/寄存器 | rp2040 | 电源/低功耗：核心电压与电源域（寄存器与配置） | RP2040 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（Raspberry Pi Pico W · R04-020） |
| [r04-rp2040-periph-021.md](./r04-rp2040-periph-021.md) | 外设/寄存器 | rp2040 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | RP2040 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（Pico WH · R04-021） |
| [r04-rp2040-periph-022.md](./r04-rp2040-periph-022.md) | 外设/寄存器 | rp2040 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | RP2040 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（RP2040-Zero · R04-022） |
| [r04-rp2040-periph-023.md](./r04-rp2040-periph-023.md) | 外设/寄存器 | rp2040 | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | RP2040 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（XIAO RP2040 · R04-023） |
| [r04-rp2040-periph-024.md](./r04-rp2040-periph-024.md) | 外设/寄存器 | rp2040 | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | RP2040 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（Adafruit Feather RP2040 · R04-024） |
| [r04-rp2040-periph-025.md](./r04-rp2040-periph-025.md) | 外设/寄存器 | rp2040 | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | RP2040 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（Raspberry Pi Pico · R04-025） |
| [r04-rp2040-periph-026.md](./r04-rp2040-periph-026.md) | 外设/寄存器 | rp2040 | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | RP2040 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（Raspberry Pi Pico W · R04-026） |
| [r04-rp2040-periph-027.md](./r04-rp2040-periph-027.md) | 外设/寄存器 | rp2040 | 电机/执行器：电机电流采样（寄存器与配置） | RP2040 外设/寄存器速查表：电机电流采样（寄存器与配置）（Pico WH · R04-027） |
| [r04-rp2040-wiring-001.md](./r04-rp2040-wiring-001.md) | 模块接线 | rp2040 | 电机/执行器：步进电机脉冲与方向（接线与保护） | RP2040 模块接线速查表：步进电机脉冲与方向（接线与保护）（Raspberry Pi Pico · R04-001） |
| [r04-rp2040-wiring-002.md](./r04-rp2040-wiring-002.md) | 模块接线 | rp2040 | 电机/执行器：编码器 A/B 相输入（接线与保护） | RP2040 模块接线速查表：编码器 A/B 相输入（接线与保护）（Raspberry Pi Pico W · R04-002） |
| [r04-rp2040-wiring-003.md](./r04-rp2040-wiring-003.md) | 模块接线 | rp2040 | 电机/执行器：电机电流采样（接线与保护） | RP2040 模块接线速查表：电机电流采样（接线与保护）（Pico WH · R04-003） |
| [r04-rp2040-wiring-004.md](./r04-rp2040-wiring-004.md) | 模块接线 | rp2040 | 电机/执行器：限位开关与急停输入（接线与保护） | RP2040 模块接线速查表：限位开关与急停输入（接线与保护）（RP2040-Zero · R04-004） |
| [r04-rp2040-wiring-005.md](./r04-rp2040-wiring-005.md) | 模块接线 | rp2040 | 电机/执行器：舵机供电与 PWM（接线与保护） | RP2040 模块接线速查表：舵机供电与 PWM（接线与保护）（XIAO RP2040 · R04-005） |
| [r04-rp2040-wiring-006.md](./r04-rp2040-wiring-006.md) | 模块接线 | rp2040 | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | RP2040 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（Adafruit Feather RP2040 · R04-006） |
| [r04-rp2040-wiring-007.md](./r04-rp2040-wiring-007.md) | 模块接线 | rp2040 | 电池/充电管理：电池电压采样与分压（接线与保护） | RP2040 模块接线速查表：电池电压采样与分压（接线与保护）（Raspberry Pi Pico · R04-007） |
| [r04-rp2040-wiring-008.md](./r04-rp2040-wiring-008.md) | 模块接线 | rp2040 | 电池/充电管理：充电芯片使能与状态（接线与保护） | RP2040 模块接线速查表：充电芯片使能与状态（接线与保护）（Raspberry Pi Pico W · R04-008） |
| [r04-rp2040-wiring-009.md](./r04-rp2040-wiring-009.md) | 模块接线 | rp2040 | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | RP2040 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（Pico WH · R04-009） |
| [r04-rp2040-wiring-010.md](./r04-rp2040-wiring-010.md) | 模块接线 | rp2040 | 电池/充电管理：NTC 温度采样（接线与保护） | RP2040 模块接线速查表：NTC 温度采样（接线与保护）（RP2040-Zero · R04-010） |
| [r04-rp2040-wiring-011.md](./r04-rp2040-wiring-011.md) | 模块接线 | rp2040 | 电池/充电管理：欠压与过流保护（接线与保护） | RP2040 模块接线速查表：欠压与过流保护（接线与保护）（XIAO RP2040 · R04-011） |
| [r04-rp2040-wiring-012.md](./r04-rp2040-wiring-012.md) | 模块接线 | rp2040 | 电池/充电管理：电池保护板与均衡（接线与保护） | RP2040 模块接线速查表：电池保护板与均衡（接线与保护）（Adafruit Feather RP2040 · R04-012） |
| [r04-rp2040-wiring-013.md](./r04-rp2040-wiring-013.md) | 模块接线 | rp2040 | 电池/充电管理：电源路径与 USB 电池切换（接线与保护） | RP2040 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（Raspberry Pi Pico · R04-013） |
| [r04-rp2040-wiring-014.md](./r04-rp2040-wiring-014.md) | 模块接线 | rp2040 | 电池/充电管理：低功耗续航与休眠（接线与保护） | RP2040 模块接线速查表：低功耗续航与休眠（接线与保护）（Raspberry Pi Pico W · R04-014） |
| [r04-rp2040-wiring-015.md](./r04-rp2040-wiring-015.md) | 模块接线 | rp2040 | ADC/模拟采样：ADC 通道分配与输入引脚（接线与保护） | RP2040 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（Pico WH · R04-015） |
| [r04-rp2040-wiring-016.md](./r04-rp2040-wiring-016.md) | 模块接线 | rp2040 | ADC/模拟采样：ADC 参考电压与去耦（接线与保护） | RP2040 模块接线速查表：ADC 参考电压与去耦（接线与保护）（RP2040-Zero · R04-016） |
| [r04-rp2040-wiring-017.md](./r04-rp2040-wiring-017.md) | 模块接线 | rp2040 | ADC/模拟采样：ADC 采样时间与输入阻抗（接线与保护） | RP2040 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（XIAO RP2040 · R04-017） |
| [r04-rp2040-wiring-018.md](./r04-rp2040-wiring-018.md) | 模块接线 | rp2040 | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | RP2040 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（Adafruit Feather RP2040 · R04-018） |
| [r04-rp2040-toolchain-001.md](./r04-rp2040-toolchain-001.md) | 工具链命令 | rp2040 | ADC/模拟采样：ADC 校准与线性化（命令与验证） | RP2040 工具链命令速查表：ADC 校准与线性化（命令与验证）（Raspberry Pi Pico · R04-001） |
| [r04-rp2040-toolchain-002.md](./r04-rp2040-toolchain-002.md) | 工具链命令 | rp2040 | ADC/模拟采样：ADC 噪声滤波与平均值（命令与验证） | RP2040 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（Raspberry Pi Pico W · R04-002） |
| [r04-rp2040-toolchain-003.md](./r04-rp2040-toolchain-003.md) | 工具链命令 | rp2040 | ADC/模拟采样：ADC 过压保护与误差预算（命令与验证） | RP2040 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（Pico WH · R04-003） |
| [r04-rp2040-toolchain-004.md](./r04-rp2040-toolchain-004.md) | 工具链命令 | rp2040 | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | RP2040 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（RP2040-Zero · R04-004） |
| [r04-rp2040-toolchain-005.md](./r04-rp2040-toolchain-005.md) | 工具链命令 | rp2040 | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | RP2040 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（XIAO RP2040 · R04-005） |
| [r04-rp2040-toolchain-006.md](./r04-rp2040-toolchain-006.md) | 工具链命令 | rp2040 | PWM/定时输出：PWM 互补输出与死区（命令与验证） | RP2040 工具链命令速查表：PWM 互补输出与死区（命令与验证）（Adafruit Feather RP2040 · R04-006） |
| [r04-rp2040-toolchain-007.md](./r04-rp2040-toolchain-007.md) | 工具链命令 | rp2040 | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | RP2040 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Raspberry Pi Pico · R04-007） |
| [r04-rp2040-toolchain-008.md](./r04-rp2040-toolchain-008.md) | 工具链命令 | rp2040 | PWM/定时输出：PWM 调光与限流（命令与验证） | RP2040 工具链命令速查表：PWM 调光与限流（命令与验证）（Raspberry Pi Pico W · R04-008） |
| [r04-rp2040-toolchain-009.md](./r04-rp2040-toolchain-009.md) | 工具链命令 | rp2040 | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | RP2040 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（Pico WH · R04-009） |
| [r04-rp2040-toolchain-010.md](./r04-rp2040-toolchain-010.md) | 工具链命令 | rp2040 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | RP2040 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（RP2040-Zero · R04-010） |
| [r04-rp2040-toolchain-011.md](./r04-rp2040-toolchain-011.md) | 工具链命令 | rp2040 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | RP2040 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（XIAO RP2040 · R04-011） |
| [r04-rp2040-toolchain-012.md](./r04-rp2040-toolchain-012.md) | 工具链命令 | rp2040 | 电源/低功耗：主电源输入与稳压（命令与验证） | RP2040 工具链命令速查表：主电源输入与稳压（命令与验证）（Adafruit Feather RP2040 · R04-012） |
| [r04-rp2040-toolchain-013.md](./r04-rp2040-toolchain-013.md) | 工具链命令 | rp2040 | 电源/低功耗：电源去耦与地回流（命令与验证） | RP2040 工具链命令速查表：电源去耦与地回流（命令与验证）（Raspberry Pi Pico · R04-013） |
| [r04-rp2040-toolchain-014.md](./r04-rp2040-toolchain-014.md) | 工具链命令 | rp2040 | 电源/低功耗：复位与上电时序（命令与验证） | RP2040 工具链命令速查表：复位与上电时序（命令与验证）（Raspberry Pi Pico W · R04-014） |
| [r04-rp2040-toolchain-015.md](./r04-rp2040-toolchain-015.md) | 工具链命令 | rp2040 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | RP2040 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（Pico WH · R04-015） |
| [r04-rp2040-toolchain-016.md](./r04-rp2040-toolchain-016.md) | 工具链命令 | rp2040 | 电源/低功耗：低功耗模式与唤醒（命令与验证） | RP2040 工具链命令速查表：低功耗模式与唤醒（命令与验证）（RP2040-Zero · R04-016） |
| [r04-rp2040-toolchain-017.md](./r04-rp2040-toolchain-017.md) | 工具链命令 | rp2040 | 电源/低功耗：核心电压与电源域（命令与验证） | RP2040 工具链命令速查表：核心电压与电源域（命令与验证）（XIAO RP2040 · R04-017） |
| [r04-rp2040-toolchain-018.md](./r04-rp2040-toolchain-018.md) | 工具链命令 | rp2040 | 电源/低功耗：电流采样与功耗测量（命令与验证） | RP2040 工具链命令速查表：电流采样与功耗测量（命令与验证）（Adafruit Feather RP2040 · R04-018） |
| [r04-rp2040-toolchain-019.md](./r04-rp2040-toolchain-019.md) | 工具链命令 | rp2040 | 电源/低功耗：保险丝与反接保护（命令与验证） | RP2040 工具链命令速查表：保险丝与反接保护（命令与验证）（Raspberry Pi Pico · R04-019） |
| [r04-rp2040-toolchain-020.md](./r04-rp2040-toolchain-020.md) | 工具链命令 | rp2040 | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | RP2040 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（Raspberry Pi Pico W · R04-020） |
| [r04-rp2040-toolchain-021.md](./r04-rp2040-toolchain-021.md) | 工具链命令 | rp2040 | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | RP2040 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（Pico WH · R04-021） |
| [r04-rp2040-toolchain-022.md](./r04-rp2040-toolchain-022.md) | 工具链命令 | rp2040 | 电机/执行器：步进电机脉冲与方向（命令与验证） | RP2040 工具链命令速查表：步进电机脉冲与方向（命令与验证）（RP2040-Zero · R04-022） |
| [r04-rp2040-toolchain-023.md](./r04-rp2040-toolchain-023.md) | 工具链命令 | rp2040 | 电机/执行器：编码器 A/B 相输入（命令与验证） | RP2040 工具链命令速查表：编码器 A/B 相输入（命令与验证）（XIAO RP2040 · R04-023） |
| [r04-rp2040-toolchain-024.md](./r04-rp2040-toolchain-024.md) | 工具链命令 | rp2040 | 电机/执行器：电机电流采样（命令与验证） | RP2040 工具链命令速查表：电机电流采样（命令与验证）（Adafruit Feather RP2040 · R04-024） |
| [r04-rp2040-error-001.md](./r04-rp2040-error-001.md) | 错误码 | rp2040 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | RP2040 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（Raspberry Pi Pico · R04-001） |
| [r04-rp2040-error-002.md](./r04-rp2040-error-002.md) | 错误码 | rp2040 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | RP2040 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（Raspberry Pi Pico W · R04-002） |
| [r04-rp2040-error-003.md](./r04-rp2040-error-003.md) | 错误码 | rp2040 | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | RP2040 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（Pico WH · R04-003） |
| [r04-rp2040-error-004.md](./r04-rp2040-error-004.md) | 错误码 | rp2040 | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | RP2040 错误码速查表：ADC 校准与线性化（定位与恢复）（RP2040-Zero · R04-004） |
| [r04-rp2040-error-005.md](./r04-rp2040-error-005.md) | 错误码 | rp2040 | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | RP2040 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（XIAO RP2040 · R04-005） |
| [r04-rp2040-error-006.md](./r04-rp2040-error-006.md) | 错误码 | rp2040 | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | RP2040 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（Adafruit Feather RP2040 · R04-006） |
| [r04-rp2040-error-007.md](./r04-rp2040-error-007.md) | 错误码 | rp2040 | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | RP2040 错误码速查表：PWM 定时器与输出通道（定位与恢复）（Raspberry Pi Pico · R04-007） |
| [r04-rp2040-error-008.md](./r04-rp2040-error-008.md) | 错误码 | rp2040 | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | RP2040 错误码速查表：PWM 频率与占空比计算（定位与恢复）（Raspberry Pi Pico W · R04-008） |
| [r04-rp2040-error-009.md](./r04-rp2040-error-009.md) | 错误码 | rp2040 | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | RP2040 错误码速查表：PWM 互补输出与死区（定位与恢复）（Pico WH · R04-009） |
| [r04-rp2040-error-010.md](./r04-rp2040-error-010.md) | 错误码 | rp2040 | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | RP2040 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（RP2040-Zero · R04-010） |
| [r04-rp2040-error-011.md](./r04-rp2040-error-011.md) | 错误码 | rp2040 | PWM/定时输出：PWM 调光与限流（定位与恢复） | RP2040 错误码速查表：PWM 调光与限流（定位与恢复）（XIAO RP2040 · R04-011） |
| [r04-rp2040-error-012.md](./r04-rp2040-error-012.md) | 错误码 | rp2040 | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | RP2040 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（Adafruit Feather RP2040 · R04-012） |
| [r04-rp2040-error-013.md](./r04-rp2040-error-013.md) | 错误码 | rp2040 | PWM/定时输出：PWM 刹车与急停保护（定位与恢复） | RP2040 错误码速查表：PWM 刹车与急停保护（定位与恢复）（Raspberry Pi Pico · R04-013） |
| [r04-rp2040-error-014.md](./r04-rp2040-error-014.md) | 错误码 | rp2040 | PWM/定时输出：PWM 高频驱动与走线（定位与恢复） | RP2040 错误码速查表：PWM 高频驱动与走线（定位与恢复）（Raspberry Pi Pico W · R04-014） |
| [r04-rp2040-error-015.md](./r04-rp2040-error-015.md) | 错误码 | rp2040 | 电源/低功耗：主电源输入与稳压（定位与恢复） | RP2040 错误码速查表：主电源输入与稳压（定位与恢复）（Pico WH · R04-015） |
| [r04-rp2040-error-016.md](./r04-rp2040-error-016.md) | 错误码 | rp2040 | 电源/低功耗：电源去耦与地回流（定位与恢复） | RP2040 错误码速查表：电源去耦与地回流（定位与恢复）（RP2040-Zero · R04-016） |
| [r04-rp2040-error-017.md](./r04-rp2040-error-017.md) | 错误码 | rp2040 | 电源/低功耗：复位与上电时序（定位与恢复） | RP2040 错误码速查表：复位与上电时序（定位与恢复）（XIAO RP2040 · R04-017） |
| [r04-rp2040-error-018.md](./r04-rp2040-error-018.md) | 错误码 | rp2040 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | RP2040 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（Adafruit Feather RP2040 · R04-018） |
| [r04-rp2040-api-001.md](./r04-rp2040-api-001.md) | API 对照 | rp2040 | PWM/定时输出：PWM 调光与限流（API 与寄存器） | RP2040 API 对照速查表：PWM 调光与限流（API 与寄存器）（Raspberry Pi Pico · R04-001） |
| [r04-rp2040-api-002.md](./r04-rp2040-api-002.md) | API 对照 | rp2040 | PWM/定时输出：PWM 输入捕获与编码器（API 与寄存器） | RP2040 API 对照速查表：PWM 输入捕获与编码器（API 与寄存器）（Raspberry Pi Pico W · R04-002） |
| [r04-rp2040-api-003.md](./r04-rp2040-api-003.md) | API 对照 | rp2040 | PWM/定时输出：PWM 刹车与急停保护（API 与寄存器） | RP2040 API 对照速查表：PWM 刹车与急停保护（API 与寄存器）（Pico WH · R04-003） |
| [r04-rp2040-api-004.md](./r04-rp2040-api-004.md) | API 对照 | rp2040 | PWM/定时输出：PWM 高频驱动与走线（API 与寄存器） | RP2040 API 对照速查表：PWM 高频驱动与走线（API 与寄存器）（RP2040-Zero · R04-004） |
| [r04-rp2040-api-005.md](./r04-rp2040-api-005.md) | API 对照 | rp2040 | 电源/低功耗：主电源输入与稳压（API 与寄存器） | RP2040 API 对照速查表：主电源输入与稳压（API 与寄存器）（XIAO RP2040 · R04-005） |
| [r04-rp2040-api-006.md](./r04-rp2040-api-006.md) | API 对照 | rp2040 | 电源/低功耗：电源去耦与地回流（API 与寄存器） | RP2040 API 对照速查表：电源去耦与地回流（API 与寄存器）（Adafruit Feather RP2040 · R04-006） |
| [r04-rp2040-api-007.md](./r04-rp2040-api-007.md) | API 对照 | rp2040 | 电源/低功耗：复位与上电时序（API 与寄存器） | RP2040 API 对照速查表：复位与上电时序（API 与寄存器）（Raspberry Pi Pico · R04-007） |
| [r04-rp2040-api-008.md](./r04-rp2040-api-008.md) | API 对照 | rp2040 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | RP2040 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（Raspberry Pi Pico W · R04-008） |
| [r04-rp2040-api-009.md](./r04-rp2040-api-009.md) | API 对照 | rp2040 | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | RP2040 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（Pico WH · R04-009） |
| [r04-rp2040-api-010.md](./r04-rp2040-api-010.md) | API 对照 | rp2040 | 电源/低功耗：核心电压与电源域（API 与寄存器） | RP2040 API 对照速查表：核心电压与电源域（API 与寄存器）（RP2040-Zero · R04-010） |
| [r04-rp2040-api-011.md](./r04-rp2040-api-011.md) | API 对照 | rp2040 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | RP2040 API 对照速查表：电流采样与功耗测量（API 与寄存器）（XIAO RP2040 · R04-011） |
| [r04-rp2040-api-012.md](./r04-rp2040-api-012.md) | API 对照 | rp2040 | 电源/低功耗：保险丝与反接保护（API 与寄存器） | RP2040 API 对照速查表：保险丝与反接保护（API 与寄存器）（Adafruit Feather RP2040 · R04-012） |
| [r04-rp2040-api-013.md](./r04-rp2040-api-013.md) | API 对照 | rp2040 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | RP2040 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（Raspberry Pi Pico · R04-013） |
| [r04-rp2040-api-014.md](./r04-rp2040-api-014.md) | API 对照 | rp2040 | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | RP2040 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（Raspberry Pi Pico W · R04-014） |
| [r04-rp2040-api-015.md](./r04-rp2040-api-015.md) | API 对照 | rp2040 | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | RP2040 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（Pico WH · R04-015） |
| [r04-rp2040-api-016.md](./r04-rp2040-api-016.md) | API 对照 | rp2040 | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | RP2040 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（RP2040-Zero · R04-016） |
| [r04-rp2040-api-017.md](./r04-rp2040-api-017.md) | API 对照 | rp2040 | 电机/执行器：电机电流采样（API 与寄存器） | RP2040 API 对照速查表：电机电流采样（API 与寄存器）（XIAO RP2040 · R04-017） |
| [r04-rp2040-api-018.md](./r04-rp2040-api-018.md) | API 对照 | rp2040 | 电机/执行器：限位开关与急停输入（API 与寄存器） | RP2040 API 对照速查表：限位开关与急停输入（API 与寄存器）（Adafruit Feather RP2040 · R04-018） |
| [r04-rp2040-porting-001.md](./r04-rp2040-porting-001.md) | 移植/验证 | rp2040 | 电源/低功耗：低功耗模式与唤醒（迁移与回归） | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——低功耗模式与唤醒（迁移与回归）（RP2350 → RP2040 · R04-001） |
| [r04-rp2040-porting-002.md](./r04-rp2040-porting-002.md) | 移植/验证 | rp2040 | 电源/低功耗：核心电压与电源域（迁移与回归） | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——核心电压与电源域（迁移与回归）（STM32F4 → RP2040 · R04-002） |
| [r04-rp2040-porting-003.md](./r04-rp2040-porting-003.md) | 移植/验证 | rp2040 | 电源/低功耗：电流采样与功耗测量（迁移与回归） | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——电流采样与功耗测量（迁移与回归）（nRF52 → RP2040 · R04-003） |
| [r04-rp2040-porting-004.md](./r04-rp2040-porting-004.md) | 移植/验证 | rp2040 | 电源/低功耗：保险丝与反接保护（迁移与回归） | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——保险丝与反接保护（迁移与回归）（RP2350 → RP2040 · R04-004） |
| [r04-rp2040-porting-005.md](./r04-rp2040-porting-005.md) | 移植/验证 | rp2040 | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——直流电机 PWM/DIR 驱动（迁移与回归）（ESP32-S3 → RP2040 · R04-005） |
| [r04-rp2040-porting-006.md](./r04-rp2040-porting-006.md) | 移植/验证 | rp2040 | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——H 桥互补 PWM 与死区（迁移与回归）（ESP32-S3 → RP2040 · R04-006） |
| [r04-rp2040-porting-007.md](./r04-rp2040-porting-007.md) | 移植/验证 | rp2040 | 电机/执行器：步进电机脉冲与方向（迁移与回归） | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——步进电机脉冲与方向（迁移与回归）（RP2350 → RP2040 · R04-007） |
| [r04-rp2040-porting-008.md](./r04-rp2040-porting-008.md) | 移植/验证 | rp2040 | 电机/执行器：编码器 A/B 相输入（迁移与回归） | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——编码器 A/B 相输入（迁移与回归）（nRF52 → RP2040 · R04-008） |
| [r04-rp2040-porting-009.md](./r04-rp2040-porting-009.md) | 移植/验证 | rp2040 | 电机/执行器：电机电流采样（迁移与回归） | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——电机电流采样（迁移与回归）（nRF52 → RP2040 · R04-009） |
| [r04-rp2040-porting-010.md](./r04-rp2040-porting-010.md) | 移植/验证 | rp2040 | 电机/执行器：限位开关与急停输入（迁移与回归） | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——限位开关与急停输入（迁移与回归）（RP2350 → RP2040 · R04-010） |
| [r04-rp2040-porting-011.md](./r04-rp2040-porting-011.md) | 移植/验证 | rp2040 | 电机/执行器：舵机供电与 PWM（迁移与回归） | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——舵机供电与 PWM（迁移与回归）（STM32F4 → RP2040 · R04-011） |
| [r04-rp2040-porting-012.md](./r04-rp2040-porting-012.md) | 移植/验证 | rp2040 | 电机/执行器：MOSFET 栅极驱动与续流（迁移与回归） | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——MOSFET 栅极驱动与续流（迁移与回归）（ESP32-S3 → RP2040 · R04-012） |
| [r04-rp2040-rp2350-cross-pinout-001.md](./r04-rp2040-rp2350-cross-pinout-001.md) | 引脚映射 | rp2040-rp2350-cross | 电源/低功耗：保险丝与反接保护（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：保险丝与反接保护（引脚与电气）（RP2040 ↔ RP2350 · R04-001） |
| [r04-rp2040-rp2350-cross-pinout-002.md](./r04-rp2040-rp2350-cross-pinout-002.md) | 引脚映射 | rp2040-rp2350-cross | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（RP2040 ↔ RP2350 · R04-002） |
| [r04-rp2040-rp2350-cross-pinout-003.md](./r04-rp2040-rp2350-cross-pinout-003.md) | 引脚映射 | rp2040-rp2350-cross | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（RP2040 ↔ RP2350 · R04-003） |
| [r04-rp2040-rp2350-cross-pinout-004.md](./r04-rp2040-rp2350-cross-pinout-004.md) | 引脚映射 | rp2040-rp2350-cross | 电机/执行器：步进电机脉冲与方向（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（RP2040 ↔ RP2350 · R04-004） |
| [r04-rp2040-rp2350-cross-pinout-005.md](./r04-rp2040-rp2350-cross-pinout-005.md) | 引脚映射 | rp2040-rp2350-cross | 电机/执行器：编码器 A/B 相输入（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（RP2040 ↔ RP2350 · R04-005） |
| [r04-rp2040-rp2350-cross-pinout-006.md](./r04-rp2040-rp2350-cross-pinout-006.md) | 引脚映射 | rp2040-rp2350-cross | 电机/执行器：电机电流采样（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：电机电流采样（引脚与电气）（RP2040 ↔ RP2350 · R04-006） |
| [r04-rp2040-rp2350-cross-pinout-007.md](./r04-rp2040-rp2350-cross-pinout-007.md) | 引脚映射 | rp2040-rp2350-cross | 电机/执行器：限位开关与急停输入（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：限位开关与急停输入（引脚与电气）（RP2040 ↔ RP2350 · R04-007） |
| [r04-rp2040-rp2350-cross-pinout-008.md](./r04-rp2040-rp2350-cross-pinout-008.md) | 引脚映射 | rp2040-rp2350-cross | 电机/执行器：舵机供电与 PWM（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：舵机供电与 PWM（引脚与电气）（RP2040 ↔ RP2350 · R04-008） |
| [r04-rp2040-rp2350-cross-pinout-009.md](./r04-rp2040-rp2350-cross-pinout-009.md) | 引脚映射 | rp2040-rp2350-cross | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（RP2040 ↔ RP2350 · R04-009） |
| [r04-rp2040-rp2350-cross-periph-001.md](./r04-rp2040-rp2350-cross-periph-001.md) | 外设/寄存器 | rp2040-rp2350-cross | 电机/执行器：电机电流采样（寄存器与配置） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：电机电流采样（寄存器与配置）（RP2040 ↔ RP2350 · R04-001） |
| [r04-rp2040-rp2350-cross-periph-002.md](./r04-rp2040-rp2350-cross-periph-002.md) | 外设/寄存器 | rp2040-rp2350-cross | 电机/执行器：限位开关与急停输入（寄存器与配置） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（RP2040 ↔ RP2350 · R04-002） |
| [r04-rp2040-rp2350-cross-periph-003.md](./r04-rp2040-rp2350-cross-periph-003.md) | 外设/寄存器 | rp2040-rp2350-cross | 电机/执行器：舵机供电与 PWM（寄存器与配置） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（RP2040 ↔ RP2350 · R04-003） |
| [r04-rp2040-rp2350-cross-periph-004.md](./r04-rp2040-rp2350-cross-periph-004.md) | 外设/寄存器 | rp2040-rp2350-cross | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（RP2040 ↔ RP2350 · R04-004） |
| [r04-rp2040-rp2350-cross-periph-005.md](./r04-rp2040-rp2350-cross-periph-005.md) | 外设/寄存器 | rp2040-rp2350-cross | 电池/充电管理：电池电压采样与分压（寄存器与配置） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（RP2040 ↔ RP2350 · R04-005） |
| [r04-rp2040-rp2350-cross-periph-006.md](./r04-rp2040-rp2350-cross-periph-006.md) | 外设/寄存器 | rp2040-rp2350-cross | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（RP2040 ↔ RP2350 · R04-006） |
| [r04-rp2040-rp2350-cross-periph-007.md](./r04-rp2040-rp2350-cross-periph-007.md) | 外设/寄存器 | rp2040-rp2350-cross | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（RP2040 ↔ RP2350 · R04-007） |
| [r04-rp2040-rp2350-cross-wiring-001.md](./r04-rp2040-rp2350-cross-wiring-001.md) | 模块接线 | rp2040-rp2350-cross | 电池/充电管理：电池保护板与均衡（接线与保护） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：电池保护板与均衡（接线与保护）（RP2040 ↔ RP2350 · R04-001） |
| [r04-rp2040-rp2350-cross-wiring-002.md](./r04-rp2040-rp2350-cross-wiring-002.md) | 模块接线 | rp2040-rp2350-cross | 电池/充电管理：电源路径与 USB 电池切换（接线与保护） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（RP2040 ↔ RP2350 · R04-002） |
| [r04-rp2040-rp2350-cross-wiring-003.md](./r04-rp2040-rp2350-cross-wiring-003.md) | 模块接线 | rp2040-rp2350-cross | 电池/充电管理：低功耗续航与休眠（接线与保护） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：低功耗续航与休眠（接线与保护）（RP2040 ↔ RP2350 · R04-003） |
| [r04-rp2040-rp2350-cross-wiring-004.md](./r04-rp2040-rp2350-cross-wiring-004.md) | 模块接线 | rp2040-rp2350-cross | ADC/模拟采样：ADC 通道分配与输入引脚（接线与保护） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（RP2040 ↔ RP2350 · R04-004） |
| [r04-rp2040-rp2350-cross-wiring-005.md](./r04-rp2040-rp2350-cross-wiring-005.md) | 模块接线 | rp2040-rp2350-cross | ADC/模拟采样：ADC 参考电压与去耦（接线与保护） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：ADC 参考电压与去耦（接线与保护）（RP2040 ↔ RP2350 · R04-005） |
| [r04-rp2040-rp2350-cross-toolchain-001.md](./r04-rp2040-rp2350-cross-toolchain-001.md) | 工具链命令 | rp2040-rp2350-cross | 电机/执行器：舵机供电与 PWM（命令与验证） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：舵机供电与 PWM（命令与验证）（RP2040 ↔ RP2350 · R04-001） |
| [r04-rp2040-rp2350-cross-toolchain-002.md](./r04-rp2040-rp2350-cross-toolchain-002.md) | 工具链命令 | rp2040-rp2350-cross | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（RP2040 ↔ RP2350 · R04-002） |
| [r04-rp2040-rp2350-cross-toolchain-003.md](./r04-rp2040-rp2350-cross-toolchain-003.md) | 工具链命令 | rp2040-rp2350-cross | 电池/充电管理：电池电压采样与分压（命令与验证） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：电池电压采样与分压（命令与验证）（RP2040 ↔ RP2350 · R04-003） |
| [r04-rp2040-rp2350-cross-toolchain-004.md](./r04-rp2040-rp2350-cross-toolchain-004.md) | 工具链命令 | rp2040-rp2350-cross | 电池/充电管理：充电芯片使能与状态（命令与验证） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：充电芯片使能与状态（命令与验证）（RP2040 ↔ RP2350 · R04-004） |
| [r04-rp2040-rp2350-cross-toolchain-005.md](./r04-rp2040-rp2350-cross-toolchain-005.md) | 工具链命令 | rp2040-rp2350-cross | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（RP2040 ↔ RP2350 · R04-005） |
| [r04-rp2040-rp2350-cross-toolchain-006.md](./r04-rp2040-rp2350-cross-toolchain-006.md) | 工具链命令 | rp2040-rp2350-cross | 电池/充电管理：NTC 温度采样（命令与验证） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：NTC 温度采样（命令与验证）（RP2040 ↔ RP2350 · R04-006） |
| [r04-rp2040-rp2350-cross-error-001.md](./r04-rp2040-rp2350-cross-error-001.md) | 错误码 | rp2040-rp2350-cross | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（RP2040 ↔ RP2350 · R04-001） |
| [r04-rp2040-rp2350-cross-error-002.md](./r04-rp2040-rp2350-cross-error-002.md) | 错误码 | rp2040-rp2350-cross | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：PWM 定时器与输出通道（定位与恢复）（RP2040 ↔ RP2350 · R04-002） |
| [r04-rp2040-rp2350-cross-error-003.md](./r04-rp2040-rp2350-cross-error-003.md) | 错误码 | rp2040-rp2350-cross | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：PWM 频率与占空比计算（定位与恢复）（RP2040 ↔ RP2350 · R04-003） |
| [r04-rp2040-rp2350-cross-error-004.md](./r04-rp2040-rp2350-cross-error-004.md) | 错误码 | rp2040-rp2350-cross | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：PWM 互补输出与死区（定位与恢复）（RP2040 ↔ RP2350 · R04-004） |
| [r04-rp2040-rp2350-cross-error-005.md](./r04-rp2040-rp2350-cross-error-005.md) | 错误码 | rp2040-rp2350-cross | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（RP2040 ↔ RP2350 · R04-005） |
| [r04-rp2040-rp2350-cross-api-001.md](./r04-rp2040-rp2350-cross-api-001.md) | API 对照 | rp2040-rp2350-cross | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（RP2040 ↔ RP2350 · R04-001） |
| [r04-rp2040-rp2350-cross-api-002.md](./r04-rp2040-rp2350-cross-api-002.md) | API 对照 | rp2040-rp2350-cross | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（RP2040 ↔ RP2350 · R04-002） |
| [r04-rp2040-rp2350-cross-api-003.md](./r04-rp2040-rp2350-cross-api-003.md) | API 对照 | rp2040-rp2350-cross | 电源/低功耗：核心电压与电源域（API 与寄存器） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：核心电压与电源域（API 与寄存器）（RP2040 ↔ RP2350 · R04-003） |
| [r04-rp2040-rp2350-cross-api-004.md](./r04-rp2040-rp2350-cross-api-004.md) | API 对照 | rp2040-rp2350-cross | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：电流采样与功耗测量（API 与寄存器）（RP2040 ↔ RP2350 · R04-004） |
| [r04-rp2040-rp2350-cross-api-005.md](./r04-rp2040-rp2350-cross-api-005.md) | API 对照 | rp2040-rp2350-cross | 电源/低功耗：保险丝与反接保护（API 与寄存器） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：保险丝与反接保护（API 与寄存器）（RP2040 ↔ RP2350 · R04-005） |
| [r04-rp2040-rp2350-cross-porting-001.md](./r04-rp2040-rp2350-cross-porting-001.md) | 移植/验证 | rp2040-rp2350-cross | PWM/定时输出：PWM 输入捕获与编码器（迁移与回归） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——PWM 输入捕获与编码器（迁移与回归）（RP2040 ↔ RP2350 · R04-001） |
| [r04-rp2040-rp2350-cross-porting-002.md](./r04-rp2040-rp2350-cross-porting-002.md) | 移植/验证 | rp2040-rp2350-cross | PWM/定时输出：PWM 刹车与急停保护（迁移与回归） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——PWM 刹车与急停保护（迁移与回归）（RP2040 ↔ RP2350 · R04-002） |
| [r04-rp2040-rp2350-cross-porting-003.md](./r04-rp2040-rp2350-cross-porting-003.md) | 移植/验证 | rp2040-rp2350-cross | PWM/定时输出：PWM 高频驱动与走线（迁移与回归） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——PWM 高频驱动与走线（迁移与回归）（RP2040 ↔ RP2350 · R04-003） |
| [r04-rp2350-pinout-001.md](./r04-rp2350-pinout-001.md) | 引脚映射 | rp2350 | 电源/低功耗：核心电压与电源域（引脚与电气） | RP2350 引脚映射速查表：核心电压与电源域（引脚与电气）（Raspberry Pi Pico 2 · R04-001） |
| [r04-rp2350-pinout-002.md](./r04-rp2350-pinout-002.md) | 引脚映射 | rp2350 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | RP2350 引脚映射速查表：电流采样与功耗测量（引脚与电气）（Raspberry Pi Pico 2 W · R04-002） |
| [r04-rp2350-pinout-003.md](./r04-rp2350-pinout-003.md) | 引脚映射 | rp2350 | 电源/低功耗：保险丝与反接保护（引脚与电气） | RP2350 引脚映射速查表：保险丝与反接保护（引脚与电气）（RP2350-Zero · R04-003） |
| [r04-rp2350-pinout-004.md](./r04-rp2350-pinout-004.md) | 引脚映射 | rp2350 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | RP2350 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Adafruit Feather RP2350 · R04-004） |
| [r04-rp2350-pinout-005.md](./r04-rp2350-pinout-005.md) | 引脚映射 | rp2350 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | RP2350 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（Pimoroni Pico Plus 2 · R04-005） |
| [r04-rp2350-pinout-006.md](./r04-rp2350-pinout-006.md) | 引脚映射 | rp2350 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | RP2350 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Raspberry Pi Pico 2 · R04-006） |
| [r04-rp2350-pinout-007.md](./r04-rp2350-pinout-007.md) | 引脚映射 | rp2350 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | RP2350 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（Raspberry Pi Pico 2 W · R04-007） |
| [r04-rp2350-pinout-008.md](./r04-rp2350-pinout-008.md) | 引脚映射 | rp2350 | 电机/执行器：电机电流采样（引脚与电气） | RP2350 引脚映射速查表：电机电流采样（引脚与电气）（RP2350-Zero · R04-008） |
| [r04-rp2350-pinout-009.md](./r04-rp2350-pinout-009.md) | 引脚映射 | rp2350 | 电机/执行器：限位开关与急停输入（引脚与电气） | RP2350 引脚映射速查表：限位开关与急停输入（引脚与电气）（Adafruit Feather RP2350 · R04-009） |
| [r04-rp2350-pinout-010.md](./r04-rp2350-pinout-010.md) | 引脚映射 | rp2350 | 电机/执行器：舵机供电与 PWM（引脚与电气） | RP2350 引脚映射速查表：舵机供电与 PWM（引脚与电气）（Pimoroni Pico Plus 2 · R04-010） |
| [r04-rp2350-pinout-011.md](./r04-rp2350-pinout-011.md) | 引脚映射 | rp2350 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | RP2350 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（Raspberry Pi Pico 2 · R04-011） |
| [r04-rp2350-pinout-012.md](./r04-rp2350-pinout-012.md) | 引脚映射 | rp2350 | 电池/充电管理：电池电压采样与分压（引脚与电气） | RP2350 引脚映射速查表：电池电压采样与分压（引脚与电气）（Raspberry Pi Pico 2 W · R04-012） |
| [r04-rp2350-pinout-013.md](./r04-rp2350-pinout-013.md) | 引脚映射 | rp2350 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | RP2350 引脚映射速查表：充电芯片使能与状态（引脚与电气）（RP2350-Zero · R04-013） |
| [r04-rp2350-periph-001.md](./r04-rp2350-periph-001.md) | 外设/寄存器 | rp2350 | ADC/模拟采样：ADC 多通道扫描与 DMA（寄存器与配置） | RP2350 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（Raspberry Pi Pico 2 · R04-001） |
| [r04-rp2350-periph-002.md](./r04-rp2350-periph-002.md) | 外设/寄存器 | rp2350 | ADC/模拟采样：ADC 校准与线性化（寄存器与配置） | RP2350 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（Raspberry Pi Pico 2 W · R04-002） |
| [r04-rp2350-periph-003.md](./r04-rp2350-periph-003.md) | 外设/寄存器 | rp2350 | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | RP2350 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（RP2350-Zero · R04-003） |
| [r04-rp2350-periph-004.md](./r04-rp2350-periph-004.md) | 外设/寄存器 | rp2350 | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | RP2350 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（Adafruit Feather RP2350 · R04-004） |
| [r04-rp2350-periph-005.md](./r04-rp2350-periph-005.md) | 外设/寄存器 | rp2350 | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | RP2350 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（Pimoroni Pico Plus 2 · R04-005） |
| [r04-rp2350-periph-006.md](./r04-rp2350-periph-006.md) | 外设/寄存器 | rp2350 | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | RP2350 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（Raspberry Pi Pico 2 · R04-006） |
| [r04-rp2350-periph-007.md](./r04-rp2350-periph-007.md) | 外设/寄存器 | rp2350 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | RP2350 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（Raspberry Pi Pico 2 W · R04-007） |
| [r04-rp2350-periph-008.md](./r04-rp2350-periph-008.md) | 外设/寄存器 | rp2350 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | RP2350 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（RP2350-Zero · R04-008） |
| [r04-rp2350-periph-009.md](./r04-rp2350-periph-009.md) | 外设/寄存器 | rp2350 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | RP2350 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（Adafruit Feather RP2350 · R04-009） |
| [r04-rp2350-periph-010.md](./r04-rp2350-periph-010.md) | 外设/寄存器 | rp2350 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | RP2350 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（Pimoroni Pico Plus 2 · R04-010） |
| [r04-rp2350-periph-011.md](./r04-rp2350-periph-011.md) | 外设/寄存器 | rp2350 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | RP2350 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Raspberry Pi Pico 2 · R04-011） |
| [r04-rp2350-wiring-001.md](./r04-rp2350-wiring-001.md) | 模块接线 | rp2350 | 电源/低功耗：电源去耦与地回流（接线与保护） | RP2350 模块接线速查表：电源去耦与地回流（接线与保护）（Raspberry Pi Pico 2 · R04-001） |
| [r04-rp2350-wiring-002.md](./r04-rp2350-wiring-002.md) | 模块接线 | rp2350 | 电源/低功耗：复位与上电时序（接线与保护） | RP2350 模块接线速查表：复位与上电时序（接线与保护）（Raspberry Pi Pico 2 W · R04-002） |
| [r04-rp2350-wiring-003.md](./r04-rp2350-wiring-003.md) | 模块接线 | rp2350 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | RP2350 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（RP2350-Zero · R04-003） |
| [r04-rp2350-wiring-004.md](./r04-rp2350-wiring-004.md) | 模块接线 | rp2350 | 电源/低功耗：低功耗模式与唤醒（接线与保护） | RP2350 模块接线速查表：低功耗模式与唤醒（接线与保护）（Adafruit Feather RP2350 · R04-004） |
| [r04-rp2350-wiring-005.md](./r04-rp2350-wiring-005.md) | 模块接线 | rp2350 | 电源/低功耗：核心电压与电源域（接线与保护） | RP2350 模块接线速查表：核心电压与电源域（接线与保护）（Pimoroni Pico Plus 2 · R04-005） |
| [r04-rp2350-wiring-006.md](./r04-rp2350-wiring-006.md) | 模块接线 | rp2350 | 电源/低功耗：电流采样与功耗测量（接线与保护） | RP2350 模块接线速查表：电流采样与功耗测量（接线与保护）（Raspberry Pi Pico 2 · R04-006） |
| [r04-rp2350-wiring-007.md](./r04-rp2350-wiring-007.md) | 模块接线 | rp2350 | 电源/低功耗：保险丝与反接保护（接线与保护） | RP2350 模块接线速查表：保险丝与反接保护（接线与保护）（Raspberry Pi Pico 2 W · R04-007） |
| [r04-rp2350-toolchain-001.md](./r04-rp2350-toolchain-001.md) | 工具链命令 | rp2350 | ADC/模拟采样：ADC 过压保护与误差预算（命令与验证） | RP2350 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（Raspberry Pi Pico 2 · R04-001） |
| [r04-rp2350-toolchain-002.md](./r04-rp2350-toolchain-002.md) | 工具链命令 | rp2350 | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | RP2350 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（Raspberry Pi Pico 2 W · R04-002） |
| [r04-rp2350-toolchain-003.md](./r04-rp2350-toolchain-003.md) | 工具链命令 | rp2350 | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | RP2350 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（RP2350-Zero · R04-003） |
| [r04-rp2350-toolchain-004.md](./r04-rp2350-toolchain-004.md) | 工具链命令 | rp2350 | PWM/定时输出：PWM 互补输出与死区（命令与验证） | RP2350 工具链命令速查表：PWM 互补输出与死区（命令与验证）（Adafruit Feather RP2350 · R04-004） |
| [r04-rp2350-toolchain-005.md](./r04-rp2350-toolchain-005.md) | 工具链命令 | rp2350 | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | RP2350 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Pimoroni Pico Plus 2 · R04-005） |
| [r04-rp2350-toolchain-006.md](./r04-rp2350-toolchain-006.md) | 工具链命令 | rp2350 | PWM/定时输出：PWM 调光与限流（命令与验证） | RP2350 工具链命令速查表：PWM 调光与限流（命令与验证）（Raspberry Pi Pico 2 · R04-006） |
| [r04-rp2350-toolchain-007.md](./r04-rp2350-toolchain-007.md) | 工具链命令 | rp2350 | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | RP2350 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（Raspberry Pi Pico 2 W · R04-007） |
| [r04-rp2350-toolchain-008.md](./r04-rp2350-toolchain-008.md) | 工具链命令 | rp2350 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | RP2350 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（RP2350-Zero · R04-008） |
| [r04-rp2350-toolchain-009.md](./r04-rp2350-toolchain-009.md) | 工具链命令 | rp2350 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | RP2350 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（Adafruit Feather RP2350 · R04-009） |
| [r04-rp2350-toolchain-010.md](./r04-rp2350-toolchain-010.md) | 工具链命令 | rp2350 | 电源/低功耗：主电源输入与稳压（命令与验证） | RP2350 工具链命令速查表：主电源输入与稳压（命令与验证）（Pimoroni Pico Plus 2 · R04-010） |
| [r04-rp2350-error-001.md](./r04-rp2350-error-001.md) | 错误码 | rp2350 | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | RP2350 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（Raspberry Pi Pico 2 · R04-001） |
| [r04-rp2350-error-002.md](./r04-rp2350-error-002.md) | 错误码 | rp2350 | PWM/定时输出：PWM 刹车与急停保护（定位与恢复） | RP2350 错误码速查表：PWM 刹车与急停保护（定位与恢复）（Raspberry Pi Pico 2 W · R04-002） |
| [r04-rp2350-error-003.md](./r04-rp2350-error-003.md) | 错误码 | rp2350 | PWM/定时输出：PWM 高频驱动与走线（定位与恢复） | RP2350 错误码速查表：PWM 高频驱动与走线（定位与恢复）（RP2350-Zero · R04-003） |
| [r04-rp2350-error-004.md](./r04-rp2350-error-004.md) | 错误码 | rp2350 | 电源/低功耗：主电源输入与稳压（定位与恢复） | RP2350 错误码速查表：主电源输入与稳压（定位与恢复）（Adafruit Feather RP2350 · R04-004） |
| [r04-rp2350-error-005.md](./r04-rp2350-error-005.md) | 错误码 | rp2350 | 电源/低功耗：电源去耦与地回流（定位与恢复） | RP2350 错误码速查表：电源去耦与地回流（定位与恢复）（Pimoroni Pico Plus 2 · R04-005） |
| [r04-rp2350-error-006.md](./r04-rp2350-error-006.md) | 错误码 | rp2350 | 电源/低功耗：复位与上电时序（定位与恢复） | RP2350 错误码速查表：复位与上电时序（定位与恢复）（Raspberry Pi Pico 2 · R04-006） |
| [r04-rp2350-error-007.md](./r04-rp2350-error-007.md) | 错误码 | rp2350 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | RP2350 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（Raspberry Pi Pico 2 W · R04-007） |
| [r04-rp2350-api-001.md](./r04-rp2350-api-001.md) | API 对照 | rp2350 | ADC/模拟采样：ADC 通道分配与输入引脚（API 与寄存器） | RP2350 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（Raspberry Pi Pico 2 · R04-001） |
| [r04-rp2350-api-002.md](./r04-rp2350-api-002.md) | API 对照 | rp2350 | ADC/模拟采样：ADC 参考电压与去耦（API 与寄存器） | RP2350 API 对照速查表：ADC 参考电压与去耦（API 与寄存器）（Raspberry Pi Pico 2 W · R04-002） |
| [r04-rp2350-api-003.md](./r04-rp2350-api-003.md) | API 对照 | rp2350 | ADC/模拟采样：ADC 采样时间与输入阻抗（API 与寄存器） | RP2350 API 对照速查表：ADC 采样时间与输入阻抗（API 与寄存器）（RP2350-Zero · R04-003） |
| [r04-rp2350-api-004.md](./r04-rp2350-api-004.md) | API 对照 | rp2350 | ADC/模拟采样：ADC 分压采样与量程换算（API 与寄存器） | RP2350 API 对照速查表：ADC 分压采样与量程换算（API 与寄存器）（Adafruit Feather RP2350 · R04-004） |
| [r04-rp2350-api-005.md](./r04-rp2350-api-005.md) | API 对照 | rp2350 | ADC/模拟采样：ADC 多通道扫描与 DMA（API 与寄存器） | RP2350 API 对照速查表：ADC 多通道扫描与 DMA（API 与寄存器）（Pimoroni Pico Plus 2 · R04-005） |
| [r04-rp2350-api-006.md](./r04-rp2350-api-006.md) | API 对照 | rp2350 | ADC/模拟采样：ADC 校准与线性化（API 与寄存器） | RP2350 API 对照速查表：ADC 校准与线性化（API 与寄存器）（Raspberry Pi Pico 2 · R04-006） |
| [r04-rp2350-api-007.md](./r04-rp2350-api-007.md) | API 对照 | rp2350 | ADC/模拟采样：ADC 噪声滤波与平均值（API 与寄存器） | RP2350 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）（Raspberry Pi Pico 2 W · R04-007） |
| [r04-rp2350-porting-001.md](./r04-rp2350-porting-001.md) | 移植/验证 | rp2350 | ADC/模拟采样：ADC 过压保护与误差预算（迁移与回归） | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——ADC 过压保护与误差预算（迁移与回归）（nRF52 → RP2350 · R04-001） |
| [r04-rp2350-porting-002.md](./r04-rp2350-porting-002.md) | 移植/验证 | rp2350 | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——PWM 定时器与输出通道（迁移与回归）（nRF52 → RP2350 · R04-002） |
| [r04-rp2350-porting-003.md](./r04-rp2350-porting-003.md) | 移植/验证 | rp2350 | PWM/定时输出：PWM 频率与占空比计算（迁移与回归） | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——PWM 频率与占空比计算（迁移与回归）（STM32F4 → RP2350 · R04-003） |
| [r04-rp2350-porting-004.md](./r04-rp2350-porting-004.md) | 移植/验证 | rp2350 | PWM/定时输出：PWM 互补输出与死区（迁移与回归） | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——PWM 互补输出与死区（迁移与回归）（nRF52 → RP2350 · R04-004） |
| [r04-rp2350-porting-005.md](./r04-rp2350-porting-005.md) | 移植/验证 | rp2350 | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——PWM 舵机 50Hz 控制（迁移与回归）（nRF52 → RP2350 · R04-005） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 250 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 3 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 33 |
| BLE/蓝牙低功耗（`ble`） | 31 |
| 以太网/LwIP（`ethernet`） | 30 |
| Thread/Zigbee/802.15.4（`thread`） | 31 |
| LoRaWAN/Sub-GHz（`lorawan`） | 31 |
| MQTT/HTTP/应用协议（`mqtt`） | 31 |
| TLS/DTLS/安全连接（`tls`） | 31 |
| TCP/UDP/IP/网络调试（`network`） | 32 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rp2040 | 150 | 引脚映射 33、外设/寄存器 27、模块接线 18、工具链命令 24、错误码 18、API 对照 18、移植/验证 12 |
| rp2350 | 60 | 引脚映射 13、外设/寄存器 11、模块接线 7、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| rp2040-rp2350-cross | 40 | 引脚映射 9、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-rp2040-pinout-001.md](./r05-rp2040-pinout-001.md) | 引脚映射 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | RP2040 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（Raspberry Pi Pico · R05-001） |
| [r05-rp2040-pinout-002.md](./r05-rp2040-pinout-002.md) | 引脚映射 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | RP2040 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Raspberry Pi Pico W · R05-002） |
| [r05-rp2040-pinout-003.md](./r05-rp2040-pinout-003.md) | 引脚映射 | rp2040 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | RP2040 引脚映射速查表：CoAP 请求/响应与 Observe（Pico WH · R05-003） |
| [r05-rp2040-pinout-004.md](./r05-rp2040-pinout-004.md) | 引脚映射 | rp2040 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | RP2040 引脚映射速查表：外接 AT 网关：MQTT over TLS 端口 8883（RP2040-Zero · R05-004） |
| [r05-rp2040-pinout-005.md](./r05-rp2040-pinout-005.md) | 引脚映射 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | RP2040 引脚映射速查表：外接 AT 网关：防火墙 nftables/iptables（XIAO RP2040 · R05-005） |
| [r05-rp2040-pinout-006.md](./r05-rp2040-pinout-006.md) | 引脚映射 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | RP2040 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（Adafruit Feather RP2040 · R05-006） |
| [r05-rp2040-pinout-007.md](./r05-rp2040-pinout-007.md) | 引脚映射 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | RP2040 引脚映射速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（Raspberry Pi Pico · R05-007） |
| [r05-rp2040-pinout-008.md](./r05-rp2040-pinout-008.md) | 引脚映射 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | RP2040 引脚映射速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（Raspberry Pi Pico W · R05-008） |
| [r05-rp2040-pinout-009.md](./r05-rp2040-pinout-009.md) | 引脚映射 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | RP2040 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（Pico WH · R05-009） |
| [r05-rp2040-pinout-010.md](./r05-rp2040-pinout-010.md) | 引脚映射 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | RP2040 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（RP2040-Zero · R05-010） |
| [r05-rp2040-pinout-011.md](./r05-rp2040-pinout-011.md) | 引脚映射 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | RP2040 引脚映射速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（XIAO RP2040 · R05-011） |
| [r05-rp2040-pinout-012.md](./r05-rp2040-pinout-012.md) | 引脚映射 | rp2040 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | RP2040 引脚映射速查表：外接模组 CA 证书与时间校验（Adafruit Feather RP2040 · R05-012） |
| [r05-rp2040-pinout-013.md](./r05-rp2040-pinout-013.md) | 引脚映射 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | RP2040 引脚映射速查表：外接 AT 网关：DNS 解析与缓存（Raspberry Pi Pico · R05-013） |
| [r05-rp2040-pinout-014.md](./r05-rp2040-pinout-014.md) | 引脚映射 | rp2040 | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | RP2040 引脚映射速查表：Wi-Fi 配网（SoftAP/BLE/按键）（Raspberry Pi Pico W · R05-014） |
| [r05-rp2040-pinout-015.md](./r05-rp2040-pinout-015.md) | 引脚映射 | rp2040 | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | RP2040 引脚映射速查表：BLE 安全连接 LE Secure Connections（Pico WH · R05-015） |
| [r05-rp2040-pinout-016.md](./r05-rp2040-pinout-016.md) | 引脚映射 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | RP2040 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（RP2040-Zero · R05-016） |
| [r05-rp2040-pinout-017.md](./r05-rp2040-pinout-017.md) | 引脚映射 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | RP2040 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（XIAO RP2040 · R05-017） |
| [r05-rp2040-pinout-018.md](./r05-rp2040-pinout-018.md) | 引脚映射 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | RP2040 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Adafruit Feather RP2040 · R05-018） |
| [r05-rp2040-pinout-019.md](./r05-rp2040-pinout-019.md) | 引脚映射 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | RP2040 引脚映射速查表：外接 AT 网关：CoAP 请求/响应与 Observe（Raspberry Pi Pico · R05-019） |
| [r05-rp2040-pinout-020.md](./r05-rp2040-pinout-020.md) | 引脚映射 | rp2040 | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | RP2040 引脚映射速查表：MQTT over TLS 端口 8883（Raspberry Pi Pico W · R05-020） |
| [r05-rp2040-pinout-021.md](./r05-rp2040-pinout-021.md) | 引脚映射 | rp2040 | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | RP2040 引脚映射速查表：防火墙 nftables/iptables（Pico WH · R05-021） |
| [r05-rp2040-pinout-022.md](./r05-rp2040-pinout-022.md) | 引脚映射 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | RP2040 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（RP2040-Zero · R05-022） |
| [r05-rp2040-pinout-023.md](./r05-rp2040-pinout-023.md) | 引脚映射 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | RP2040 引脚映射速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（XIAO RP2040 · R05-023） |
| [r05-rp2040-pinout-024.md](./r05-rp2040-pinout-024.md) | 引脚映射 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | RP2040 引脚映射速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（Adafruit Feather RP2040 · R05-024） |
| [r05-rp2040-pinout-025.md](./r05-rp2040-pinout-025.md) | 引脚映射 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | RP2040 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（Raspberry Pi Pico · R05-025） |
| [r05-rp2040-pinout-026.md](./r05-rp2040-pinout-026.md) | 引脚映射 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | RP2040 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（Raspberry Pi Pico W · R05-026） |
| [r05-rp2040-pinout-027.md](./r05-rp2040-pinout-027.md) | 引脚映射 | rp2040 | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | RP2040 引脚映射速查表：MQTT PUBLISH QoS0/1/2（Pico WH · R05-027） |
| [r05-rp2040-pinout-028.md](./r05-rp2040-pinout-028.md) | 引脚映射 | rp2040 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | RP2040 引脚映射速查表：外接模组 CA 证书与时间校验（RP2040-Zero · R05-028） |
| [r05-rp2040-pinout-029.md](./r05-rp2040-pinout-029.md) | 引脚映射 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | RP2040 引脚映射速查表：外接 AT 网关：DNS 解析与缓存（XIAO RP2040 · R05-029） |
| [r05-rp2040-pinout-030.md](./r05-rp2040-pinout-030.md) | 引脚映射 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | RP2040 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（Adafruit Feather RP2040 · R05-030） |
| [r05-rp2040-pinout-031.md](./r05-rp2040-pinout-031.md) | 引脚映射 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | RP2040 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（Raspberry Pi Pico · R05-031） |
| [r05-rp2040-pinout-032.md](./r05-rp2040-pinout-032.md) | 引脚映射 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | RP2040 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Raspberry Pi Pico W · R05-032） |
| [r05-rp2040-pinout-033.md](./r05-rp2040-pinout-033.md) | 引脚映射 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | RP2040 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（Pico WH · R05-033） |
| [r05-rp2040-periph-001.md](./r05-rp2040-periph-001.md) | 外设/寄存器 | rp2040 | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | RP2040 外设/寄存器速查表：Wi-Fi 发射功率与射频校准（Raspberry Pi Pico W · R05-001） |
| [r05-rp2040-periph-002.md](./r05-rp2040-periph-002.md) | 外设/寄存器 | rp2040 | BLE/蓝牙低功耗：BLE 配对与绑定 | RP2040 外设/寄存器速查表：BLE 配对与绑定（Pico WH · R05-002） |
| [r05-rp2040-periph-003.md](./r05-rp2040-periph-003.md) | 外设/寄存器 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | RP2040 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（RP2040-Zero · R05-003） |
| [r05-rp2040-periph-004.md](./r05-rp2040-periph-004.md) | 外设/寄存器 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | RP2040 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（XIAO RP2040 · R05-004） |
| [r05-rp2040-periph-005.md](./r05-rp2040-periph-005.md) | 外设/寄存器 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | RP2040 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（Adafruit Feather RP2040 · R05-005） |
| [r05-rp2040-periph-006.md](./r05-rp2040-periph-006.md) | 外设/寄存器 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | RP2040 外设/寄存器速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（Raspberry Pi Pico · R05-006） |
| [r05-rp2040-periph-007.md](./r05-rp2040-periph-007.md) | 外设/寄存器 | rp2040 | TLS/DTLS/安全连接：X.509 证书解析与过期 | RP2040 外设/寄存器速查表：X.509 证书解析与过期（Raspberry Pi Pico W · R05-007） |
| [r05-rp2040-periph-008.md](./r05-rp2040-periph-008.md) | 外设/寄存器 | rp2040 | TCP/UDP/IP/网络调试：NAT 与端口转发 | RP2040 外设/寄存器速查表：NAT 与端口转发（Pico WH · R05-008） |
| [r05-rp2040-periph-009.md](./r05-rp2040-periph-009.md) | 外设/寄存器 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | RP2040 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（RP2040-Zero · R05-009） |
| [r05-rp2040-periph-010.md](./r05-rp2040-periph-010.md) | 外设/寄存器 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | RP2040 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（XIAO RP2040 · R05-010） |
| [r05-rp2040-periph-011.md](./r05-rp2040-periph-011.md) | 外设/寄存器 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | RP2040 外设/寄存器速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（Adafruit Feather RP2040 · R05-011） |
| [r05-rp2040-periph-012.md](./r05-rp2040-periph-012.md) | 外设/寄存器 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | RP2040 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（Raspberry Pi Pico · R05-012） |
| [r05-rp2040-periph-013.md](./r05-rp2040-periph-013.md) | 外设/寄存器 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | RP2040 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（Raspberry Pi Pico W · R05-013） |
| [r05-rp2040-periph-014.md](./r05-rp2040-periph-014.md) | 外设/寄存器 | rp2040 | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | RP2040 外设/寄存器速查表：MQTT CONNECT 与 Clean Session（Pico WH · R05-014） |
| [r05-rp2040-periph-015.md](./r05-rp2040-periph-015.md) | 外设/寄存器 | rp2040 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | RP2040 外设/寄存器速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（RP2040-Zero · R05-015） |
| [r05-rp2040-periph-016.md](./r05-rp2040-periph-016.md) | 外设/寄存器 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | RP2040 外设/寄存器速查表：外接 AT 网关：DHCP 客户端与租约（XIAO RP2040 · R05-016） |
| [r05-rp2040-periph-017.md](./r05-rp2040-periph-017.md) | 外设/寄存器 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | RP2040 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（Adafruit Feather RP2040 · R05-017） |
| [r05-rp2040-periph-018.md](./r05-rp2040-periph-018.md) | 外设/寄存器 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | RP2040 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（Raspberry Pi Pico · R05-018） |
| [r05-rp2040-periph-019.md](./r05-rp2040-periph-019.md) | 外设/寄存器 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | RP2040 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（Raspberry Pi Pico W · R05-019） |
| [r05-rp2040-periph-020.md](./r05-rp2040-periph-020.md) | 外设/寄存器 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | RP2040 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（Pico WH · R05-020） |
| [r05-rp2040-periph-021.md](./r05-rp2040-periph-021.md) | 外设/寄存器 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | RP2040 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（RP2040-Zero · R05-021） |
| [r05-rp2040-periph-022.md](./r05-rp2040-periph-022.md) | 外设/寄存器 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | RP2040 外设/寄存器速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（XIAO RP2040 · R05-022） |
| [r05-rp2040-periph-023.md](./r05-rp2040-periph-023.md) | 外设/寄存器 | rp2040 | TLS/DTLS/安全连接：外接 AT 网关：X.509 证书解析与过期 | RP2040 外设/寄存器速查表：外接 AT 网关：X.509 证书解析与过期（Adafruit Feather RP2040 · R05-023） |
| [r05-rp2040-periph-024.md](./r05-rp2040-periph-024.md) | 外设/寄存器 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | RP2040 外设/寄存器速查表：外接 AT 网关：NAT 与端口转发（Raspberry Pi Pico · R05-024） |
| [r05-rp2040-periph-025.md](./r05-rp2040-periph-025.md) | 外设/寄存器 | rp2040 | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | RP2040 外设/寄存器速查表：Wi-Fi 吞吐测试与 iperf（Raspberry Pi Pico W · R05-025） |
| [r05-rp2040-periph-026.md](./r05-rp2040-periph-026.md) | 外设/寄存器 | rp2040 | BLE/蓝牙低功耗：BLE 天线匹配与净空 | RP2040 外设/寄存器速查表：BLE 天线匹配与净空（Pico WH · R05-026） |
| [r05-rp2040-periph-027.md](./r05-rp2040-periph-027.md) | 外设/寄存器 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | RP2040 外设/寄存器速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（RP2040-Zero · R05-027） |
| [r05-rp2040-wiring-001.md](./r05-rp2040-wiring-001.md) | 模块接线 | rp2040 | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | RP2040 模块接线速查表：TCP Keepalive 与重连（Pico WH · R05-001） |
| [r05-rp2040-wiring-002.md](./r05-rp2040-wiring-002.md) | 模块接线 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | RP2040 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（RP2040-Zero · R05-002） |
| [r05-rp2040-wiring-003.md](./r05-rp2040-wiring-003.md) | 模块接线 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | RP2040 模块接线速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（XIAO RP2040 · R05-003） |
| [r05-rp2040-wiring-004.md](./r05-rp2040-wiring-004.md) | 模块接线 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | RP2040 模块接线速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（Adafruit Feather RP2040 · R05-004） |
| [r05-rp2040-wiring-005.md](./r05-rp2040-wiring-005.md) | 模块接线 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | RP2040 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（Raspberry Pi Pico · R05-005） |
| [r05-rp2040-wiring-006.md](./r05-rp2040-wiring-006.md) | 模块接线 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | RP2040 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（Raspberry Pi Pico W · R05-006） |
| [r05-rp2040-wiring-007.md](./r05-rp2040-wiring-007.md) | 模块接线 | rp2040 | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | RP2040 模块接线速查表：MQTT 网关桥接 BLE/Modbus（Pico WH · R05-007） |
| [r05-rp2040-wiring-008.md](./r05-rp2040-wiring-008.md) | 模块接线 | rp2040 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | RP2040 模块接线速查表：外接模组 TLS 内存与证书槽位优化（RP2040-Zero · R05-008） |
| [r05-rp2040-wiring-009.md](./r05-rp2040-wiring-009.md) | 模块接线 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | RP2040 模块接线速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（XIAO RP2040 · R05-009） |
| [r05-rp2040-wiring-010.md](./r05-rp2040-wiring-010.md) | 模块接线 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | RP2040 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（Adafruit Feather RP2040 · R05-010） |
| [r05-rp2040-wiring-011.md](./r05-rp2040-wiring-011.md) | 模块接线 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | RP2040 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（Raspberry Pi Pico · R05-011） |
| [r05-rp2040-wiring-012.md](./r05-rp2040-wiring-012.md) | 模块接线 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | RP2040 模块接线速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（Raspberry Pi Pico W · R05-012） |
| [r05-rp2040-wiring-013.md](./r05-rp2040-wiring-013.md) | 模块接线 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | RP2040 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（Pico WH · R05-013） |
| [r05-rp2040-wiring-014.md](./r05-rp2040-wiring-014.md) | 模块接线 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | RP2040 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（RP2040-Zero · R05-014） |
| [r05-rp2040-wiring-015.md](./r05-rp2040-wiring-015.md) | 模块接线 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | RP2040 模块接线速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（XIAO RP2040 · R05-015） |
| [r05-rp2040-wiring-016.md](./r05-rp2040-wiring-016.md) | 模块接线 | rp2040 | TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存 | RP2040 模块接线速查表：外接模组 TLS 会话槽位与内存（Adafruit Feather RP2040 · R05-016） |
| [r05-rp2040-wiring-017.md](./r05-rp2040-wiring-017.md) | 模块接线 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | RP2040 模块接线速查表：外接 AT 网关：TCP Keepalive 与重连（Raspberry Pi Pico · R05-017） |
| [r05-rp2040-wiring-018.md](./r05-rp2040-wiring-018.md) | 模块接线 | rp2040 | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | RP2040 模块接线速查表：Wi-Fi 低功耗 Modem-sleep/TWT（Raspberry Pi Pico W · R05-018） |
| [r05-rp2040-toolchain-001.md](./r05-rp2040-toolchain-001.md) | 工具链命令 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | RP2040 工具链命令速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（RP2040-Zero · R05-001） |
| [r05-rp2040-toolchain-002.md](./r05-rp2040-toolchain-002.md) | 工具链命令 | rp2040 | TLS/DTLS/安全连接：外接 AT 网关：X.509 证书解析与过期 | RP2040 工具链命令速查表：外接 AT 网关：X.509 证书解析与过期（XIAO RP2040 · R05-002） |
| [r05-rp2040-toolchain-003.md](./r05-rp2040-toolchain-003.md) | 工具链命令 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | RP2040 工具链命令速查表：外接 AT 网关：NAT 与端口转发（Adafruit Feather RP2040 · R05-003） |
| [r05-rp2040-toolchain-004.md](./r05-rp2040-toolchain-004.md) | 工具链命令 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | RP2040 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（Raspberry Pi Pico · R05-004） |
| [r05-rp2040-toolchain-005.md](./r05-rp2040-toolchain-005.md) | 工具链命令 | rp2040 | BLE/蓝牙低功耗：BLE 天线匹配与净空 | RP2040 工具链命令速查表：BLE 天线匹配与净空（Raspberry Pi Pico W · R05-005） |
| [r05-rp2040-toolchain-006.md](./r05-rp2040-toolchain-006.md) | 工具链命令 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | RP2040 工具链命令速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（Pico WH · R05-006） |
| [r05-rp2040-toolchain-007.md](./r05-rp2040-toolchain-007.md) | 工具链命令 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | RP2040 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（RP2040-Zero · R05-007） |
| [r05-rp2040-toolchain-008.md](./r05-rp2040-toolchain-008.md) | 工具链命令 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | RP2040 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（XIAO RP2040 · R05-008） |
| [r05-rp2040-toolchain-009.md](./r05-rp2040-toolchain-009.md) | 工具链命令 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | RP2040 工具链命令速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（Adafruit Feather RP2040 · R05-009） |
| [r05-rp2040-toolchain-010.md](./r05-rp2040-toolchain-010.md) | 工具链命令 | rp2040 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | RP2040 工具链命令速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（Raspberry Pi Pico · R05-010） |
| [r05-rp2040-toolchain-011.md](./r05-rp2040-toolchain-011.md) | 工具链命令 | rp2040 | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | RP2040 工具链命令速查表：DHCP 客户端与租约（Raspberry Pi Pico W · R05-011） |
| [r05-rp2040-toolchain-012.md](./r05-rp2040-toolchain-012.md) | 工具链命令 | rp2040 | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | RP2040 工具链命令速查表：Wi-Fi 发射功率与射频校准（Pico WH · R05-012） |
| [r05-rp2040-toolchain-013.md](./r05-rp2040-toolchain-013.md) | 工具链命令 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | RP2040 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（RP2040-Zero · R05-013） |
| [r05-rp2040-toolchain-014.md](./r05-rp2040-toolchain-014.md) | 工具链命令 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | RP2040 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（XIAO RP2040 · R05-014） |
| [r05-rp2040-toolchain-015.md](./r05-rp2040-toolchain-015.md) | 工具链命令 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | RP2040 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（Adafruit Feather RP2040 · R05-015） |
| [r05-rp2040-toolchain-016.md](./r05-rp2040-toolchain-016.md) | 工具链命令 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | RP2040 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（Raspberry Pi Pico · R05-016） |
| [r05-rp2040-toolchain-017.md](./r05-rp2040-toolchain-017.md) | 工具链命令 | rp2040 | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | RP2040 工具链命令速查表：HTTP/HTTPS 请求与 JSON（Raspberry Pi Pico W · R05-017） |
| [r05-rp2040-toolchain-018.md](./r05-rp2040-toolchain-018.md) | 工具链命令 | rp2040 | TLS/DTLS/安全连接：X.509 证书解析与过期 | RP2040 工具链命令速查表：X.509 证书解析与过期（Pico WH · R05-018） |
| [r05-rp2040-toolchain-019.md](./r05-rp2040-toolchain-019.md) | 工具链命令 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | RP2040 工具链命令速查表：外接 AT 网关：NAT 与端口转发（RP2040-Zero · R05-019） |
| [r05-rp2040-toolchain-020.md](./r05-rp2040-toolchain-020.md) | 工具链命令 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | RP2040 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（XIAO RP2040 · R05-020） |
| [r05-rp2040-toolchain-021.md](./r05-rp2040-toolchain-021.md) | 工具链命令 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | RP2040 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（Adafruit Feather RP2040 · R05-021） |
| [r05-rp2040-toolchain-022.md](./r05-rp2040-toolchain-022.md) | 工具链命令 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | RP2040 工具链命令速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（Raspberry Pi Pico · R05-022） |
| [r05-rp2040-toolchain-023.md](./r05-rp2040-toolchain-023.md) | 工具链命令 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | RP2040 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（Raspberry Pi Pico W · R05-023） |
| [r05-rp2040-toolchain-024.md](./r05-rp2040-toolchain-024.md) | 工具链命令 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | RP2040 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（Pico WH · R05-024） |
| [r05-rp2040-error-001.md](./r05-rp2040-error-001.md) | 错误码 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | RP2040 错误码速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（XIAO RP2040 · R05-001） |
| [r05-rp2040-error-002.md](./r05-rp2040-error-002.md) | 错误码 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | RP2040 错误码速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Adafruit Feather RP2040 · R05-002） |
| [r05-rp2040-error-003.md](./r05-rp2040-error-003.md) | 错误码 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | RP2040 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（Raspberry Pi Pico · R05-003） |
| [r05-rp2040-error-004.md](./r05-rp2040-error-004.md) | 错误码 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | RP2040 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Raspberry Pi Pico W · R05-004） |
| [r05-rp2040-error-005.md](./r05-rp2040-error-005.md) | 错误码 | rp2040 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | RP2040 错误码速查表：CoAP 请求/响应与 Observe（Pico WH · R05-005） |
| [r05-rp2040-error-006.md](./r05-rp2040-error-006.md) | 错误码 | rp2040 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | RP2040 错误码速查表：外接 AT 网关：MQTT over TLS 端口 8883（RP2040-Zero · R05-006） |
| [r05-rp2040-error-007.md](./r05-rp2040-error-007.md) | 错误码 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | RP2040 错误码速查表：外接 AT 网关：防火墙 nftables/iptables（XIAO RP2040 · R05-007） |
| [r05-rp2040-error-008.md](./r05-rp2040-error-008.md) | 错误码 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | RP2040 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（Adafruit Feather RP2040 · R05-008） |
| [r05-rp2040-error-009.md](./r05-rp2040-error-009.md) | 错误码 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | RP2040 错误码速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（Raspberry Pi Pico · R05-009） |
| [r05-rp2040-error-010.md](./r05-rp2040-error-010.md) | 错误码 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | RP2040 错误码速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（Raspberry Pi Pico W · R05-010） |
| [r05-rp2040-error-011.md](./r05-rp2040-error-011.md) | 错误码 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | RP2040 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（Pico WH · R05-011） |
| [r05-rp2040-error-012.md](./r05-rp2040-error-012.md) | 错误码 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | RP2040 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（RP2040-Zero · R05-012） |
| [r05-rp2040-error-013.md](./r05-rp2040-error-013.md) | 错误码 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | RP2040 错误码速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（XIAO RP2040 · R05-013） |
| [r05-rp2040-error-014.md](./r05-rp2040-error-014.md) | 错误码 | rp2040 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | RP2040 错误码速查表：外接模组 CA 证书与时间校验（Adafruit Feather RP2040 · R05-014） |
| [r05-rp2040-error-015.md](./r05-rp2040-error-015.md) | 错误码 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | RP2040 错误码速查表：外接 AT 网关：DNS 解析与缓存（Raspberry Pi Pico · R05-015） |
| [r05-rp2040-error-016.md](./r05-rp2040-error-016.md) | 错误码 | rp2040 | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | RP2040 错误码速查表：Wi-Fi 配网（SoftAP/BLE/按键）（Raspberry Pi Pico W · R05-016） |
| [r05-rp2040-error-017.md](./r05-rp2040-error-017.md) | 错误码 | rp2040 | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | RP2040 错误码速查表：BLE 安全连接 LE Secure Connections（Pico WH · R05-017） |
| [r05-rp2040-error-018.md](./r05-rp2040-error-018.md) | 错误码 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | RP2040 错误码速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（RP2040-Zero · R05-018） |
| [r05-rp2040-api-001.md](./r05-rp2040-api-001.md) | API 对照 | rp2040 | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | RP2040 API 对照速查表：外接模组 SNI 与主机名校验（Adafruit Feather RP2040 · R05-001） |
| [r05-rp2040-api-002.md](./r05-rp2040-api-002.md) | API 对照 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | RP2040 API 对照速查表：外接 AT 网关：ICMP ping 与连通性（Raspberry Pi Pico · R05-002） |
| [r05-rp2040-api-003.md](./r05-rp2040-api-003.md) | API 对照 | rp2040 | Wi-Fi/802.11：ESP-NOW 点对点 | RP2040 API 对照速查表：ESP-NOW 点对点（Raspberry Pi Pico W · R05-003） |
| [r05-rp2040-api-004.md](./r05-rp2040-api-004.md) | API 对照 | rp2040 | BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY | RP2040 API 对照速查表：BLE 2M PHY 与 Coded PHY（Pico WH · R05-004） |
| [r05-rp2040-api-005.md](./r05-rp2040-api-005.md) | API 对照 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | RP2040 API 对照速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（RP2040-Zero · R05-005） |
| [r05-rp2040-api-006.md](./r05-rp2040-api-006.md) | API 对照 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | RP2040 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（XIAO RP2040 · R05-006） |
| [r05-rp2040-api-007.md](./r05-rp2040-api-007.md) | API 对照 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | RP2040 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（Adafruit Feather RP2040 · R05-007） |
| [r05-rp2040-api-008.md](./r05-rp2040-api-008.md) | API 对照 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：WebSocket 与即时消息 | RP2040 API 对照速查表：外接 AT 网关：WebSocket 与即时消息（Raspberry Pi Pico · R05-008） |
| [r05-rp2040-api-009.md](./r05-rp2040-api-009.md) | API 对照 | rp2040 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | RP2040 API 对照速查表：HTTPS OTA 签名与防回滚（Raspberry Pi Pico W · R05-009） |
| [r05-rp2040-api-010.md](./r05-rp2040-api-010.md) | API 对照 | rp2040 | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | RP2040 API 对照速查表：iperf3 吞吐与丢包（Pico WH · R05-010） |
| [r05-rp2040-api-011.md](./r05-rp2040-api-011.md) | API 对照 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | RP2040 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（RP2040-Zero · R05-011） |
| [r05-rp2040-api-012.md](./r05-rp2040-api-012.md) | API 对照 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | RP2040 API 对照速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（XIAO RP2040 · R05-012） |
| [r05-rp2040-api-013.md](./r05-rp2040-api-013.md) | API 对照 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | RP2040 API 对照速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（Adafruit Feather RP2040 · R05-013） |
| [r05-rp2040-api-014.md](./r05-rp2040-api-014.md) | API 对照 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | RP2040 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（Raspberry Pi Pico · R05-014） |
| [r05-rp2040-api-015.md](./r05-rp2040-api-015.md) | API 对照 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | RP2040 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（Raspberry Pi Pico W · R05-015） |
| [r05-rp2040-api-016.md](./r05-rp2040-api-016.md) | API 对照 | rp2040 | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | RP2040 API 对照速查表：MQTT SUBSCRIBE 与主题通配符（Pico WH · R05-016） |
| [r05-rp2040-api-017.md](./r05-rp2040-api-017.md) | API 对照 | rp2040 | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | RP2040 API 对照速查表：外接模组 SNI 与主机名校验（RP2040-Zero · R05-017） |
| [r05-rp2040-api-018.md](./r05-rp2040-api-018.md) | API 对照 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | RP2040 API 对照速查表：外接 AT 网关：ICMP ping 与连通性（XIAO RP2040 · R05-018） |
| [r05-rp2040-porting-001.md](./r05-rp2040-porting-001.md) | 移植/验证 | rp2040 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外接 AT 网关：MQTT 网关桥接 BLE/Modbus（nRF52 → RP2040 · R05-001） |
| [r05-rp2040-porting-002.md](./r05-rp2040-porting-002.md) | 移植/验证 | rp2040 | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——TLS 内存/栈占用优化（nRF52 → RP2040 · R05-002） |
| [r05-rp2040-porting-003.md](./r05-rp2040-porting-003.md) | 移植/验证 | rp2040 | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——代理 HTTP_PROXY 与 TLS（ESP32-S3 → RP2040 · R05-003） |
| [r05-rp2040-porting-004.md](./r05-rp2040-porting-004.md) | 移植/验证 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（ESP32-S3 → RP2040 · R05-004） |
| [r05-rp2040-porting-005.md](./r05-rp2040-porting-005.md) | 移植/验证 | rp2040 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32F4 → RP2040 · R05-005） |
| [r05-rp2040-porting-006.md](./r05-rp2040-porting-006.md) | 移植/验证 | rp2040 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（nRF52 → RP2040 · R05-006） |
| [r05-rp2040-porting-007.md](./r05-rp2040-porting-007.md) | 移植/验证 | rp2040 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（RP2350 → RP2040 · R05-007） |
| [r05-rp2040-porting-008.md](./r05-rp2040-porting-008.md) | 移植/验证 | rp2040 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（ESP32-S3 → RP2040 · R05-008） |
| [r05-rp2040-porting-009.md](./r05-rp2040-porting-009.md) | 移植/验证 | rp2040 | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——MQTT Keep Alive 与 PINGREQ（RP2350 → RP2040 · R05-009） |
| [r05-rp2040-porting-010.md](./r05-rp2040-porting-010.md) | 移植/验证 | rp2040 | TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——外接模组 TLS 会话槽位与内存（STM32F4 → RP2040 · R05-010） |
| [r05-rp2040-porting-011.md](./r05-rp2040-porting-011.md) | 移植/验证 | rp2040 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外接 AT 网关：TCP Keepalive 与重连（nRF52 → RP2040 · R05-011） |
| [r05-rp2040-porting-012.md](./r05-rp2040-porting-012.md) | 移植/验证 | rp2040 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（ESP32-S3 → RP2040 · R05-012） |
| [r05-rp2040-rp2350-cross-pinout-001.md](./r05-rp2040-rp2350-cross-pinout-001.md) | 引脚映射 | rp2040-rp2350-cross | LoRaWAN/Sub-GHz：LoRa 天线匹配与净空 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：LoRa 天线匹配与净空（RP2040 ↔ RP2350 · R05-001） |
| [r05-rp2040-rp2350-cross-pinout-002.md](./r05-rp2040-rp2350-cross-pinout-002.md) | 引脚映射 | rp2040-rp2350-cross | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：HTTP/HTTPS 请求与 JSON（RP2040 ↔ RP2350 · R05-002） |
| [r05-rp2040-rp2350-cross-pinout-003.md](./r05-rp2040-rp2350-cross-pinout-003.md) | 引脚映射 | rp2040-rp2350-cross | TLS/DTLS/安全连接：X.509 证书解析与过期 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：X.509 证书解析与过期（RP2040 ↔ RP2350 · R05-003） |
| [r05-rp2040-rp2350-cross-pinout-004.md](./r05-rp2040-rp2350-cross-pinout-004.md) | 引脚映射 | rp2040-rp2350-cross | TCP/UDP/IP/网络调试：NAT 与端口转发 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：NAT 与端口转发（RP2040 ↔ RP2350 · R05-004） |
| [r05-rp2040-rp2350-cross-pinout-005.md](./r05-rp2040-rp2350-cross-pinout-005.md) | 引脚映射 | rp2040-rp2350-cross | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：Wi-Fi 吞吐测试与 iperf（RP2040 ↔ RP2350 · R05-005） |
| [r05-rp2040-rp2350-cross-pinout-006.md](./r05-rp2040-rp2350-cross-pinout-006.md) | 引脚映射 | rp2040-rp2350-cross | BLE/蓝牙低功耗：BLE 天线匹配与净空 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：BLE 天线匹配与净空（RP2040 ↔ RP2350 · R05-006） |
| [r05-rp2040-rp2350-cross-pinout-007.md](./r05-rp2040-rp2350-cross-pinout-007.md) | 引脚映射 | rp2040-rp2350-cross | 以太网/LwIP：以太网低功耗/唤醒（按型号） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：以太网低功耗/唤醒（按型号）（RP2040 ↔ RP2350 · R05-007） |
| [r05-rp2040-rp2350-cross-pinout-008.md](./r05-rp2040-rp2350-cross-pinout-008.md) | 引脚映射 | rp2040-rp2350-cross | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：Thread 安全与密钥轮换（RP2040 ↔ RP2350 · R05-008） |
| [r05-rp2040-rp2350-cross-pinout-009.md](./r05-rp2040-rp2350-cross-pinout-009.md) | 引脚映射 | rp2040-rp2350-cross | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：LoRaWAN 固件 OTA（按支持）（RP2040 ↔ RP2350 · R05-009） |
| [r05-rp2040-rp2350-cross-periph-001.md](./r05-rp2040-rp2350-cross-periph-001.md) | 外设/寄存器 | rp2040-rp2350-cross | TCP/UDP/IP/网络调试：路由与默认网关 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：路由与默认网关（RP2040 ↔ RP2350 · R05-001） |
| [r05-rp2040-rp2350-cross-periph-002.md](./r05-rp2040-rp2350-cross-periph-002.md) | 外设/寄存器 | rp2040-rp2350-cross | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：Wi-Fi WPA2/WPA3 认证（RP2040 ↔ RP2350 · R05-002） |
| [r05-rp2040-rp2350-cross-periph-003.md](./r05-rp2040-rp2350-cross-periph-003.md) | 外设/寄存器 | rp2040-rp2350-cross | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：BLE 低功耗连接间隔（RP2040 ↔ RP2350 · R05-003） |
| [r05-rp2040-rp2350-cross-periph-004.md](./r05-rp2040-rp2350-cross-periph-004.md) | 外设/寄存器 | rp2040-rp2350-cross | 以太网/LwIP：以太网吞吐与丢包测试 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：以太网吞吐与丢包测试（RP2040 ↔ RP2350 · R05-004） |
| [r05-rp2040-rp2350-cross-periph-005.md](./r05-rp2040-rp2350-cross-periph-005.md) | 外设/寄存器 | rp2040-rp2350-cross | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：Thread 抓包（802.15.4 Sniffer）（RP2040 ↔ RP2350 · R05-005） |
| [r05-rp2040-rp2350-cross-periph-006.md](./r05-rp2040-rp2350-cross-periph-006.md) | 外设/寄存器 | rp2040-rp2350-cross | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：LoRa 干扰与信道扫描（RP2040 ↔ RP2350 · R05-006） |
| [r05-rp2040-rp2350-cross-periph-007.md](./r05-rp2040-rp2350-cross-periph-007.md) | 外设/寄存器 | rp2040-rp2350-cross | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：MQTT 吞吐与内存预算（RP2040 ↔ RP2350 · R05-007） |
| [r05-rp2040-rp2350-cross-wiring-001.md](./r05-rp2040-rp2350-cross-wiring-001.md) | 模块接线 | rp2040-rp2350-cross | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：Thread 入网与 Commissioner（RP2040 ↔ RP2350 · R05-001） |
| [r05-rp2040-rp2350-cross-wiring-002.md](./r05-rp2040-rp2350-cross-wiring-002.md) | 模块接线 | rp2040-rp2350-cross | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：LoRaWAN ADR 与链路预算（RP2040 ↔ RP2350 · R05-002） |
| [r05-rp2040-rp2350-cross-wiring-003.md](./r05-rp2040-rp2350-cross-wiring-003.md) | 模块接线 | rp2040-rp2350-cross | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：MQTT 断线重连与退避（RP2040 ↔ RP2350 · R05-003） |
| [r05-rp2040-rp2350-cross-wiring-004.md](./r05-rp2040-rp2350-cross-wiring-004.md) | 模块接线 | rp2040-rp2350-cross | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：DTLS 与 UDP 安全（RP2040 ↔ RP2350 · R05-004） |
| [r05-rp2040-rp2350-cross-wiring-005.md](./r05-rp2040-rp2350-cross-wiring-005.md) | 模块接线 | rp2040-rp2350-cross | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：LwIP 内存与 pbuf 调优（RP2040 ↔ RP2350 · R05-005） |
| [r05-rp2040-rp2350-cross-toolchain-001.md](./r05-rp2040-rp2350-cross-toolchain-001.md) | 工具链命令 | rp2040-rp2350-cross | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：MQTT 网关桥接 BLE/Modbus（RP2040 ↔ RP2350 · R05-001） |
| [r05-rp2040-rp2350-cross-toolchain-002.md](./r05-rp2040-rp2350-cross-toolchain-002.md) | 工具链命令 | rp2040-rp2350-cross | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：TLS 内存/栈占用优化（RP2040 ↔ RP2350 · R05-002） |
| [r05-rp2040-rp2350-cross-toolchain-003.md](./r05-rp2040-rp2350-cross-toolchain-003.md) | 工具链命令 | rp2040-rp2350-cross | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：代理 HTTP_PROXY 与 TLS（RP2040 ↔ RP2350 · R05-003） |
| [r05-rp2040-rp2350-cross-toolchain-004.md](./r05-rp2040-rp2350-cross-toolchain-004.md) | 工具链命令 | rp2040-rp2350-cross | Wi-Fi/802.11：Wi-Fi 企业级 802.1X（按支持） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：Wi-Fi 企业级 802.1X（按支持）（RP2040 ↔ RP2350 · R05-004） |
| [r05-rp2040-rp2350-cross-toolchain-005.md](./r05-rp2040-rp2350-cross-toolchain-005.md) | 工具链命令 | rp2040-rp2350-cross | BLE/蓝牙低功耗：BLE 广播与扫描（GAP） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：BLE 广播与扫描（GAP）（RP2040 ↔ RP2350 · R05-005） |
| [r05-rp2040-rp2350-cross-toolchain-006.md](./r05-rp2040-rp2350-cross-toolchain-006.md) | 工具链命令 | rp2040-rp2350-cross | 以太网/LwIP：PHY 复位与地址（MDIO） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：PHY 复位与地址（MDIO）（RP2040 ↔ RP2350 · R05-006） |
| [r05-rp2040-rp2350-cross-error-001.md](./r05-rp2040-rp2350-cross-error-001.md) | 错误码 | rp2040-rp2350-cross | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：双向认证 mTLS 客户端证书（RP2040 ↔ RP2350 · R05-001） |
| [r05-rp2040-rp2350-cross-error-002.md](./r05-rp2040-rp2350-cross-error-002.md) | 错误码 | rp2040-rp2350-cross | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：Socket 非阻塞与超时（RP2040 ↔ RP2350 · R05-002） |
| [r05-rp2040-rp2350-cross-error-003.md](./r05-rp2040-rp2350-cross-error-003.md) | 错误码 | rp2040-rp2350-cross | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：Wi-Fi 漫游与 RSSI 门限（RP2040 ↔ RP2350 · R05-003） |
| [r05-rp2040-rp2350-cross-error-004.md](./r05-rp2040-rp2350-cross-error-004.md) | 错误码 | rp2040-rp2350-cross | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：BLE 广播数据格式（AD Structure）（RP2040 ↔ RP2350 · R05-004） |
| [r05-rp2040-rp2350-cross-error-005.md](./r05-rp2040-rp2350-cross-error-005.md) | 错误码 | rp2040-rp2350-cross | 以太网/LwIP：SPI 以太网 W5500 接线 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：SPI 以太网 W5500 接线（RP2040 ↔ RP2350 · R05-005） |
| [r05-rp2040-rp2350-cross-api-001.md](./r05-rp2040-rp2350-cross-api-001.md) | API 对照 | rp2040-rp2350-cross | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：Wi-Fi 天线匹配与净空（RP2040 ↔ RP2350 · R05-001） |
| [r05-rp2040-rp2350-cross-api-002.md](./r05-rp2040-rp2350-cross-api-002.md) | API 对照 | rp2040-rp2350-cross | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：BLE 网关桥接 MQTT（RP2040 ↔ RP2350 · R05-002） |
| [r05-rp2040-rp2350-cross-api-003.md](./r05-rp2040-rp2350-cross-api-003.md) | API 对照 | rp2040-rp2350-cross | 以太网/LwIP：PoE 供电与隔离 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：PoE 供电与隔离（RP2040 ↔ RP2350 · R05-003） |
| [r05-rp2040-rp2350-cross-api-004.md](./r05-rp2040-rp2350-cross-api-004.md) | API 对照 | rp2040-rp2350-cross | Thread/Zigbee/802.15.4：Matter over Thread 配网 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：Matter over Thread 配网（RP2040 ↔ RP2350 · R05-004） |
| [r05-rp2040-rp2350-cross-api-005.md](./r05-rp2040-rp2350-cross-api-005.md) | API 对照 | rp2040-rp2350-cross | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：LoRaWAN 网关/ChirpStack 联调（RP2040 ↔ RP2350 · R05-005） |
| [r05-rp2040-rp2350-cross-porting-001.md](./r05-rp2040-rp2350-cross-porting-001.md) | 移植/验证 | rp2040-rp2350-cross | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（R05-001） |
| [r05-rp2040-rp2350-cross-porting-002.md](./r05-rp2040-rp2350-cross-porting-002.md) | 移植/验证 | rp2040-rp2350-cross | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（R05-002） |
| [r05-rp2040-rp2350-cross-porting-003.md](./r05-rp2040-rp2350-cross-porting-003.md) | 移植/验证 | rp2040-rp2350-cross | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——HTTP/HTTPS 请求与 JSON（R05-003） |
| [r05-rp2350-pinout-001.md](./r05-rp2350-pinout-001.md) | 引脚映射 | rp2350 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | RP2350 引脚映射速查表：外接模组 CA 证书与时间校验（Raspberry Pi Pico 2 · R05-001） |
| [r05-rp2350-pinout-002.md](./r05-rp2350-pinout-002.md) | 引脚映射 | rp2350 | TCP/UDP/IP/网络调试：DNS 解析与缓存 | RP2350 引脚映射速查表：DNS 解析与缓存（Raspberry Pi Pico 2 W · R05-002） |
| [r05-rp2350-pinout-003.md](./r05-rp2350-pinout-003.md) | 引脚映射 | rp2350 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | RP2350 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（RP2350-Zero · R05-003） |
| [r05-rp2350-pinout-004.md](./r05-rp2350-pinout-004.md) | 引脚映射 | rp2350 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | RP2350 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（Adafruit Feather RP2350 · R05-004） |
| [r05-rp2350-pinout-005.md](./r05-rp2350-pinout-005.md) | 引脚映射 | rp2350 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | RP2350 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Pimoroni Pico Plus 2 · R05-005） |
| [r05-rp2350-pinout-006.md](./r05-rp2350-pinout-006.md) | 引脚映射 | rp2350 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | RP2350 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（Raspberry Pi Pico 2 · R05-006） |
| [r05-rp2350-pinout-007.md](./r05-rp2350-pinout-007.md) | 引脚映射 | rp2350 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | RP2350 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Raspberry Pi Pico 2 W · R05-007） |
| [r05-rp2350-pinout-008.md](./r05-rp2350-pinout-008.md) | 引脚映射 | rp2350 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | RP2350 引脚映射速查表：外接 AT 网关：CoAP 请求/响应与 Observe（RP2350-Zero · R05-008） |
| [r05-rp2350-pinout-009.md](./r05-rp2350-pinout-009.md) | 引脚映射 | rp2350 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | RP2350 引脚映射速查表：外接 AT 网关：MQTT over TLS 端口 8883（Adafruit Feather RP2350 · R05-009） |
| [r05-rp2350-pinout-010.md](./r05-rp2350-pinout-010.md) | 引脚映射 | rp2350 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | RP2350 引脚映射速查表：外接 AT 网关：防火墙 nftables/iptables（Pimoroni Pico Plus 2 · R05-010） |
| [r05-rp2350-pinout-011.md](./r05-rp2350-pinout-011.md) | 引脚映射 | rp2350 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | RP2350 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（Raspberry Pi Pico 2 · R05-011） |
| [r05-rp2350-pinout-012.md](./r05-rp2350-pinout-012.md) | 引脚映射 | rp2350 | BLE/蓝牙低功耗：BLE 多连接与连接调度 | RP2350 引脚映射速查表：BLE 多连接与连接调度（Raspberry Pi Pico 2 W · R05-012） |
| [r05-rp2350-pinout-013.md](./r05-rp2350-pinout-013.md) | 引脚映射 | rp2350 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | RP2350 引脚映射速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（RP2350-Zero · R05-013） |
| [r05-rp2350-periph-001.md](./r05-rp2350-periph-001.md) | 外设/寄存器 | rp2350 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | RP2350 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（Raspberry Pi Pico 2 W · R05-001） |
| [r05-rp2350-periph-002.md](./r05-rp2350-periph-002.md) | 外设/寄存器 | rp2350 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | RP2350 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（RP2350-Zero · R05-002） |
| [r05-rp2350-periph-003.md](./r05-rp2350-periph-003.md) | 外设/寄存器 | rp2350 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | RP2350 外设/寄存器速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（Adafruit Feather RP2350 · R05-003） |
| [r05-rp2350-periph-004.md](./r05-rp2350-periph-004.md) | 外设/寄存器 | rp2350 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | RP2350 外设/寄存器速查表：外接模组 CA 证书与时间校验（Pimoroni Pico Plus 2 · R05-004） |
| [r05-rp2350-periph-005.md](./r05-rp2350-periph-005.md) | 外设/寄存器 | rp2350 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | RP2350 外设/寄存器速查表：外接 AT 网关：DNS 解析与缓存（Raspberry Pi Pico 2 · R05-005） |
| [r05-rp2350-periph-006.md](./r05-rp2350-periph-006.md) | 外设/寄存器 | rp2350 | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | RP2350 外设/寄存器速查表：Wi-Fi 配网（SoftAP/BLE/按键）（Raspberry Pi Pico 2 W · R05-006） |
| [r05-rp2350-periph-007.md](./r05-rp2350-periph-007.md) | 外设/寄存器 | rp2350 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | RP2350 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（RP2350-Zero · R05-007） |
| [r05-rp2350-periph-008.md](./r05-rp2350-periph-008.md) | 外设/寄存器 | rp2350 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | RP2350 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Adafruit Feather RP2350 · R05-008） |
| [r05-rp2350-periph-009.md](./r05-rp2350-periph-009.md) | 外设/寄存器 | rp2350 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | RP2350 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（Pimoroni Pico Plus 2 · R05-009） |
| [r05-rp2350-periph-010.md](./r05-rp2350-periph-010.md) | 外设/寄存器 | rp2350 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | RP2350 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Raspberry Pi Pico 2 · R05-010） |
| [r05-rp2350-periph-011.md](./r05-rp2350-periph-011.md) | 外设/寄存器 | rp2350 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | RP2350 外设/寄存器速查表：CoAP 请求/响应与 Observe（Raspberry Pi Pico 2 W · R05-011） |
| [r05-rp2350-wiring-001.md](./r05-rp2350-wiring-001.md) | 模块接线 | rp2350 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | RP2350 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（RP2350-Zero · R05-001） |
| [r05-rp2350-wiring-002.md](./r05-rp2350-wiring-002.md) | 模块接线 | rp2350 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | RP2350 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（Adafruit Feather RP2350 · R05-002） |
| [r05-rp2350-wiring-003.md](./r05-rp2350-wiring-003.md) | 模块接线 | rp2350 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | RP2350 模块接线速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（Pimoroni Pico Plus 2 · R05-003） |
| [r05-rp2350-wiring-004.md](./r05-rp2350-wiring-004.md) | 模块接线 | rp2350 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | RP2350 模块接线速查表：外接 AT 网关：随机数熵源与 RNG（Raspberry Pi Pico 2 · R05-004） |
| [r05-rp2350-wiring-005.md](./r05-rp2350-wiring-005.md) | 模块接线 | rp2350 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | RP2350 模块接线速查表：弱网/丢包/延迟模拟 tc netem（Raspberry Pi Pico 2 W · R05-005） |
| [r05-rp2350-wiring-006.md](./r05-rp2350-wiring-006.md) | 模块接线 | rp2350 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | RP2350 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（RP2350-Zero · R05-006） |
| [r05-rp2350-wiring-007.md](./r05-rp2350-wiring-007.md) | 模块接线 | rp2350 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | RP2350 模块接线速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（Adafruit Feather RP2350 · R05-007） |
| [r05-rp2350-toolchain-001.md](./r05-rp2350-toolchain-001.md) | 工具链命令 | rp2350 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | RP2350 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（Adafruit Feather RP2350 · R05-001） |
| [r05-rp2350-toolchain-002.md](./r05-rp2350-toolchain-002.md) | 工具链命令 | rp2350 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | RP2350 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（Pimoroni Pico Plus 2 · R05-002） |
| [r05-rp2350-toolchain-003.md](./r05-rp2350-toolchain-003.md) | 工具链命令 | rp2350 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | RP2350 工具链命令速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（Raspberry Pi Pico 2 · R05-003） |
| [r05-rp2350-toolchain-004.md](./r05-rp2350-toolchain-004.md) | 工具链命令 | rp2350 | TLS/DTLS/安全连接：TLS 会话恢复与内存 | RP2350 工具链命令速查表：TLS 会话恢复与内存（Raspberry Pi Pico 2 W · R05-004） |
| [r05-rp2350-toolchain-005.md](./r05-rp2350-toolchain-005.md) | 工具链命令 | rp2350 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | RP2350 工具链命令速查表：外接 AT 网关：TCP Keepalive 与重连（RP2350-Zero · R05-005） |
| [r05-rp2350-toolchain-006.md](./r05-rp2350-toolchain-006.md) | 工具链命令 | rp2350 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | RP2350 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（Adafruit Feather RP2350 · R05-006） |
| [r05-rp2350-toolchain-007.md](./r05-rp2350-toolchain-007.md) | 工具链命令 | rp2350 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | RP2350 工具链命令速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（Pimoroni Pico Plus 2 · R05-007） |
| [r05-rp2350-toolchain-008.md](./r05-rp2350-toolchain-008.md) | 工具链命令 | rp2350 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | RP2350 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（Raspberry Pi Pico 2 · R05-008） |
| [r05-rp2350-toolchain-009.md](./r05-rp2350-toolchain-009.md) | 工具链命令 | rp2350 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | RP2350 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（Raspberry Pi Pico 2 W · R05-009） |
| [r05-rp2350-toolchain-010.md](./r05-rp2350-toolchain-010.md) | 工具链命令 | rp2350 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | RP2350 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（RP2350-Zero · R05-010） |
| [r05-rp2350-error-001.md](./r05-rp2350-error-001.md) | 错误码 | rp2350 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | RP2350 错误码速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（Pimoroni Pico Plus 2 · R05-001） |
| [r05-rp2350-error-002.md](./r05-rp2350-error-002.md) | 错误码 | rp2350 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | RP2350 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（Raspberry Pi Pico 2 · R05-002） |
| [r05-rp2350-error-003.md](./r05-rp2350-error-003.md) | 错误码 | rp2350 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | RP2350 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（Raspberry Pi Pico 2 W · R05-003） |
| [r05-rp2350-error-004.md](./r05-rp2350-error-004.md) | 错误码 | rp2350 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | RP2350 错误码速查表：外接 AT 网关：MQTT 吞吐与内存预算（RP2350-Zero · R05-004） |
| [r05-rp2350-error-005.md](./r05-rp2350-error-005.md) | 错误码 | rp2350 | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | RP2350 错误码速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（Adafruit Feather RP2350 · R05-005） |
| [r05-rp2350-error-006.md](./r05-rp2350-error-006.md) | 错误码 | rp2350 | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | RP2350 错误码速查表：外接 AT 网关：UDP 广播与单播（Pimoroni Pico Plus 2 · R05-006） |
| [r05-rp2350-error-007.md](./r05-rp2350-error-007.md) | 错误码 | rp2350 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | RP2350 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（Raspberry Pi Pico 2 · R05-007） |
| [r05-rp2350-api-001.md](./r05-rp2350-api-001.md) | API 对照 | rp2350 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | RP2350 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（Raspberry Pi Pico 2 · R05-001） |
| [r05-rp2350-api-002.md](./r05-rp2350-api-002.md) | API 对照 | rp2350 | BLE/蓝牙低功耗：BLE OTA/DFU | RP2350 API 对照速查表：BLE OTA/DFU（Raspberry Pi Pico 2 W · R05-002） |
| [r05-rp2350-api-003.md](./r05-rp2350-api-003.md) | API 对照 | rp2350 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | RP2350 API 对照速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（RP2350-Zero · R05-003） |
| [r05-rp2350-api-004.md](./r05-rp2350-api-004.md) | API 对照 | rp2350 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | RP2350 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（Adafruit Feather RP2350 · R05-004） |
| [r05-rp2350-api-005.md](./r05-rp2350-api-005.md) | API 对照 | rp2350 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | RP2350 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（Pimoroni Pico Plus 2 · R05-005） |
| [r05-rp2350-api-006.md](./r05-rp2350-api-006.md) | API 对照 | rp2350 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 抓包（Wireshark/tshark） | RP2350 API 对照速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）（Raspberry Pi Pico 2 · R05-006） |
| [r05-rp2350-api-007.md](./r05-rp2350-api-007.md) | API 对照 | rp2350 | TLS/DTLS/安全连接：安全启动与密钥存储 | RP2350 API 对照速查表：安全启动与密钥存储（Raspberry Pi Pico 2 W · R05-007） |
| [r05-rp2350-porting-001.md](./r05-rp2350-porting-001.md) | 移植/验证 | rp2350 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——MQTT 主题设计与 QoS 选择（STM32F4 → RP2350 · R05-001） |
| [r05-rp2350-porting-002.md](./r05-rp2350-porting-002.md) | 移植/验证 | rp2350 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——外接 AT 网关：随机数熵源与 RNG（nRF52 → RP2350 · R05-002） |
| [r05-rp2350-porting-003.md](./r05-rp2350-porting-003.md) | 移植/验证 | rp2350 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——外接 AT 网关：弱网/丢包/延迟模拟 tc netem（RP2040 → RP2350 · R05-003） |
| [r05-rp2350-porting-004.md](./r05-rp2350-porting-004.md) | 移植/验证 | rp2350 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（RP2040 → RP2350 · R05-004） |
| [r05-rp2350-porting-005.md](./r05-rp2350-porting-005.md) | 移植/验证 | rp2350 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（nRF52 → RP2350 · R05-005） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 250 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 3 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 49 |
| 中断优先级与响应（`interrupt`） | 49 |
| 时钟树与定时源（`clock`） | 52 |
| 看门狗与复位安全（`watchdog`） | 49 |
| 调度与实时性（`scheduling`） | 51 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rp2040 | 150 | 引脚映射 33、外设/寄存器 27、模块接线 18、工具链命令 24、错误码 18、API 对照 18、移植/验证 12 |
| rp2350 | 60 | 引脚映射 13、外设/寄存器 11、模块接线 7、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| rp2040-rp2350-cross | 40 | 引脚映射 9、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-rp2040-pinout-001.md](./r06-rp2040-pinout-001.md) | 引脚映射 | rp2040 | 调度与实时性：死锁与锁顺序 | RP2040 引脚映射速查表：死锁与锁顺序（Raspberry Pi Pico · R06-001） |
| [r06-rp2040-pinout-002.md](./r06-rp2040-pinout-002.md) | 引脚映射 | rp2040 | RTOS 内核与并发：RTOS 运行统计与追踪 | RP2040 引脚映射速查表：RTOS 运行统计与追踪（Raspberry Pi Pico W · R06-002） |
| [r06-rp2040-pinout-003.md](./r06-rp2040-pinout-003.md) | 引脚映射 | rp2040 | 中断优先级与响应：中断向量命名与启动文件 | RP2040 引脚映射速查表：中断向量命名与启动文件（Pico WH · R06-003） |
| [r06-rp2040-pinout-004.md](./r06-rp2040-pinout-004.md) | 引脚映射 | rp2040 | 时钟树与定时源：HSE 与 HSI 起振及切换 | RP2040 引脚映射速查表：HSE 与 HSI 起振及切换（RP2040-Zero · R06-004） |
| [r06-rp2040-pinout-005.md](./r06-rp2040-pinout-005.md) | 引脚映射 | rp2040 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | RP2040 引脚映射速查表：窗口看门狗 WWDG 窗口（XIAO RP2040 · R06-005） |
| [r06-rp2040-pinout-006.md](./r06-rp2040-pinout-006.md) | 引脚映射 | rp2040 | 调度与实时性：速率单调调度 RMS | RP2040 引脚映射速查表：速率单调调度 RMS（Adafruit Feather RP2040 · R06-006） |
| [r06-rp2040-pinout-007.md](./r06-rp2040-pinout-007.md) | 引脚映射 | rp2040 | RTOS 内核与并发：队列长度与阻塞超时 | RP2040 引脚映射速查表：队列长度与阻塞超时（Raspberry Pi Pico · R06-007） |
| [r06-rp2040-pinout-008.md](./r06-rp2040-pinout-008.md) | 引脚映射 | rp2040 | 中断优先级与响应：PRIMASK 与临界区保护 | RP2040 引脚映射速查表：PRIMASK 与临界区保护（Raspberry Pi Pico W · R06-008） |
| [r06-rp2040-pinout-009.md](./r06-rp2040-pinout-009.md) | 引脚映射 | rp2040 | 时钟树与定时源：MSI 多速内部时钟 | RP2040 引脚映射速查表：MSI 多速内部时钟（Pico WH · R06-009） |
| [r06-rp2040-pinout-010.md](./r06-rp2040-pinout-010.md) | 引脚映射 | rp2040 | 看门狗与复位安全：早期唤醒中断 EWI | RP2040 引脚映射速查表：早期唤醒中断 EWI（RP2040-Zero · R06-010） |
| [r06-rp2040-pinout-011.md](./r06-rp2040-pinout-011.md) | 引脚映射 | rp2040 | 调度与实时性：任务周期与截止时间 | RP2040 引脚映射速查表：任务周期与截止时间（XIAO RP2040 · R06-011） |
| [r06-rp2040-pinout-012.md](./r06-rp2040-pinout-012.md) | 引脚映射 | rp2040 | RTOS 内核与并发：任务通知替代队列 | RP2040 引脚映射速查表：任务通知替代队列（Adafruit Feather RP2040 · R06-012） |
| [r06-rp2040-pinout-013.md](./r06-rp2040-pinout-013.md) | 引脚映射 | rp2040 | 中断优先级与响应：中断标志清除与重复进入 | RP2040 引脚映射速查表：中断标志清除与重复进入（Raspberry Pi Pico · R06-013） |
| [r06-rp2040-pinout-014.md](./r06-rp2040-pinout-014.md) | 引脚映射 | rp2040 | 时钟树与定时源：定时器预分频与计数周期 | RP2040 引脚映射速查表：定时器预分频与计数周期（Raspberry Pi Pico W · R06-014） |
| [r06-rp2040-pinout-015.md](./r06-rp2040-pinout-015.md) | 引脚映射 | rp2040 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | RP2040 引脚映射速查表：看门狗在 Tickless 下的处理（Pico WH · R06-015） |
| [r06-rp2040-pinout-016.md](./r06-rp2040-pinout-016.md) | 引脚映射 | rp2040 | 调度与实时性：双核负载均衡与任务绑核 | RP2040 引脚映射速查表：双核负载均衡与任务绑核（RP2040-Zero · R06-016） |
| [r06-rp2040-pinout-017.md](./r06-rp2040-pinout-017.md) | 引脚映射 | rp2040 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | RP2040 引脚映射速查表：RTOS 堆方案 heap_1 至 heap_5（XIAO RP2040 · R06-017） |
| [r06-rp2040-pinout-018.md](./r06-rp2040-pinout-018.md) | 引脚映射 | rp2040 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | RP2040 引脚映射速查表：PLIC 与 CLIC 中断控制器（Adafruit Feather RP2040 · R06-018） |
| [r06-rp2040-pinout-019.md](./r06-rp2040-pinout-019.md) | 引脚映射 | rp2040 | 时钟树与定时源：TIMER 微秒时基与 RTC 对照 | RP2040 引脚映射速查表：TIMER 微秒时基与 RTC 对照（Raspberry Pi Pico · R06-019） |
| [r06-rp2040-pinout-020.md](./r06-rp2040-pinout-020.md) | 引脚映射 | rp2040 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | RP2040 引脚映射速查表：MSP430 WDT_A 间隔模式（Raspberry Pi Pico W · R06-020） |
| [r06-rp2040-pinout-021.md](./r06-rp2040-pinout-021.md) | 引脚映射 | rp2040 | 调度与实时性：双核任务周期抖动测量方法 | RP2040 引脚映射速查表：双核任务周期抖动测量方法（Pico WH · R06-021） |
| [r06-rp2040-pinout-022.md](./r06-rp2040-pinout-022.md) | 引脚映射 | rp2040 | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | RP2040 引脚映射速查表：FreeRTOS 消息缓冲与 IPC 对照（RP2040-Zero · R06-022） |
| [r06-rp2040-pinout-023.md](./r06-rp2040-pinout-023.md) | 引脚映射 | rp2040 | 中断优先级与响应：HardFault 与故障异常定位 | RP2040 引脚映射速查表：HardFault 与故障异常定位（XIAO RP2040 · R06-023） |
| [r06-rp2040-pinout-024.md](./r06-rp2040-pinout-024.md) | 引脚映射 | rp2040 | 时钟树与定时源：外部 32.768 kHz 晶振 | RP2040 引脚映射速查表：外部 32.768 kHz 晶振（Adafruit Feather RP2040 · R06-024） |
| [r06-rp2040-pinout-025.md](./r06-rp2040-pinout-025.md) | 引脚映射 | rp2040 | 看门狗与复位安全：看门狗与 Bootloader 交接 | RP2040 引脚映射速查表：看门狗与 Bootloader 交接（Raspberry Pi Pico · R06-025） |
| [r06-rp2040-pinout-026.md](./r06-rp2040-pinout-026.md) | 引脚映射 | rp2040 | 调度与实时性：优先级天花板协议 | RP2040 引脚映射速查表：优先级天花板协议（Raspberry Pi Pico W · R06-026） |
| [r06-rp2040-pinout-027.md](./r06-rp2040-pinout-027.md) | 引脚映射 | rp2040 | RTOS 内核与并发：RTOS 中断安全 API 规则 | RP2040 引脚映射速查表：RTOS 中断安全 API 规则（Pico WH · R06-027） |
| [r06-rp2040-pinout-028.md](./r06-rp2040-pinout-028.md) | 引脚映射 | rp2040 | 中断优先级与响应：Cortex-M NVIC 优先级与抢占 | RP2040 引脚映射速查表：Cortex-M NVIC 优先级与抢占（RP2040-Zero · R06-028） |
| [r06-rp2040-pinout-029.md](./r06-rp2040-pinout-029.md) | 引脚映射 | rp2040 | 时钟树与定时源：PLL 倍频与分频配置 | RP2040 引脚映射速查表：PLL 倍频与分频配置（XIAO RP2040 · R06-029） |
| [r06-rp2040-pinout-030.md](./r06-rp2040-pinout-030.md) | 引脚映射 | rp2040 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | RP2040 引脚映射速查表：任务看门狗 TWDT 与喂狗（Adafruit Feather RP2040 · R06-030） |
| [r06-rp2040-pinout-031.md](./r06-rp2040-pinout-031.md) | 引脚映射 | rp2040 | 调度与实时性：最早截止优先 EDF | RP2040 引脚映射速查表：最早截止优先 EDF（Raspberry Pi Pico · R06-031） |
| [r06-rp2040-pinout-032.md](./r06-rp2040-pinout-032.md) | 引脚映射 | rp2040 | RTOS 内核与并发：二值信号量与计数信号量 | RP2040 引脚映射速查表：二值信号量与计数信号量（Raspberry Pi Pico W · R06-032） |
| [r06-rp2040-pinout-033.md](./r06-rp2040-pinout-033.md) | 引脚映射 | rp2040 | 中断优先级与响应：向量表重定位与 Bootloader | RP2040 引脚映射速查表：向量表重定位与 Bootloader（Pico WH · R06-033） |
| [r06-rp2040-periph-001.md](./r06-rp2040-periph-001.md) | 外设/寄存器 | rp2040 | 中断优先级与响应：PRIMASK 与临界区保护 | RP2040 外设/寄存器速查表：PRIMASK 与临界区保护（Raspberry Pi Pico W · R06-001） |
| [r06-rp2040-periph-002.md](./r06-rp2040-periph-002.md) | 外设/寄存器 | rp2040 | 时钟树与定时源：MSI 多速内部时钟 | RP2040 外设/寄存器速查表：MSI 多速内部时钟（Pico WH · R06-002） |
| [r06-rp2040-periph-003.md](./r06-rp2040-periph-003.md) | 外设/寄存器 | rp2040 | 看门狗与复位安全：早期唤醒中断 EWI | RP2040 外设/寄存器速查表：早期唤醒中断 EWI（RP2040-Zero · R06-003） |
| [r06-rp2040-periph-004.md](./r06-rp2040-periph-004.md) | 外设/寄存器 | rp2040 | 调度与实时性：任务周期与截止时间 | RP2040 外设/寄存器速查表：任务周期与截止时间（XIAO RP2040 · R06-004） |
| [r06-rp2040-periph-005.md](./r06-rp2040-periph-005.md) | 外设/寄存器 | rp2040 | RTOS 内核与并发：任务通知替代队列 | RP2040 外设/寄存器速查表：任务通知替代队列（Adafruit Feather RP2040 · R06-005） |
| [r06-rp2040-periph-006.md](./r06-rp2040-periph-006.md) | 外设/寄存器 | rp2040 | 中断优先级与响应：中断标志清除与重复进入 | RP2040 外设/寄存器速查表：中断标志清除与重复进入（Raspberry Pi Pico · R06-006） |
| [r06-rp2040-periph-007.md](./r06-rp2040-periph-007.md) | 外设/寄存器 | rp2040 | 时钟树与定时源：定时器预分频与计数周期 | RP2040 外设/寄存器速查表：定时器预分频与计数周期（Raspberry Pi Pico W · R06-007） |
| [r06-rp2040-periph-008.md](./r06-rp2040-periph-008.md) | 外设/寄存器 | rp2040 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | RP2040 外设/寄存器速查表：看门狗在 Tickless 下的处理（Pico WH · R06-008） |
| [r06-rp2040-periph-009.md](./r06-rp2040-periph-009.md) | 外设/寄存器 | rp2040 | 调度与实时性：双核负载均衡与任务绑核 | RP2040 外设/寄存器速查表：双核负载均衡与任务绑核（RP2040-Zero · R06-009） |
| [r06-rp2040-periph-010.md](./r06-rp2040-periph-010.md) | 外设/寄存器 | rp2040 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | RP2040 外设/寄存器速查表：RTOS 堆方案 heap_1 至 heap_5（XIAO RP2040 · R06-010） |
| [r06-rp2040-periph-011.md](./r06-rp2040-periph-011.md) | 外设/寄存器 | rp2040 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | RP2040 外设/寄存器速查表：PLIC 与 CLIC 中断控制器（Adafruit Feather RP2040 · R06-011） |
| [r06-rp2040-periph-012.md](./r06-rp2040-periph-012.md) | 外设/寄存器 | rp2040 | 时钟树与定时源：TIMER 微秒时基与 RTC 对照 | RP2040 外设/寄存器速查表：TIMER 微秒时基与 RTC 对照（Raspberry Pi Pico · R06-012） |
| [r06-rp2040-periph-013.md](./r06-rp2040-periph-013.md) | 外设/寄存器 | rp2040 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | RP2040 外设/寄存器速查表：MSP430 WDT_A 间隔模式（Raspberry Pi Pico W · R06-013） |
| [r06-rp2040-periph-014.md](./r06-rp2040-periph-014.md) | 外设/寄存器 | rp2040 | 调度与实时性：双核任务周期抖动测量方法 | RP2040 外设/寄存器速查表：双核任务周期抖动测量方法（Pico WH · R06-014） |
| [r06-rp2040-periph-015.md](./r06-rp2040-periph-015.md) | 外设/寄存器 | rp2040 | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | RP2040 外设/寄存器速查表：FreeRTOS 消息缓冲与 IPC 对照（RP2040-Zero · R06-015） |
| [r06-rp2040-periph-016.md](./r06-rp2040-periph-016.md) | 外设/寄存器 | rp2040 | 中断优先级与响应：HardFault 与故障异常定位 | RP2040 外设/寄存器速查表：HardFault 与故障异常定位（XIAO RP2040 · R06-016） |
| [r06-rp2040-periph-017.md](./r06-rp2040-periph-017.md) | 外设/寄存器 | rp2040 | 时钟树与定时源：外部 32.768 kHz 晶振 | RP2040 外设/寄存器速查表：外部 32.768 kHz 晶振（Adafruit Feather RP2040 · R06-017） |
| [r06-rp2040-periph-018.md](./r06-rp2040-periph-018.md) | 外设/寄存器 | rp2040 | 看门狗与复位安全：看门狗与 Bootloader 交接 | RP2040 外设/寄存器速查表：看门狗与 Bootloader 交接（Raspberry Pi Pico · R06-018） |
| [r06-rp2040-periph-019.md](./r06-rp2040-periph-019.md) | 外设/寄存器 | rp2040 | 调度与实时性：优先级天花板协议 | RP2040 外设/寄存器速查表：优先级天花板协议（Raspberry Pi Pico W · R06-019） |
| [r06-rp2040-periph-020.md](./r06-rp2040-periph-020.md) | 外设/寄存器 | rp2040 | RTOS 内核与并发：RTOS 中断安全 API 规则 | RP2040 外设/寄存器速查表：RTOS 中断安全 API 规则（Pico WH · R06-020） |
| [r06-rp2040-periph-021.md](./r06-rp2040-periph-021.md) | 外设/寄存器 | rp2040 | 中断优先级与响应：Cortex-M NVIC 优先级与抢占 | RP2040 外设/寄存器速查表：Cortex-M NVIC 优先级与抢占（RP2040-Zero · R06-021） |
| [r06-rp2040-periph-022.md](./r06-rp2040-periph-022.md) | 外设/寄存器 | rp2040 | 时钟树与定时源：PLL 倍频与分频配置 | RP2040 外设/寄存器速查表：PLL 倍频与分频配置（XIAO RP2040 · R06-022） |
| [r06-rp2040-periph-023.md](./r06-rp2040-periph-023.md) | 外设/寄存器 | rp2040 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | RP2040 外设/寄存器速查表：任务看门狗 TWDT 与喂狗（Adafruit Feather RP2040 · R06-023） |
| [r06-rp2040-periph-024.md](./r06-rp2040-periph-024.md) | 外设/寄存器 | rp2040 | 调度与实时性：最早截止优先 EDF | RP2040 外设/寄存器速查表：最早截止优先 EDF（Raspberry Pi Pico · R06-024） |
| [r06-rp2040-periph-025.md](./r06-rp2040-periph-025.md) | 外设/寄存器 | rp2040 | RTOS 内核与并发：二值信号量与计数信号量 | RP2040 外设/寄存器速查表：二值信号量与计数信号量（Raspberry Pi Pico W · R06-025） |
| [r06-rp2040-periph-026.md](./r06-rp2040-periph-026.md) | 外设/寄存器 | rp2040 | 中断优先级与响应：向量表重定位与 Bootloader | RP2040 外设/寄存器速查表：向量表重定位与 Bootloader（Pico WH · R06-026） |
| [r06-rp2040-periph-027.md](./r06-rp2040-periph-027.md) | 外设/寄存器 | rp2040 | 时钟树与定时源：时钟安全系统 CSS | RP2040 外设/寄存器速查表：时钟安全系统 CSS（RP2040-Zero · R06-027） |
| [r06-rp2040-wiring-001.md](./r06-rp2040-wiring-001.md) | 模块接线 | rp2040 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | RP2040 模块接线速查表：时钟精度与 RTOS tick 漂移（Pico WH · R06-001） |
| [r06-rp2040-wiring-002.md](./r06-rp2040-wiring-002.md) | 模块接线 | rp2040 | 看门狗与复位安全：nRF WDT 重载与配置 | RP2040 模块接线速查表：nRF WDT 重载与配置（RP2040-Zero · R06-002） |
| [r06-rp2040-wiring-003.md](./r06-rp2040-wiring-003.md) | 模块接线 | rp2040 | 调度与实时性：FreeRTOS SMP 抢占与 Tickless 配置 | RP2040 模块接线速查表：FreeRTOS SMP 抢占与 Tickless 配置（XIAO RP2040 · R06-003） |
| [r06-rp2040-wiring-004.md](./r06-rp2040-wiring-004.md) | 模块接线 | rp2040 | RTOS 内核与并发：RTOS 钩子与断言配置 | RP2040 模块接线速查表：RTOS 钩子与断言配置（Adafruit Feather RP2040 · R06-004） |
| [r06-rp2040-wiring-005.md](./r06-rp2040-wiring-005.md) | 模块接线 | rp2040 | 中断优先级与响应：DMA 完成中断与半传输 | RP2040 模块接线速查表：DMA 完成中断与半传输（Raspberry Pi Pico · R06-005） |
| [r06-rp2040-wiring-006.md](./r06-rp2040-wiring-006.md) | 模块接线 | rp2040 | 时钟树与定时源：定时器时钟与 PWM 频率 | RP2040 模块接线速查表：定时器时钟与 PWM 频率（Raspberry Pi Pico W · R06-006） |
| [r06-rp2040-wiring-007.md](./r06-rp2040-wiring-007.md) | 模块接线 | rp2040 | 看门狗与复位安全：看门狗熔丝与选项字节 | RP2040 模块接线速查表：看门狗熔丝与选项字节（Pico WH · R06-007） |
| [r06-rp2040-wiring-008.md](./r06-rp2040-wiring-008.md) | 模块接线 | rp2040 | 调度与实时性：抢占式调度与时间片 | RP2040 模块接线速查表：抢占式调度与时间片（RP2040-Zero · R06-008） |
| [r06-rp2040-wiring-009.md](./r06-rp2040-wiring-009.md) | 模块接线 | rp2040 | RTOS 内核与并发：静态创建任务与内存预算 | RP2040 模块接线速查表：静态创建任务与内存预算（XIAO RP2040 · R06-009） |
| [r06-rp2040-wiring-010.md](./r06-rp2040-wiring-010.md) | 模块接线 | rp2040 | 中断优先级与响应：中断延迟测量与抖动 | RP2040 模块接线速查表：中断延迟测量与抖动（Adafruit Feather RP2040 · R06-010） |
| [r06-rp2040-wiring-011.md](./r06-rp2040-wiring-011.md) | 模块接线 | rp2040 | 时钟树与定时源：SysTick 时钟源与重载值 | RP2040 模块接线速查表：SysTick 时钟源与重载值（Raspberry Pi Pico · R06-011） |
| [r06-rp2040-wiring-012.md](./r06-rp2040-wiring-012.md) | 模块接线 | rp2040 | 看门狗与复位安全：RTC 看门狗与深睡 | RP2040 模块接线速查表：RTC 看门狗与深睡（Raspberry Pi Pico W · R06-012） |
| [r06-rp2040-wiring-013.md](./r06-rp2040-wiring-013.md) | 模块接线 | rp2040 | 调度与实时性：上下文切换时间测量 | RP2040 模块接线速查表：上下文切换时间测量（Pico WH · R06-013） |
| [r06-rp2040-wiring-014.md](./r06-rp2040-wiring-014.md) | 模块接线 | rp2040 | RTOS 内核与并发：递归互斥量与临界区 | RP2040 模块接线速查表：递归互斥量与临界区（RP2040-Zero · R06-014） |
| [r06-rp2040-wiring-015.md](./r06-rp2040-wiring-015.md) | 模块接线 | rp2040 | 中断优先级与响应：GPIO 中断去抖与清除 | RP2040 模块接线速查表：GPIO 中断去抖与清除（XIAO RP2040 · R06-015） |
| [r06-rp2040-wiring-016.md](./r06-rp2040-wiring-016.md) | 模块接线 | rp2040 | 时钟树与定时源：LPTIM 低功耗定时器时钟 | RP2040 模块接线速查表：LPTIM 低功耗定时器时钟（Adafruit Feather RP2040 · R06-016） |
| [r06-rp2040-wiring-017.md](./r06-rp2040-wiring-017.md) | 模块接线 | rp2040 | 看门狗与复位安全：外部看门狗监控芯片 | RP2040 模块接线速查表：外部看门狗监控芯片（Raspberry Pi Pico · R06-017） |
| [r06-rp2040-wiring-018.md](./r06-rp2040-wiring-018.md) | 模块接线 | rp2040 | 调度与实时性：事件驱动任务拆分 | RP2040 模块接线速查表：事件驱动任务拆分（Raspberry Pi Pico W · R06-018） |
| [r06-rp2040-toolchain-001.md](./r06-rp2040-toolchain-001.md) | 工具链命令 | rp2040 | 调度与实时性：优先级天花板协议 | RP2040 工具链命令速查表：优先级天花板协议（RP2040-Zero · R06-001） |
| [r06-rp2040-toolchain-002.md](./r06-rp2040-toolchain-002.md) | 工具链命令 | rp2040 | RTOS 内核与并发：RTOS 中断安全 API 规则 | RP2040 工具链命令速查表：RTOS 中断安全 API 规则（XIAO RP2040 · R06-002） |
| [r06-rp2040-toolchain-003.md](./r06-rp2040-toolchain-003.md) | 工具链命令 | rp2040 | 中断优先级与响应：Cortex-M NVIC 优先级与抢占 | RP2040 工具链命令速查表：Cortex-M NVIC 优先级与抢占（Adafruit Feather RP2040 · R06-003） |
| [r06-rp2040-toolchain-004.md](./r06-rp2040-toolchain-004.md) | 工具链命令 | rp2040 | 时钟树与定时源：PLL 倍频与分频配置 | RP2040 工具链命令速查表：PLL 倍频与分频配置（Raspberry Pi Pico · R06-004） |
| [r06-rp2040-toolchain-005.md](./r06-rp2040-toolchain-005.md) | 工具链命令 | rp2040 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | RP2040 工具链命令速查表：任务看门狗 TWDT 与喂狗（Raspberry Pi Pico W · R06-005） |
| [r06-rp2040-toolchain-006.md](./r06-rp2040-toolchain-006.md) | 工具链命令 | rp2040 | 调度与实时性：最早截止优先 EDF | RP2040 工具链命令速查表：最早截止优先 EDF（Pico WH · R06-006） |
| [r06-rp2040-toolchain-007.md](./r06-rp2040-toolchain-007.md) | 工具链命令 | rp2040 | RTOS 内核与并发：二值信号量与计数信号量 | RP2040 工具链命令速查表：二值信号量与计数信号量（RP2040-Zero · R06-007） |
| [r06-rp2040-toolchain-008.md](./r06-rp2040-toolchain-008.md) | 工具链命令 | rp2040 | 中断优先级与响应：向量表重定位与 Bootloader | RP2040 工具链命令速查表：向量表重定位与 Bootloader（XIAO RP2040 · R06-008） |
| [r06-rp2040-toolchain-009.md](./r06-rp2040-toolchain-009.md) | 工具链命令 | rp2040 | 时钟树与定时源：时钟安全系统 CSS | RP2040 工具链命令速查表：时钟安全系统 CSS（Adafruit Feather RP2040 · R06-009） |
| [r06-rp2040-toolchain-010.md](./r06-rp2040-toolchain-010.md) | 工具链命令 | rp2040 | 看门狗与复位安全：看门狗与调试冻结 | RP2040 工具链命令速查表：看门狗与调试冻结（Raspberry Pi Pico · R06-010） |
| [r06-rp2040-toolchain-011.md](./r06-rp2040-toolchain-011.md) | 工具链命令 | rp2040 | 调度与实时性：抖动测量与周期抖动 | RP2040 工具链命令速查表：抖动测量与周期抖动（Raspberry Pi Pico W · R06-011） |
| [r06-rp2040-toolchain-012.md](./r06-rp2040-toolchain-012.md) | 工具链命令 | rp2040 | RTOS 内核与并发：流缓冲区与消息缓冲区 | RP2040 工具链命令速查表：流缓冲区与消息缓冲区（Pico WH · R06-012） |
| [r06-rp2040-toolchain-013.md](./r06-rp2040-toolchain-013.md) | 工具链命令 | rp2040 | 中断优先级与响应：ISR 最小化与延迟处理 | RP2040 工具链命令速查表：ISR 最小化与延迟处理（RP2040-Zero · R06-013） |
| [r06-rp2040-toolchain-014.md](./r06-rp2040-toolchain-014.md) | 工具链命令 | rp2040 | 时钟树与定时源：晶振频偏与负载电容 | RP2040 工具链命令速查表：晶振频偏与负载电容（XIAO RP2040 · R06-014） |
| [r06-rp2040-toolchain-015.md](./r06-rp2040-toolchain-015.md) | 工具链命令 | rp2040 | 看门狗与复位安全：看门狗设备与喂狗任务 | RP2040 工具链命令速查表：看门狗设备与喂狗任务（Adafruit Feather RP2040 · R06-015） |
| [r06-rp2040-toolchain-016.md](./r06-rp2040-toolchain-016.md) | 工具链命令 | rp2040 | 调度与实时性：固定优先级抢占与时间片 | RP2040 工具链命令速查表：固定优先级抢占与时间片（Raspberry Pi Pico · R06-016） |
| [r06-rp2040-toolchain-017.md](./r06-rp2040-toolchain-017.md) | 工具链命令 | rp2040 | RTOS 内核与并发：SMP 双核任务绑核与核间 FIFO | RP2040 工具链命令速查表：SMP 双核任务绑核与核间 FIFO（Raspberry Pi Pico W · R06-017） |
| [r06-rp2040-toolchain-018.md](./r06-rp2040-toolchain-018.md) | 工具链命令 | rp2040 | 中断优先级与响应：GIC 中断分发与亲和 | RP2040 工具链命令速查表：GIC 中断分发与亲和（Pico WH · R06-018） |
| [r06-rp2040-toolchain-019.md](./r06-rp2040-toolchain-019.md) | 工具链命令 | rp2040 | 时钟树与定时源：时钟档位与 Dormant 功耗权衡 | RP2040 工具链命令速查表：时钟档位与 Dormant 功耗权衡（RP2040-Zero · R06-019） |
| [r06-rp2040-toolchain-020.md](./r06-rp2040-toolchain-020.md) | 工具链命令 | rp2040 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | RP2040 工具链命令速查表：8051 WDT_CONTR 喂狗（XIAO RP2040 · R06-020） |
| [r06-rp2040-toolchain-021.md](./r06-rp2040-toolchain-021.md) | 工具链命令 | rp2040 | 调度与实时性：中断分配与双核负载隔离 | RP2040 工具链命令速查表：中断分配与双核负载隔离（Adafruit Feather RP2040 · R06-021） |
| [r06-rp2040-toolchain-022.md](./r06-rp2040-toolchain-022.md) | 工具链命令 | rp2040 | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | RP2040 工具链命令速查表：RTOS 启动顺序与调度器启动（Raspberry Pi Pico · R06-022） |
| [r06-rp2040-toolchain-023.md](./r06-rp2040-toolchain-023.md) | 工具链命令 | rp2040 | 中断优先级与响应：串口接收中断与环形缓冲 | RP2040 工具链命令速查表：串口接收中断与环形缓冲（Raspberry Pi Pico W · R06-023） |
| [r06-rp2040-toolchain-024.md](./r06-rp2040-toolchain-024.md) | 工具链命令 | rp2040 | 时钟树与定时源：内部 RC 时钟校准 | RP2040 工具链命令速查表：内部 RC 时钟校准（Pico WH · R06-024） |
| [r06-rp2040-error-001.md](./r06-rp2040-error-001.md) | 错误码 | rp2040 | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | RP2040 错误码速查表：AHB 与 APB 分频及定时器时钟（XIAO RP2040 · R06-001） |
| [r06-rp2040-error-002.md](./r06-rp2040-error-002.md) | 错误码 | rp2040 | 看门狗与复位安全：中断看门狗 IWDT | RP2040 错误码速查表：中断看门狗 IWDT（Adafruit Feather RP2040 · R06-002） |
| [r06-rp2040-error-003.md](./r06-rp2040-error-003.md) | 错误码 | rp2040 | 调度与实时性：优先级反转与继承 | RP2040 错误码速查表：优先级反转与继承（Raspberry Pi Pico · R06-003） |
| [r06-rp2040-error-004.md](./r06-rp2040-error-004.md) | 错误码 | rp2040 | RTOS 内核与并发：互斥量与优先级继承 | RP2040 错误码速查表：互斥量与优先级继承（Raspberry Pi Pico W · R06-004） |
| [r06-rp2040-error-005.md](./r06-rp2040-error-005.md) | 错误码 | rp2040 | 中断优先级与响应：EXTI 线映射与触发沿 | RP2040 错误码速查表：EXTI 线映射与触发沿（Pico WH · R06-005） |
| [r06-rp2040-error-006.md](./r06-rp2040-error-006.md) | 错误码 | rp2040 | 时钟树与定时源：MCO 时钟输出与测量 | RP2040 错误码速查表：MCO 时钟输出与测量（RP2040-Zero · R06-006） |
| [r06-rp2040-error-007.md](./r06-rp2040-error-007.md) | 错误码 | rp2040 | 看门狗与复位安全：低优先级任务喂狗风险 | RP2040 错误码速查表：低优先级任务喂狗风险（XIAO RP2040 · R06-007） |
| [r06-rp2040-error-008.md](./r06-rp2040-error-008.md) | 错误码 | rp2040 | 调度与实时性：协同式调度与状态机 | RP2040 错误码速查表：协同式调度与状态机（Adafruit Feather RP2040 · R06-008） |
| [r06-rp2040-error-009.md](./r06-rp2040-error-009.md) | 错误码 | rp2040 | RTOS 内核与并发：软件定时器与定时器服务任务 | RP2040 错误码速查表：软件定时器与定时器服务任务（Raspberry Pi Pico · R06-009） |
| [r06-rp2040-error-010.md](./r06-rp2040-error-010.md) | 错误码 | rp2040 | 中断优先级与响应：RTOS 中断优先级上限 | RP2040 错误码速查表：RTOS 中断优先级上限（Raspberry Pi Pico W · R06-010） |
| [r06-rp2040-error-011.md](./r06-rp2040-error-011.md) | 错误码 | rp2040 | 时钟树与定时源：低功耗模式时钟切换 | RP2040 错误码速查表：低功耗模式时钟切换（Pico WH · R06-011） |
| [r06-rp2040-error-012.md](./r06-rp2040-error-012.md) | 错误码 | rp2040 | 看门狗与复位安全：运行时看门狗任务托管 | RP2040 错误码速查表：运行时看门狗任务托管（RP2040-Zero · R06-012） |
| [r06-rp2040-error-013.md](./r06-rp2040-error-013.md) | 错误码 | rp2040 | 调度与实时性：截止时间调度与可调度性分析 | RP2040 错误码速查表：截止时间调度与可调度性分析（XIAO RP2040 · R06-013） |
| [r06-rp2040-error-014.md](./r06-rp2040-error-014.md) | 错误码 | rp2040 | RTOS 内核与并发：ISR 到任务的延迟处理 | RP2040 错误码速查表：ISR 到任务的延迟处理（Adafruit Feather RP2040 · R06-014） |
| [r06-rp2040-error-015.md](./r06-rp2040-error-015.md) | 错误码 | rp2040 | 中断优先级与响应：看门狗与唤醒中断 | RP2040 错误码速查表：看门狗与唤醒中断（Raspberry Pi Pico · R06-015） |
| [r06-rp2040-error-016.md](./r06-rp2040-error-016.md) | 错误码 | rp2040 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | RP2040 错误码速查表：时钟精度与 RTOS tick 漂移（Raspberry Pi Pico W · R06-016） |
| [r06-rp2040-error-017.md](./r06-rp2040-error-017.md) | 错误码 | rp2040 | 看门狗与复位安全：nRF WDT 重载与配置 | RP2040 错误码速查表：nRF WDT 重载与配置（Pico WH · R06-017） |
| [r06-rp2040-error-018.md](./r06-rp2040-error-018.md) | 错误码 | rp2040 | 调度与实时性：FreeRTOS SMP 抢占与 Tickless 配置 | RP2040 错误码速查表：FreeRTOS SMP 抢占与 Tickless 配置（RP2040-Zero · R06-018） |
| [r06-rp2040-api-001.md](./r06-rp2040-api-001.md) | API 对照 | rp2040 | RTOS 内核与并发：任务栈大小与高水位线 | RP2040 API 对照速查表：任务栈大小与高水位线（Adafruit Feather RP2040 · R06-001） |
| [r06-rp2040-api-002.md](./r06-rp2040-api-002.md) | API 对照 | rp2040 | 中断优先级与响应：中断嵌套与 PRIMASK 屏蔽 | RP2040 API 对照速查表：中断嵌套与 PRIMASK 屏蔽（Raspberry Pi Pico · R06-002） |
| [r06-rp2040-api-003.md](./r06-rp2040-api-003.md) | API 对照 | rp2040 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | RP2040 API 对照速查表：RTC 时钟源 LSE 与 LSI 校准（Raspberry Pi Pico W · R06-003） |
| [r06-rp2040-api-004.md](./r06-rp2040-api-004.md) | API 对照 | rp2040 | 看门狗与复位安全：看门狗复位标志与原因 | RP2040 API 对照速查表：看门狗复位标志与原因（Pico WH · R06-004） |
| [r06-rp2040-api-005.md](./r06-rp2040-api-005.md) | API 对照 | rp2040 | 调度与实时性：CPU 负载与空闲任务统计 | RP2040 API 对照速查表：CPU 负载与空闲任务统计（RP2040-Zero · R06-005） |
| [r06-rp2040-api-006.md](./r06-rp2040-api-006.md) | API 对照 | rp2040 | RTOS 内核与并发：事件组与多任务同步 | RP2040 API 对照速查表：事件组与多任务同步（XIAO RP2040 · R06-006） |
| [r06-rp2040-api-007.md](./r06-rp2040-api-007.md) | API 对照 | rp2040 | 中断优先级与响应：定时器更新与比较中断 | RP2040 API 对照速查表：定时器更新与比较中断（Adafruit Feather RP2040 · R06-007） |
| [r06-rp2040-api-008.md](./r06-rp2040-api-008.md) | API 对照 | rp2040 | 时钟树与定时源：看门狗时钟 LSI 偏差 | RP2040 API 对照速查表：看门狗时钟 LSI 偏差（Raspberry Pi Pico · R06-008） |
| [r06-rp2040-api-009.md](./r06-rp2040-api-009.md) | API 对照 | rp2040 | 看门狗与复位安全：看门狗超时与 LSI 公差 | RP2040 API 对照速查表：看门狗超时与 LSI 公差（Raspberry Pi Pico W · R06-009） |
| [r06-rp2040-api-010.md](./r06-rp2040-api-010.md) | API 对照 | rp2040 | 调度与实时性：看门狗与调度健康监控 | RP2040 API 对照速查表：看门狗与调度健康监控（Pico WH · R06-010） |
| [r06-rp2040-api-011.md](./r06-rp2040-api-011.md) | API 对照 | rp2040 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | RP2040 API 对照速查表：Tickless Idle 低功耗节拍（RP2040-Zero · R06-011） |
| [r06-rp2040-api-012.md](./r06-rp2040-api-012.md) | API 对照 | rp2040 | 中断优先级与响应：中断亲和性与多核分发 | RP2040 API 对照速查表：中断亲和性与多核分发（XIAO RP2040 · R06-012） |
| [r06-rp2040-api-013.md](./r06-rp2040-api-013.md) | API 对照 | rp2040 | 时钟树与定时源：时钟门控与外设使能 | RP2040 API 对照速查表：时钟门控与外设使能（Adafruit Feather RP2040 · R06-013） |
| [r06-rp2040-api-014.md](./r06-rp2040-api-014.md) | API 对照 | rp2040 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | RP2040 API 对照速查表：AVR WDT 超时与睡眠唤醒（Raspberry Pi Pico · R06-014） |
| [r06-rp2040-api-015.md](./r06-rp2040-api-015.md) | API 对照 | rp2040 | 调度与实时性：优先级与绑核实验方法 | RP2040 API 对照速查表：优先级与绑核实验方法（Raspberry Pi Pico W · R06-015） |
| [r06-rp2040-api-016.md](./r06-rp2040-api-016.md) | API 对照 | rp2040 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | RP2040 API 对照速查表：前后台状态机与静态任务模型对照（Pico WH · R06-016） |
| [r06-rp2040-api-017.md](./r06-rp2040-api-017.md) | API 对照 | rp2040 | 中断优先级与响应：共享中断与中断风暴 | RP2040 API 对照速查表：共享中断与中断风暴（RP2040-Zero · R06-017） |
| [r06-rp2040-api-018.md](./r06-rp2040-api-018.md) | API 对照 | rp2040 | 时钟树与定时源：时钟树初始化顺序与回读 | RP2040 API 对照速查表：时钟树初始化顺序与回读（XIAO RP2040 · R06-018） |
| [r06-rp2040-porting-001.md](./r06-rp2040-porting-001.md) | 移植/验证 | rp2040 | 看门狗与复位安全：外部看门狗监控芯片 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外部看门狗监控芯片（nRF52 → RP2040 · R06-001） |
| [r06-rp2040-porting-002.md](./r06-rp2040-porting-002.md) | 移植/验证 | rp2040 | 调度与实时性：事件驱动任务拆分 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——事件驱动任务拆分（STM32F4 → RP2040 · R06-002） |
| [r06-rp2040-porting-003.md](./r06-rp2040-porting-003.md) | 移植/验证 | rp2040 | RTOS 内核与并发：空闲任务与空闲钩子 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——空闲任务与空闲钩子（RP2350 → RP2040 · R06-003） |
| [r06-rp2040-porting-004.md](./r06-rp2040-porting-004.md) | 移植/验证 | rp2040 | 中断优先级与响应：软件中断与 PendSV/SVC | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——软件中断与 PendSV/SVC（RP2350 → RP2040 · R06-004） |
| [r06-rp2040-porting-005.md](./r06-rp2040-porting-005.md) | 移植/验证 | rp2040 | 时钟树与定时源：双核时钟域与门控 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——双核时钟域与门控（nRF52 → RP2040 · R06-005） |
| [r06-rp2040-porting-006.md](./r06-rp2040-porting-006.md) | 移植/验证 | rp2040 | 看门狗与复位安全：看门狗状态查询与复位原因 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——看门狗状态查询与复位原因（STM32F4 → RP2040 · R06-006） |
| [r06-rp2040-porting-007.md](./r06-rp2040-porting-007.md) | 移植/验证 | rp2040 | 调度与实时性：任务绑核与中断亲和 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——任务绑核与中断亲和（RP2350 → RP2040 · R06-007） |
| [r06-rp2040-porting-008.md](./r06-rp2040-porting-008.md) | 移植/验证 | rp2040 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——FreeRTOS 队列与信号量对照（STM32F4 → RP2040 · R06-008） |
| [r06-rp2040-porting-009.md](./r06-rp2040-porting-009.md) | 移植/验证 | rp2040 | 中断优先级与响应：中断优先级反转与屏蔽 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——中断优先级反转与屏蔽（nRF52 → RP2040 · R06-009） |
| [r06-rp2040-porting-010.md](./r06-rp2040-porting-010.md) | 移植/验证 | rp2040 | 时钟树与定时源：RTC 日历与闹钟唤醒 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——RTC 日历与闹钟唤醒（nRF52 → RP2040 · R06-010） |
| [r06-rp2040-porting-011.md](./r06-rp2040-porting-011.md) | 移植/验证 | rp2040 | 看门狗与复位安全：WATCHDOG 控制/重载寄存器 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——WATCHDOG 控制/重载寄存器（STM32F4 → RP2040 · R06-011） |
| [r06-rp2040-porting-012.md](./r06-rp2040-porting-012.md) | 移植/验证 | rp2040 | 调度与实时性：栈水位与任务栈规划 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——栈水位与任务栈规划（nRF52 → RP2040 · R06-012） |
| [r06-rp2040-rp2350-cross-pinout-001.md](./r06-rp2040-rp2350-cross-pinout-001.md) | 引脚映射 | rp2040-rp2350-cross | 看门狗与复位安全：低优先级任务喂狗风险 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：低优先级任务喂狗风险（RP2040 ↔ RP2350 · R06-001） |
| [r06-rp2040-rp2350-cross-pinout-002.md](./r06-rp2040-rp2350-cross-pinout-002.md) | 引脚映射 | rp2040-rp2350-cross | 调度与实时性：协同式调度与状态机 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：协同式调度与状态机（RP2040 ↔ RP2350 · R06-002） |
| [r06-rp2040-rp2350-cross-pinout-003.md](./r06-rp2040-rp2350-cross-pinout-003.md) | 引脚映射 | rp2040-rp2350-cross | RTOS 内核与并发：软件定时器与定时器服务任务 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：软件定时器与定时器服务任务（RP2040 ↔ RP2350 · R06-003） |
| [r06-rp2040-rp2350-cross-pinout-004.md](./r06-rp2040-rp2350-cross-pinout-004.md) | 引脚映射 | rp2040-rp2350-cross | 中断优先级与响应：RTOS 中断优先级上限 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：RTOS 中断优先级上限（RP2040 ↔ RP2350 · R06-004） |
| [r06-rp2040-rp2350-cross-pinout-005.md](./r06-rp2040-rp2350-cross-pinout-005.md) | 引脚映射 | rp2040-rp2350-cross | 时钟树与定时源：低功耗模式时钟切换 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：低功耗模式时钟切换（RP2040 ↔ RP2350 · R06-005） |
| [r06-rp2040-rp2350-cross-pinout-006.md](./r06-rp2040-rp2350-cross-pinout-006.md) | 引脚映射 | rp2040-rp2350-cross | 看门狗与复位安全：运行时看门狗托管 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：运行时看门狗托管（RP2040 ↔ RP2350 · R06-006） |
| [r06-rp2040-rp2350-cross-pinout-007.md](./r06-rp2040-rp2350-cross-pinout-007.md) | 引脚映射 | rp2040-rp2350-cross | 调度与实时性：截止时间调度与可调度性分析 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：截止时间调度与可调度性分析（RP2040 ↔ RP2350 · R06-007） |
| [r06-rp2040-rp2350-cross-pinout-008.md](./r06-rp2040-rp2350-cross-pinout-008.md) | 引脚映射 | rp2040-rp2350-cross | RTOS 内核与并发：ISR 到任务的延迟处理 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：ISR 到任务的延迟处理（RP2040 ↔ RP2350 · R06-008） |
| [r06-rp2040-rp2350-cross-pinout-009.md](./r06-rp2040-rp2350-cross-pinout-009.md) | 引脚映射 | rp2040-rp2350-cross | 中断优先级与响应：看门狗与唤醒中断 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：看门狗与唤醒中断（RP2040 ↔ RP2350 · R06-009） |
| [r06-rp2040-rp2350-cross-periph-001.md](./r06-rp2040-rp2350-cross-periph-001.md) | 外设/寄存器 | rp2040-rp2350-cross | 调度与实时性：上下文切换时间测量 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：上下文切换时间测量（RP2040 ↔ RP2350 · R06-001） |
| [r06-rp2040-rp2350-cross-periph-002.md](./r06-rp2040-rp2350-cross-periph-002.md) | 外设/寄存器 | rp2040-rp2350-cross | RTOS 内核与并发：递归互斥量与临界区 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：递归互斥量与临界区（RP2040 ↔ RP2350 · R06-002） |
| [r06-rp2040-rp2350-cross-periph-003.md](./r06-rp2040-rp2350-cross-periph-003.md) | 外设/寄存器 | rp2040-rp2350-cross | 中断优先级与响应：GPIO 中断去抖与清除 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：GPIO 中断去抖与清除（RP2040 ↔ RP2350 · R06-003） |
| [r06-rp2040-rp2350-cross-periph-004.md](./r06-rp2040-rp2350-cross-periph-004.md) | 外设/寄存器 | rp2040-rp2350-cross | 时钟树与定时源：低功耗定时器时钟源 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：低功耗定时器时钟源（RP2040 ↔ RP2350 · R06-004） |
| [r06-rp2040-rp2350-cross-periph-005.md](./r06-rp2040-rp2350-cross-periph-005.md) | 外设/寄存器 | rp2040-rp2350-cross | 看门狗与复位安全：外部看门狗监控芯片 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：外部看门狗监控芯片（RP2040 ↔ RP2350 · R06-005） |
| [r06-rp2040-rp2350-cross-periph-006.md](./r06-rp2040-rp2350-cross-periph-006.md) | 外设/寄存器 | rp2040-rp2350-cross | 调度与实时性：事件驱动任务拆分 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：事件驱动任务拆分（RP2040 ↔ RP2350 · R06-006） |
| [r06-rp2040-rp2350-cross-periph-007.md](./r06-rp2040-rp2350-cross-periph-007.md) | 外设/寄存器 | rp2040-rp2350-cross | RTOS 内核与并发：空闲任务与空闲钩子 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：空闲任务与空闲钩子（RP2040 ↔ RP2350 · R06-007） |
| [r06-rp2040-rp2350-cross-wiring-001.md](./r06-rp2040-rp2350-cross-wiring-001.md) | 模块接线 | rp2040-rp2350-cross | 中断优先级与响应：中断控制器优先级与抢占 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：中断控制器优先级与抢占（RP2040 ↔ RP2350 · R06-001） |
| [r06-rp2040-rp2350-cross-wiring-002.md](./r06-rp2040-rp2350-cross-wiring-002.md) | 模块接线 | rp2040-rp2350-cross | 时钟树与定时源：PLL 倍频与分频配置 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：PLL 倍频与分频配置（RP2040 ↔ RP2350 · R06-002） |
| [r06-rp2040-rp2350-cross-wiring-003.md](./r06-rp2040-rp2350-cross-wiring-003.md) | 模块接线 | rp2040-rp2350-cross | 看门狗与复位安全：软件任务看门狗与喂狗策略 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：软件任务看门狗与喂狗策略（RP2040 ↔ RP2350 · R06-003） |
| [r06-rp2040-rp2350-cross-wiring-004.md](./r06-rp2040-rp2350-cross-wiring-004.md) | 模块接线 | rp2040-rp2350-cross | 调度与实时性：最早截止优先 EDF | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：最早截止优先 EDF（RP2040 ↔ RP2350 · R06-004） |
| [r06-rp2040-rp2350-cross-wiring-005.md](./r06-rp2040-rp2350-cross-wiring-005.md) | 模块接线 | rp2040-rp2350-cross | RTOS 内核与并发：二值信号量与计数信号量 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：二值信号量与计数信号量（RP2040 ↔ RP2350 · R06-005） |
| [r06-rp2040-rp2350-cross-toolchain-001.md](./r06-rp2040-rp2350-cross-toolchain-001.md) | 工具链命令 | rp2040-rp2350-cross | 时钟树与定时源：多速内部时钟源（按型号） | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：多速内部时钟源（按型号）（RP2040 ↔ RP2350 · R06-001） |
| [r06-rp2040-rp2350-cross-toolchain-002.md](./r06-rp2040-rp2350-cross-toolchain-002.md) | 工具链命令 | rp2040-rp2350-cross | 看门狗与复位安全：看门狗预警与早期唤醒中断 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：看门狗预警与早期唤醒中断（RP2040 ↔ RP2350 · R06-002） |
| [r06-rp2040-rp2350-cross-toolchain-003.md](./r06-rp2040-rp2350-cross-toolchain-003.md) | 工具链命令 | rp2040-rp2350-cross | 调度与实时性：任务周期与截止时间 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：任务周期与截止时间（RP2040 ↔ RP2350 · R06-003） |
| [r06-rp2040-rp2350-cross-toolchain-004.md](./r06-rp2040-rp2350-cross-toolchain-004.md) | 工具链命令 | rp2040-rp2350-cross | RTOS 内核与并发：任务通知替代队列 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：任务通知替代队列（RP2040 ↔ RP2350 · R06-004） |
| [r06-rp2040-rp2350-cross-toolchain-005.md](./r06-rp2040-rp2350-cross-toolchain-005.md) | 工具链命令 | rp2040-rp2350-cross | 中断优先级与响应：中断标志清除与重复进入 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：中断标志清除与重复进入（RP2040 ↔ RP2350 · R06-005） |
| [r06-rp2040-rp2350-cross-toolchain-006.md](./r06-rp2040-rp2350-cross-toolchain-006.md) | 工具链命令 | rp2040-rp2350-cross | 时钟树与定时源：定时器预分频与计数周期 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：定时器预分频与计数周期（RP2040 ↔ RP2350 · R06-006） |
| [r06-rp2040-rp2350-cross-error-001.md](./r06-rp2040-rp2350-cross-error-001.md) | 错误码 | rp2040-rp2350-cross | 中断优先级与响应：向量表重定位与 Bootloader | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：向量表重定位与 Bootloader（RP2040 ↔ RP2350 · R06-001） |
| [r06-rp2040-rp2350-cross-error-002.md](./r06-rp2040-rp2350-cross-error-002.md) | 错误码 | rp2040-rp2350-cross | 时钟树与定时源：时钟失效检测与安全切换 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：时钟失效检测与安全切换（RP2040 ↔ RP2350 · R06-002） |
| [r06-rp2040-rp2350-cross-error-003.md](./r06-rp2040-rp2350-cross-error-003.md) | 错误码 | rp2040-rp2350-cross | 看门狗与复位安全：看门狗与调试冻结 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：看门狗与调试冻结（RP2040 ↔ RP2350 · R06-003） |
| [r06-rp2040-rp2350-cross-error-004.md](./r06-rp2040-rp2350-cross-error-004.md) | 错误码 | rp2040-rp2350-cross | 调度与实时性：抖动测量与周期抖动 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：抖动测量与周期抖动（RP2040 ↔ RP2350 · R06-004） |
| [r06-rp2040-rp2350-cross-error-005.md](./r06-rp2040-rp2350-cross-error-005.md) | 错误码 | rp2040-rp2350-cross | RTOS 内核与并发：流缓冲区与消息缓冲区 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：流缓冲区与消息缓冲区（RP2040 ↔ RP2350 · R06-005） |
| [r06-rp2040-rp2350-cross-api-001.md](./r06-rp2040-rp2350-cross-api-001.md) | API 对照 | rp2040-rp2350-cross | 时钟树与定时源：外部 32.768 kHz 晶振 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：外部 32.768 kHz 晶振（RP2040 ↔ RP2350 · R06-001） |
| [r06-rp2040-rp2350-cross-api-002.md](./r06-rp2040-rp2350-cross-api-002.md) | API 对照 | rp2040-rp2350-cross | 看门狗与复位安全：看门狗与 Bootloader 交接 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：看门狗与 Bootloader 交接（RP2040 ↔ RP2350 · R06-002） |
| [r06-rp2040-rp2350-cross-api-003.md](./r06-rp2040-rp2350-cross-api-003.md) | API 对照 | rp2040-rp2350-cross | 调度与实时性：优先级天花板协议 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：优先级天花板协议（RP2040 ↔ RP2350 · R06-003） |
| [r06-rp2040-rp2350-cross-api-004.md](./r06-rp2040-rp2350-cross-api-004.md) | API 对照 | rp2040-rp2350-cross | RTOS 内核与并发：RTOS 中断安全 API 规则 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：RTOS 中断安全 API 规则（RP2040 ↔ RP2350 · R06-004） |
| [r06-rp2040-rp2350-cross-api-005.md](./r06-rp2040-rp2350-cross-api-005.md) | API 对照 | rp2040-rp2350-cross | 中断优先级与响应：中断控制器优先级与抢占 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：中断控制器优先级与抢占（RP2040 ↔ RP2350 · R06-005） |
| [r06-rp2040-rp2350-cross-porting-001.md](./r06-rp2040-rp2350-cross-porting-001.md) | 移植/验证 | rp2040-rp2350-cross | 中断优先级与响应：中断优先级与任务唤醒分发 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——中断优先级与任务唤醒分发（R06-001） |
| [r06-rp2040-rp2350-cross-porting-002.md](./r06-rp2040-rp2350-cross-porting-002.md) | 移植/验证 | rp2040-rp2350-cross | 时钟树与定时源：时钟门控与外设使能 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——时钟门控与外设使能（R06-002） |
| [r06-rp2040-rp2350-cross-porting-003.md](./r06-rp2040-rp2350-cross-porting-003.md) | 移植/验证 | rp2040-rp2350-cross | 看门狗与复位安全：看门狗超时与睡眠唤醒 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——看门狗超时与睡眠唤醒（R06-003） |
| [r06-rp2350-pinout-001.md](./r06-rp2350-pinout-001.md) | 引脚映射 | rp2350 | 时钟树与定时源：双核时钟域与门控 | RP2350 引脚映射速查表：双核时钟域与门控（Raspberry Pi Pico 2 · R06-001） |
| [r06-rp2350-pinout-002.md](./r06-rp2350-pinout-002.md) | 引脚映射 | rp2350 | 看门狗与复位安全：看门狗状态查询与复位原因 | RP2350 引脚映射速查表：看门狗状态查询与复位原因（Raspberry Pi Pico 2 W · R06-002） |
| [r06-rp2350-pinout-003.md](./r06-rp2350-pinout-003.md) | 引脚映射 | rp2350 | 调度与实时性：任务绑核与中断亲和 | RP2350 引脚映射速查表：任务绑核与中断亲和（RP2350-Zero · R06-003） |
| [r06-rp2350-pinout-004.md](./r06-rp2350-pinout-004.md) | 引脚映射 | rp2350 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | RP2350 引脚映射速查表：FreeRTOS 队列与信号量对照（Adafruit Feather RP2350 · R06-004） |
| [r06-rp2350-pinout-005.md](./r06-rp2350-pinout-005.md) | 引脚映射 | rp2350 | 中断优先级与响应：中断优先级反转与屏蔽 | RP2350 引脚映射速查表：中断优先级反转与屏蔽（Pimoroni Pico Plus 2 · R06-005） |
| [r06-rp2350-pinout-006.md](./r06-rp2350-pinout-006.md) | 引脚映射 | rp2350 | 时钟树与定时源：RTC 日历与闹钟唤醒 | RP2350 引脚映射速查表：RTC 日历与闹钟唤醒（Raspberry Pi Pico 2 · R06-006） |
| [r06-rp2350-pinout-007.md](./r06-rp2350-pinout-007.md) | 引脚映射 | rp2350 | 看门狗与复位安全：WATCHDOG 控制/重载寄存器 | RP2350 引脚映射速查表：WATCHDOG 控制/重载寄存器（Raspberry Pi Pico 2 W · R06-007） |
| [r06-rp2350-pinout-008.md](./r06-rp2350-pinout-008.md) | 引脚映射 | rp2350 | 调度与实时性：栈水位与任务栈规划 | RP2350 引脚映射速查表：栈水位与任务栈规划（RP2350-Zero · R06-008） |
| [r06-rp2350-pinout-009.md](./r06-rp2350-pinout-009.md) | 引脚映射 | rp2350 | RTOS 内核与并发：RTOS 任务看门狗集成 | RP2350 引脚映射速查表：RTOS 任务看门狗集成（Adafruit Feather RP2350 · R06-009） |
| [r06-rp2350-pinout-010.md](./r06-rp2350-pinout-010.md) | 引脚映射 | rp2350 | 中断优先级与响应：按键中断与任务通知 | RP2350 引脚映射速查表：按键中断与任务通知（Pimoroni Pico Plus 2 · R06-010） |
| [r06-rp2350-pinout-011.md](./r06-rp2350-pinout-011.md) | 引脚映射 | rp2350 | 时钟树与定时源：时钟故障与复位标志 | RP2350 引脚映射速查表：时钟故障与复位标志（Raspberry Pi Pico 2 · R06-011） |
| [r06-rp2350-pinout-012.md](./r06-rp2350-pinout-012.md) | 引脚映射 | rp2350 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | RP2350 引脚映射速查表：独立看门狗 IWDG 超时计算（Raspberry Pi Pico 2 W · R06-012） |
| [r06-rp2350-pinout-013.md](./r06-rp2350-pinout-013.md) | 引脚映射 | rp2350 | 调度与实时性：优先级调度与就绪队列 | RP2350 引脚映射速查表：优先级调度与就绪队列（RP2350-Zero · R06-013） |
| [r06-rp2350-periph-001.md](./r06-rp2350-periph-001.md) | 外设/寄存器 | rp2350 | 时钟树与定时源：RTC 日历与闹钟唤醒 | RP2350 外设/寄存器速查表：RTC 日历与闹钟唤醒（Raspberry Pi Pico 2 W · R06-001） |
| [r06-rp2350-periph-002.md](./r06-rp2350-periph-002.md) | 外设/寄存器 | rp2350 | 看门狗与复位安全：WATCHDOG 控制/重载寄存器 | RP2350 外设/寄存器速查表：WATCHDOG 控制/重载寄存器（RP2350-Zero · R06-002） |
| [r06-rp2350-periph-003.md](./r06-rp2350-periph-003.md) | 外设/寄存器 | rp2350 | 调度与实时性：栈水位与任务栈规划 | RP2350 外设/寄存器速查表：栈水位与任务栈规划（Adafruit Feather RP2350 · R06-003） |
| [r06-rp2350-periph-004.md](./r06-rp2350-periph-004.md) | 外设/寄存器 | rp2350 | RTOS 内核与并发：RTOS 任务看门狗集成 | RP2350 外设/寄存器速查表：RTOS 任务看门狗集成（Pimoroni Pico Plus 2 · R06-004） |
| [r06-rp2350-periph-005.md](./r06-rp2350-periph-005.md) | 外设/寄存器 | rp2350 | 中断优先级与响应：按键中断与任务通知 | RP2350 外设/寄存器速查表：按键中断与任务通知（Raspberry Pi Pico 2 · R06-005） |
| [r06-rp2350-periph-006.md](./r06-rp2350-periph-006.md) | 外设/寄存器 | rp2350 | 时钟树与定时源：时钟故障与复位标志 | RP2350 外设/寄存器速查表：时钟故障与复位标志（Raspberry Pi Pico 2 W · R06-006） |
| [r06-rp2350-periph-007.md](./r06-rp2350-periph-007.md) | 外设/寄存器 | rp2350 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | RP2350 外设/寄存器速查表：独立看门狗 IWDG 超时计算（RP2350-Zero · R06-007） |
| [r06-rp2350-periph-008.md](./r06-rp2350-periph-008.md) | 外设/寄存器 | rp2350 | 调度与实时性：优先级调度与就绪队列 | RP2350 外设/寄存器速查表：优先级调度与就绪队列（Adafruit Feather RP2350 · R06-008） |
| [r06-rp2350-periph-009.md](./r06-rp2350-periph-009.md) | 外设/寄存器 | rp2350 | RTOS 内核与并发：任务栈大小与高水位线 | RP2350 外设/寄存器速查表：任务栈大小与高水位线（Pimoroni Pico Plus 2 · R06-009） |
| [r06-rp2350-periph-010.md](./r06-rp2350-periph-010.md) | 外设/寄存器 | rp2350 | 中断优先级与响应：中断嵌套与优先级屏蔽 | RP2350 外设/寄存器速查表：中断嵌套与优先级屏蔽（Raspberry Pi Pico 2 · R06-010） |
| [r06-rp2350-periph-011.md](./r06-rp2350-periph-011.md) | 外设/寄存器 | rp2350 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | RP2350 外设/寄存器速查表：RTC 时钟源 LSE 与 LSI 校准（Raspberry Pi Pico 2 W · R06-011） |
| [r06-rp2350-wiring-001.md](./r06-rp2350-wiring-001.md) | 模块接线 | rp2350 | 时钟树与定时源：MSI 多速内部时钟 | RP2350 模块接线速查表：MSI 多速内部时钟（RP2350-Zero · R06-001） |
| [r06-rp2350-wiring-002.md](./r06-rp2350-wiring-002.md) | 模块接线 | rp2350 | 看门狗与复位安全：早期唤醒中断 EWI | RP2350 模块接线速查表：早期唤醒中断 EWI（Adafruit Feather RP2350 · R06-002） |
| [r06-rp2350-wiring-003.md](./r06-rp2350-wiring-003.md) | 模块接线 | rp2350 | 调度与实时性：任务周期与截止时间 | RP2350 模块接线速查表：任务周期与截止时间（Pimoroni Pico Plus 2 · R06-003） |
| [r06-rp2350-wiring-004.md](./r06-rp2350-wiring-004.md) | 模块接线 | rp2350 | RTOS 内核与并发：任务通知替代队列 | RP2350 模块接线速查表：任务通知替代队列（Raspberry Pi Pico 2 · R06-004） |
| [r06-rp2350-wiring-005.md](./r06-rp2350-wiring-005.md) | 模块接线 | rp2350 | 中断优先级与响应：中断标志清除与重复进入 | RP2350 模块接线速查表：中断标志清除与重复进入（Raspberry Pi Pico 2 W · R06-005） |
| [r06-rp2350-wiring-006.md](./r06-rp2350-wiring-006.md) | 模块接线 | rp2350 | 时钟树与定时源：定时器预分频与计数周期 | RP2350 模块接线速查表：定时器预分频与计数周期（RP2350-Zero · R06-006） |
| [r06-rp2350-wiring-007.md](./r06-rp2350-wiring-007.md) | 模块接线 | rp2350 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | RP2350 模块接线速查表：看门狗在 Tickless 下的处理（Adafruit Feather RP2350 · R06-007） |
| [r06-rp2350-toolchain-001.md](./r06-rp2350-toolchain-001.md) | 工具链命令 | rp2350 | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | RP2350 工具链命令速查表：RTOS 启动顺序与调度器启动（Adafruit Feather RP2350 · R06-001） |
| [r06-rp2350-toolchain-002.md](./r06-rp2350-toolchain-002.md) | 工具链命令 | rp2350 | 中断优先级与响应：串口接收中断与环形缓冲 | RP2350 工具链命令速查表：串口接收中断与环形缓冲（Pimoroni Pico Plus 2 · R06-002） |
| [r06-rp2350-toolchain-003.md](./r06-rp2350-toolchain-003.md) | 工具链命令 | rp2350 | 时钟树与定时源：内部 RC 时钟校准 | RP2350 工具链命令速查表：内部 RC 时钟校准（Raspberry Pi Pico 2 · R06-003） |
| [r06-rp2350-toolchain-004.md](./r06-rp2350-toolchain-004.md) | 工具链命令 | rp2350 | 看门狗与复位安全：看门狗复位后的状态恢复 | RP2350 工具链命令速查表：看门狗复位后的状态恢复（Raspberry Pi Pico 2 W · R06-004） |
| [r06-rp2350-toolchain-005.md](./r06-rp2350-toolchain-005.md) | 工具链命令 | rp2350 | 调度与实时性：调度追踪与运行统计 | RP2350 工具链命令速查表：调度追踪与运行统计（RP2350-Zero · R06-005） |
| [r06-rp2350-toolchain-006.md](./r06-rp2350-toolchain-006.md) | 工具链命令 | rp2350 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | RP2350 工具链命令速查表：FreeRTOS 任务创建与优先级（Adafruit Feather RP2350 · R06-006） |
| [r06-rp2350-toolchain-007.md](./r06-rp2350-toolchain-007.md) | 工具链命令 | rp2350 | 中断优先级与响应：抢占优先级与子优先级 | RP2350 工具链命令速查表：抢占优先级与子优先级（Pimoroni Pico Plus 2 · R06-007） |
| [r06-rp2350-toolchain-008.md](./r06-rp2350-toolchain-008.md) | 工具链命令 | rp2350 | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | RP2350 工具链命令速查表：AHB 与 APB 分频及定时器时钟（Raspberry Pi Pico 2 · R06-008） |
| [r06-rp2350-toolchain-009.md](./r06-rp2350-toolchain-009.md) | 工具链命令 | rp2350 | 看门狗与复位安全：中断看门狗 IWDT | RP2350 工具链命令速查表：中断看门狗 IWDT（Raspberry Pi Pico 2 W · R06-009） |
| [r06-rp2350-toolchain-010.md](./r06-rp2350-toolchain-010.md) | 工具链命令 | rp2350 | 调度与实时性：优先级反转与继承 | RP2350 工具链命令速查表：优先级反转与继承（RP2350-Zero · R06-010） |
| [r06-rp2350-error-001.md](./r06-rp2350-error-001.md) | 错误码 | rp2350 | 调度与实时性：任务周期与截止时间 | RP2350 错误码速查表：任务周期与截止时间（Pimoroni Pico Plus 2 · R06-001） |
| [r06-rp2350-error-002.md](./r06-rp2350-error-002.md) | 错误码 | rp2350 | RTOS 内核与并发：任务通知替代队列 | RP2350 错误码速查表：任务通知替代队列（Raspberry Pi Pico 2 · R06-002） |
| [r06-rp2350-error-003.md](./r06-rp2350-error-003.md) | 错误码 | rp2350 | 中断优先级与响应：中断标志清除与重复进入 | RP2350 错误码速查表：中断标志清除与重复进入（Raspberry Pi Pico 2 W · R06-003） |
| [r06-rp2350-error-004.md](./r06-rp2350-error-004.md) | 错误码 | rp2350 | 时钟树与定时源：定时器预分频与计数周期 | RP2350 错误码速查表：定时器预分频与计数周期（RP2350-Zero · R06-004） |
| [r06-rp2350-error-005.md](./r06-rp2350-error-005.md) | 错误码 | rp2350 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | RP2350 错误码速查表：看门狗在 Tickless 下的处理（Adafruit Feather RP2350 · R06-005） |
| [r06-rp2350-error-006.md](./r06-rp2350-error-006.md) | 错误码 | rp2350 | 调度与实时性：双核负载均衡与任务绑核 | RP2350 错误码速查表：双核负载均衡与任务绑核（Pimoroni Pico Plus 2 · R06-006） |
| [r06-rp2350-error-007.md](./r06-rp2350-error-007.md) | 错误码 | rp2350 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | RP2350 错误码速查表：RTOS 堆方案 heap_1 至 heap_5（Raspberry Pi Pico 2 · R06-007） |
| [r06-rp2350-api-001.md](./r06-rp2350-api-001.md) | API 对照 | rp2350 | RTOS 内核与并发：事件组与多任务同步 | RP2350 API 对照速查表：事件组与多任务同步（Raspberry Pi Pico 2 · R06-001） |
| [r06-rp2350-api-002.md](./r06-rp2350-api-002.md) | API 对照 | rp2350 | 中断优先级与响应：定时器更新与比较中断 | RP2350 API 对照速查表：定时器更新与比较中断（Raspberry Pi Pico 2 W · R06-002） |
| [r06-rp2350-api-003.md](./r06-rp2350-api-003.md) | API 对照 | rp2350 | 时钟树与定时源：看门狗时钟 LSI 偏差 | RP2350 API 对照速查表：看门狗时钟 LSI 偏差（RP2350-Zero · R06-003） |
| [r06-rp2350-api-004.md](./r06-rp2350-api-004.md) | API 对照 | rp2350 | 看门狗与复位安全：看门狗超时与 LSI 公差 | RP2350 API 对照速查表：看门狗超时与 LSI 公差（Adafruit Feather RP2350 · R06-004） |
| [r06-rp2350-api-005.md](./r06-rp2350-api-005.md) | API 对照 | rp2350 | 调度与实时性：看门狗与调度健康监控 | RP2350 API 对照速查表：看门狗与调度健康监控（Pimoroni Pico Plus 2 · R06-005） |
| [r06-rp2350-api-006.md](./r06-rp2350-api-006.md) | API 对照 | rp2350 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | RP2350 API 对照速查表：Tickless Idle 低功耗节拍（Raspberry Pi Pico 2 · R06-006） |
| [r06-rp2350-api-007.md](./r06-rp2350-api-007.md) | API 对照 | rp2350 | 中断优先级与响应：中断亲和性与多核分发 | RP2350 API 对照速查表：中断亲和性与多核分发（Raspberry Pi Pico 2 W · R06-007） |
| [r06-rp2350-porting-001.md](./r06-rp2350-porting-001.md) | 移植/验证 | rp2350 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——任务看门狗 TWDT 与喂狗（ESP32-S3 → RP2350 · R06-001） |
| [r06-rp2350-porting-002.md](./r06-rp2350-porting-002.md) | 移植/验证 | rp2350 | 调度与实时性：最早截止优先 EDF | RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——最早截止优先 EDF（RP2040 → RP2350 · R06-002） |
| [r06-rp2350-porting-003.md](./r06-rp2350-porting-003.md) | 移植/验证 | rp2350 | RTOS 内核与并发：二值信号量与计数信号量 | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——二值信号量与计数信号量（nRF52 → RP2350 · R06-003） |
| [r06-rp2350-porting-004.md](./r06-rp2350-porting-004.md) | 移植/验证 | rp2350 | 中断优先级与响应：向量表重定位与 Bootloader | RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——向量表重定位与 Bootloader（RP2040 → RP2350 · R06-004） |
| [r06-rp2350-porting-005.md](./r06-rp2350-porting-005.md) | 移植/验证 | rp2350 | 时钟树与定时源：时钟安全系统 CSS | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——时钟安全系统 CSS（STM32F4 → RP2350 · R06-005） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 250 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 3 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 50 |
| EEPROM/NVS 配置存储（`eeprom`） | 50 |
| OTA/DFU/IAP 固件升级（`ota`） | 52 |
| 分区表与启动布局（`partition`） | 50 |
| 文件系统与掉电一致性（`filesystem`） | 48 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rp2040 | 150 | 引脚映射 33、外设/寄存器 27、模块接线 18、工具链命令 24、错误码 18、API 对照 18、移植/验证 12 |
| rp2350 | 60 | 引脚映射 13、外设/寄存器 11、模块接线 7、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| rp2040-rp2350-cross | 40 | 引脚映射 9、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-rp2040-pinout-001.md](./r07-rp2040-pinout-001.md) | 引脚映射 | rp2040 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | RP2040 引脚映射速查表：SPI NOR 读 JEDEC ID（Raspberry Pi Pico · R07-001） |
| [r07-rp2040-pinout-002.md](./r07-rp2040-pinout-002.md) | 引脚映射 | rp2040 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | RP2040 引脚映射速查表：AT24C 页写与写周期（Raspberry Pi Pico W · R07-002） |
| [r07-rp2040-pinout-003.md](./r07-rp2040-pinout-003.md) | 引脚映射 | rp2040 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | RP2040 引脚映射速查表：A/B 双分区 OTA（Pico WH · R07-003） |
| [r07-rp2040-pinout-004.md](./r07-rp2040-pinout-004.md) | 引脚映射 | rp2040 | 分区表与启动布局：XIP 0x10000000 与 boot2 偏移 | RP2040 引脚映射速查表：XIP 0x10000000 与 boot2 偏移（RP2040-Zero · R07-004） |
| [r07-rp2040-pinout-005.md](./r07-rp2040-pinout-005.md) | 引脚映射 | rp2040 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | RP2040 引脚映射速查表：LittleFS 挂载与恢复（XIAO RP2040 · R07-005） |
| [r07-rp2040-pinout-006.md](./r07-rp2040-pinout-006.md) | 引脚映射 | rp2040 | Flash 读写与擦除：QSPI 四线模式与模式位 | RP2040 引脚映射速查表：QSPI 四线模式与模式位（Adafruit Feather RP2040 · R07-006） |
| [r07-rp2040-pinout-007.md](./r07-rp2040-pinout-007.md) | 引脚映射 | rp2040 | EEPROM/NVS 配置存储：ACK 轮询与超时 | RP2040 引脚映射速查表：ACK 轮询与超时（Raspberry Pi Pico · R07-007） |
| [r07-rp2040-pinout-008.md](./r07-rp2040-pinout-008.md) | 引脚映射 | rp2040 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | RP2040 引脚映射速查表：OTA 回滚与确认标志（Raspberry Pi Pico W · R07-008） |
| [r07-rp2040-pinout-009.md](./r07-rp2040-pinout-009.md) | 引脚映射 | rp2040 | 分区表与启动布局：boot2/应用/数据分区 | RP2040 引脚映射速查表：boot2/应用/数据分区（Pico WH · R07-009） |
| [r07-rp2040-pinout-010.md](./r07-rp2040-pinout-010.md) | 引脚映射 | rp2040 | 文件系统与掉电一致性：SPIFFS 与 LittleFS 选型 | RP2040 引脚映射速查表：SPIFFS 与 LittleFS 选型（RP2040-Zero · R07-010） |
| [r07-rp2040-pinout-011.md](./r07-rp2040-pinout-011.md) | 引脚映射 | rp2040 | Flash 读写与擦除：擦除粒度与页编程 | RP2040 引脚映射速查表：擦除粒度与页编程（XIAO RP2040 · R07-011） |
| [r07-rp2040-pinout-012.md](./r07-rp2040-pinout-012.md) | 引脚映射 | rp2040 | EEPROM/NVS 配置存储：WP 写保护引脚 | RP2040 引脚映射速查表：WP 写保护引脚（Adafruit Feather RP2040 · R07-012） |
| [r07-rp2040-pinout-013.md](./r07-rp2040-pinout-013.md) | 引脚映射 | rp2040 | OTA/DFU/IAP 固件升级：固件签名验证 | RP2040 引脚映射速查表：固件签名验证（Raspberry Pi Pico · R07-013） |
| [r07-rp2040-pinout-014.md](./r07-rp2040-pinout-014.md) | 引脚映射 | rp2040 | 分区表与启动布局：数据分区与配置区 | RP2040 引脚映射速查表：数据分区与配置区（Raspberry Pi Pico W · R07-014） |
| [r07-rp2040-pinout-015.md](./r07-rp2040-pinout-015.md) | 引脚映射 | rp2040 | 文件系统与掉电一致性：FATFS 长文件名配置 | RP2040 引脚映射速查表：FATFS 长文件名配置（Pico WH · R07-015） |
| [r07-rp2040-pinout-016.md](./r07-rp2040-pinout-016.md) | 引脚映射 | rp2040 | Flash 读写与擦除：写保护与状态寄存器 | RP2040 引脚映射速查表：写保护与状态寄存器（RP2040-Zero · R07-016） |
| [r07-rp2040-pinout-017.md](./r07-rp2040-pinout-017.md) | 引脚映射 | rp2040 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | RP2040 引脚映射速查表：I2C 地址偏移与 A2-A0（XIAO RP2040 · R07-017） |
| [r07-rp2040-pinout-018.md](./r07-rp2040-pinout-018.md) | 引脚映射 | rp2040 | OTA/DFU/IAP 固件升级：USB DFU 升级 | RP2040 引脚映射速查表：USB DFU 升级（Adafruit Feather RP2040 · R07-018） |
| [r07-rp2040-pinout-019.md](./r07-rp2040-pinout-019.md) | 引脚映射 | rp2040 | 分区表与启动布局：A/B 启动槽与标志 | RP2040 引脚映射速查表：A/B 启动槽与标志（Raspberry Pi Pico · R07-019） |
| [r07-rp2040-pinout-020.md](./r07-rp2040-pinout-020.md) | 引脚映射 | rp2040 | 文件系统与掉电一致性：只读资源与数据区 | RP2040 引脚映射速查表：只读资源与数据区（Raspberry Pi Pico W · R07-020） |
| [r07-rp2040-pinout-021.md](./r07-rp2040-pinout-021.md) | 引脚映射 | rp2040 | Flash 读写与擦除：XIP 与内存映射 | RP2040 引脚映射速查表：XIP 与内存映射（Pico WH · R07-021） |
| [r07-rp2040-pinout-022.md](./r07-rp2040-pinout-022.md) | 引脚映射 | rp2040 | EEPROM/NVS 配置存储：Flash 配置区键值 | RP2040 引脚映射速查表：Flash 配置区键值（RP2040-Zero · R07-022） |
| [r07-rp2040-pinout-023.md](./r07-rp2040-pinout-023.md) | 引脚映射 | rp2040 | OTA/DFU/IAP 固件升级：UART IAP 升级 | RP2040 引脚映射速查表：UART IAP 升级（XIAO RP2040 · R07-023） |
| [r07-rp2040-pinout-024.md](./r07-rp2040-pinout-024.md) | 引脚映射 | rp2040 | 分区表与启动布局：A/B 应用分区 | RP2040 引脚映射速查表：A/B 应用分区（Adafruit Feather RP2040 · R07-024） |
| [r07-rp2040-pinout-025.md](./r07-rp2040-pinout-025.md) | 引脚映射 | rp2040 | 文件系统与掉电一致性：坏块管理与掉电一致性 | RP2040 引脚映射速查表：坏块管理与掉电一致性（Raspberry Pi Pico · R07-025） |
| [r07-rp2040-pinout-026.md](./r07-rp2040-pinout-026.md) | 引脚映射 | rp2040 | Flash 读写与擦除：固件签名与 OTP 校验 | RP2040 引脚映射速查表：固件签名与 OTP 校验（Raspberry Pi Pico W · R07-026） |
| [r07-rp2040-pinout-027.md](./r07-rp2040-pinout-027.md) | 引脚映射 | rp2040 | EEPROM/NVS 配置存储：Flash 配置区垃圾回收 | RP2040 引脚映射速查表：Flash 配置区垃圾回收（Pico WH · R07-027） |
| [r07-rp2040-pinout-028.md](./r07-rp2040-pinout-028.md) | 引脚映射 | rp2040 | OTA/DFU/IAP 固件升级：A/B 启动分区 | RP2040 引脚映射速查表：A/B 启动分区（RP2040-Zero · R07-028） |
| [r07-rp2040-pinout-029.md](./r07-rp2040-pinout-029.md) | 引脚映射 | rp2040 | 分区表与启动布局：存储数据分区 | RP2040 引脚映射速查表：存储数据分区（XIAO RP2040 · R07-029） |
| [r07-rp2040-pinout-030.md](./r07-rp2040-pinout-030.md) | 引脚映射 | rp2040 | 文件系统与掉电一致性：fsync 与原子 rename | RP2040 引脚映射速查表：fsync 与原子 rename（Adafruit Feather RP2040 · R07-030） |
| [r07-rp2040-pinout-031.md](./r07-rp2040-pinout-031.md) | 引脚映射 | rp2040 | Flash 读写与擦除：双 Bank 交换与回滚 | RP2040 引脚映射速查表：双 Bank 交换与回滚（Raspberry Pi Pico · R07-031） |
| [r07-rp2040-pinout-032.md](./r07-rp2040-pinout-032.md) | 引脚映射 | rp2040 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | RP2040 引脚映射速查表：配置记录与垃圾回收（Raspberry Pi Pico W · R07-032） |
| [r07-rp2040-pinout-033.md](./r07-rp2040-pinout-033.md) | 引脚映射 | rp2040 | OTA/DFU/IAP 固件升级：UF2 拖拽与 picotool 升级 | RP2040 引脚映射速查表：UF2 拖拽与 picotool 升级（Pico WH · R07-033） |
| [r07-rp2040-periph-001.md](./r07-rp2040-periph-001.md) | 外设/寄存器 | rp2040 | OTA/DFU/IAP 固件升级：USB DFU 升级 | RP2040 外设/寄存器速查表：USB DFU 升级（Raspberry Pi Pico W · R07-001） |
| [r07-rp2040-periph-002.md](./r07-rp2040-periph-002.md) | 外设/寄存器 | rp2040 | 分区表与启动布局：A/B 启动槽与标志 | RP2040 外设/寄存器速查表：A/B 启动槽与标志（Pico WH · R07-002） |
| [r07-rp2040-periph-003.md](./r07-rp2040-periph-003.md) | 外设/寄存器 | rp2040 | 文件系统与掉电一致性：只读资源与数据区 | RP2040 外设/寄存器速查表：只读资源与数据区（RP2040-Zero · R07-003） |
| [r07-rp2040-periph-004.md](./r07-rp2040-periph-004.md) | 外设/寄存器 | rp2040 | Flash 读写与擦除：写保护与状态寄存器 | RP2040 外设/寄存器速查表：写保护与状态寄存器（XIAO RP2040 · R07-004） |
| [r07-rp2040-periph-005.md](./r07-rp2040-periph-005.md) | 外设/寄存器 | rp2040 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | RP2040 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Adafruit Feather RP2040 · R07-005） |
| [r07-rp2040-periph-006.md](./r07-rp2040-periph-006.md) | 外设/寄存器 | rp2040 | OTA/DFU/IAP 固件升级：UART IAP 升级 | RP2040 外设/寄存器速查表：UART IAP 升级（Raspberry Pi Pico · R07-006） |
| [r07-rp2040-periph-007.md](./r07-rp2040-periph-007.md) | 外设/寄存器 | rp2040 | 分区表与启动布局：A/B 应用分区 | RP2040 外设/寄存器速查表：A/B 应用分区（Raspberry Pi Pico W · R07-007） |
| [r07-rp2040-periph-008.md](./r07-rp2040-periph-008.md) | 外设/寄存器 | rp2040 | 文件系统与掉电一致性：坏块管理与掉电一致性 | RP2040 外设/寄存器速查表：坏块管理与掉电一致性（Pico WH · R07-008） |
| [r07-rp2040-periph-009.md](./r07-rp2040-periph-009.md) | 外设/寄存器 | rp2040 | Flash 读写与擦除：XIP 与内存映射 | RP2040 外设/寄存器速查表：XIP 与内存映射（RP2040-Zero · R07-009） |
| [r07-rp2040-periph-010.md](./r07-rp2040-periph-010.md) | 外设/寄存器 | rp2040 | EEPROM/NVS 配置存储：Flash 配置区键值 | RP2040 外设/寄存器速查表：Flash 配置区键值（XIAO RP2040 · R07-010） |
| [r07-rp2040-periph-011.md](./r07-rp2040-periph-011.md) | 外设/寄存器 | rp2040 | OTA/DFU/IAP 固件升级：A/B 启动分区 | RP2040 外设/寄存器速查表：A/B 启动分区（Adafruit Feather RP2040 · R07-011） |
| [r07-rp2040-periph-012.md](./r07-rp2040-periph-012.md) | 外设/寄存器 | rp2040 | 分区表与启动布局：存储数据分区 | RP2040 外设/寄存器速查表：存储数据分区（Raspberry Pi Pico · R07-012） |
| [r07-rp2040-periph-013.md](./r07-rp2040-periph-013.md) | 外设/寄存器 | rp2040 | 文件系统与掉电一致性：fsync 与原子 rename | RP2040 外设/寄存器速查表：fsync 与原子 rename（Raspberry Pi Pico W · R07-013） |
| [r07-rp2040-periph-014.md](./r07-rp2040-periph-014.md) | 外设/寄存器 | rp2040 | Flash 读写与擦除：固件签名与 OTP 校验 | RP2040 外设/寄存器速查表：固件签名与 OTP 校验（Pico WH · R07-014） |
| [r07-rp2040-periph-015.md](./r07-rp2040-periph-015.md) | 外设/寄存器 | rp2040 | EEPROM/NVS 配置存储：Flash 配置区垃圾回收 | RP2040 外设/寄存器速查表：Flash 配置区垃圾回收（RP2040-Zero · R07-015） |
| [r07-rp2040-periph-016.md](./r07-rp2040-periph-016.md) | 外设/寄存器 | rp2040 | OTA/DFU/IAP 固件升级：UF2 拖拽与 picotool 升级 | RP2040 外设/寄存器速查表：UF2 拖拽与 picotool 升级（XIAO RP2040 · R07-016） |
| [r07-rp2040-periph-017.md](./r07-rp2040-periph-017.md) | 外设/寄存器 | rp2040 | 分区表与启动布局：链接脚本与 Flash 偏移 | RP2040 外设/寄存器速查表：链接脚本与 Flash 偏移（Adafruit Feather RP2040 · R07-017） |
| [r07-rp2040-periph-018.md](./r07-rp2040-periph-018.md) | 外设/寄存器 | rp2040 | 文件系统与掉电一致性：临时文件写后替换 | RP2040 外设/寄存器速查表：临时文件写后替换（Raspberry Pi Pico · R07-018） |
| [r07-rp2040-periph-019.md](./r07-rp2040-periph-019.md) | 外设/寄存器 | rp2040 | Flash 读写与擦除：双 Bank 交换与回滚 | RP2040 外设/寄存器速查表：双 Bank 交换与回滚（Raspberry Pi Pico W · R07-019） |
| [r07-rp2040-periph-020.md](./r07-rp2040-periph-020.md) | 外设/寄存器 | rp2040 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | RP2040 外设/寄存器速查表：配置记录与垃圾回收（Pico WH · R07-020） |
| [r07-rp2040-periph-021.md](./r07-rp2040-periph-021.md) | 外设/寄存器 | rp2040 | OTA/DFU/IAP 固件升级：双分区 OTA 与校验 | RP2040 外设/寄存器速查表：双分区 OTA 与校验（RP2040-Zero · R07-021） |
| [r07-rp2040-periph-022.md](./r07-rp2040-periph-022.md) | 外设/寄存器 | rp2040 | 分区表与启动布局：Bootloader 保留区 | RP2040 外设/寄存器速查表：Bootloader 保留区（XIAO RP2040 · R07-022） |
| [r07-rp2040-periph-023.md](./r07-rp2040-periph-023.md) | 外设/寄存器 | rp2040 | 文件系统与掉电一致性：目录项与掉电恢复 | RP2040 外设/寄存器速查表：目录项与掉电恢复（Adafruit Feather RP2040 · R07-023） |
| [r07-rp2040-periph-024.md](./r07-rp2040-periph-024.md) | 外设/寄存器 | rp2040 | Flash 读写与擦除：坏块与寿命管理 | RP2040 外设/寄存器速查表：坏块与寿命管理（Raspberry Pi Pico · R07-024） |
| [r07-rp2040-periph-025.md](./r07-rp2040-periph-025.md) | 外设/寄存器 | rp2040 | EEPROM/NVS 配置存储：配置区双备份后端 | RP2040 外设/寄存器速查表：配置区双备份后端（Raspberry Pi Pico W · R07-025） |
| [r07-rp2040-periph-026.md](./r07-rp2040-periph-026.md) | 外设/寄存器 | rp2040 | OTA/DFU/IAP 固件升级：差分包与压缩升级 | RP2040 外设/寄存器速查表：差分包与压缩升级（Pico WH · R07-026） |
| [r07-rp2040-periph-027.md](./r07-rp2040-periph-027.md) | 外设/寄存器 | rp2040 | 分区表与启动布局：向量表重定位偏移 | RP2040 外设/寄存器速查表：向量表重定位偏移（RP2040-Zero · R07-027） |
| [r07-rp2040-wiring-001.md](./r07-rp2040-wiring-001.md) | 模块接线 | rp2040 | 文件系统与掉电一致性：临时文件写后替换 | RP2040 模块接线速查表：临时文件写后替换（Pico WH · R07-001） |
| [r07-rp2040-wiring-002.md](./r07-rp2040-wiring-002.md) | 模块接线 | rp2040 | Flash 读写与擦除：双 Bank 交换与回滚 | RP2040 模块接线速查表：双 Bank 交换与回滚（RP2040-Zero · R07-002） |
| [r07-rp2040-wiring-003.md](./r07-rp2040-wiring-003.md) | 模块接线 | rp2040 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | RP2040 模块接线速查表：配置记录与垃圾回收（XIAO RP2040 · R07-003） |
| [r07-rp2040-wiring-004.md](./r07-rp2040-wiring-004.md) | 模块接线 | rp2040 | OTA/DFU/IAP 固件升级：UF2 拖拽与 picotool 升级 | RP2040 模块接线速查表：UF2 拖拽与 picotool 升级（Adafruit Feather RP2040 · R07-004） |
| [r07-rp2040-wiring-005.md](./r07-rp2040-wiring-005.md) | 模块接线 | rp2040 | 分区表与启动布局：链接脚本与 Flash 偏移 | RP2040 模块接线速查表：链接脚本与 Flash 偏移（Raspberry Pi Pico · R07-005） |
| [r07-rp2040-wiring-006.md](./r07-rp2040-wiring-006.md) | 模块接线 | rp2040 | 文件系统与掉电一致性：目录项与掉电恢复 | RP2040 模块接线速查表：目录项与掉电恢复（Raspberry Pi Pico W · R07-006） |
| [r07-rp2040-wiring-007.md](./r07-rp2040-wiring-007.md) | 模块接线 | rp2040 | Flash 读写与擦除：坏块与寿命管理 | RP2040 模块接线速查表：坏块与寿命管理（Pico WH · R07-007） |
| [r07-rp2040-wiring-008.md](./r07-rp2040-wiring-008.md) | 模块接线 | rp2040 | EEPROM/NVS 配置存储：配置区双备份后端 | RP2040 模块接线速查表：配置区双备份后端（RP2040-Zero · R07-008） |
| [r07-rp2040-wiring-009.md](./r07-rp2040-wiring-009.md) | 模块接线 | rp2040 | OTA/DFU/IAP 固件升级：双分区 OTA 与校验 | RP2040 模块接线速查表：双分区 OTA 与校验（XIAO RP2040 · R07-009） |
| [r07-rp2040-wiring-010.md](./r07-rp2040-wiring-010.md) | 模块接线 | rp2040 | 分区表与启动布局：Bootloader 保留区 | RP2040 模块接线速查表：Bootloader 保留区（Adafruit Feather RP2040 · R07-010） |
| [r07-rp2040-wiring-011.md](./r07-rp2040-wiring-011.md) | 模块接线 | rp2040 | 文件系统与掉电一致性：文件系统挂载校验 | RP2040 模块接线速查表：文件系统挂载校验（Raspberry Pi Pico · R07-011） |
| [r07-rp2040-wiring-012.md](./r07-rp2040-wiring-012.md) | 模块接线 | rp2040 | Flash 读写与擦除：写放大与磨损均衡 | RP2040 模块接线速查表：写放大与磨损均衡（Raspberry Pi Pico W · R07-012） |
| [r07-rp2040-wiring-013.md](./r07-rp2040-wiring-013.md) | 模块接线 | rp2040 | EEPROM/NVS 配置存储：EEPROM 模拟双页 | RP2040 模块接线速查表：EEPROM 模拟双页（Pico WH · R07-013） |
| [r07-rp2040-wiring-014.md](./r07-rp2040-wiring-014.md) | 模块接线 | rp2040 | OTA/DFU/IAP 固件升级：差分包与压缩升级 | RP2040 模块接线速查表：差分包与压缩升级（RP2040-Zero · R07-014） |
| [r07-rp2040-wiring-015.md](./r07-rp2040-wiring-015.md) | 模块接线 | rp2040 | 分区表与启动布局：向量表重定位偏移 | RP2040 模块接线速查表：向量表重定位偏移（XIAO RP2040 · R07-015） |
| [r07-rp2040-wiring-016.md](./r07-rp2040-wiring-016.md) | 模块接线 | rp2040 | 文件系统与掉电一致性：挂载失败排查 | RP2040 模块接线速查表：挂载失败排查（Adafruit Feather RP2040 · R07-016） |
| [r07-rp2040-wiring-017.md](./r07-rp2040-wiring-017.md) | 模块接线 | rp2040 | Flash 读写与擦除：SPI 时序与上拉 | RP2040 模块接线速查表：SPI 时序与上拉（Raspberry Pi Pico · R07-017） |
| [r07-rp2040-wiring-018.md](./r07-rp2040-wiring-018.md) | 模块接线 | rp2040 | EEPROM/NVS 配置存储：Flash 配置区重写策略 | RP2040 模块接线速查表：Flash 配置区重写策略（Raspberry Pi Pico W · R07-018） |
| [r07-rp2040-toolchain-001.md](./r07-rp2040-toolchain-001.md) | 工具链命令 | rp2040 | EEPROM/NVS 配置存储：Flash 配置区重写策略 | RP2040 工具链命令速查表：Flash 配置区重写策略（RP2040-Zero · R07-001） |
| [r07-rp2040-toolchain-002.md](./r07-rp2040-toolchain-002.md) | 工具链命令 | rp2040 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | RP2040 工具链命令速查表：Bootloader 自身升级（XIAO RP2040 · R07-002） |
| [r07-rp2040-toolchain-003.md](./r07-rp2040-toolchain-003.md) | 工具链命令 | rp2040 | 分区表与启动布局：参数页双备份 | RP2040 工具链命令速查表：参数页双备份（Adafruit Feather RP2040 · R07-003） |
| [r07-rp2040-toolchain-004.md](./r07-rp2040-toolchain-004.md) | 工具链命令 | rp2040 | 文件系统与掉电一致性：挂载失败排查 | RP2040 工具链命令速查表：挂载失败排查（Raspberry Pi Pico · R07-004） |
| [r07-rp2040-toolchain-005.md](./r07-rp2040-toolchain-005.md) | 工具链命令 | rp2040 | Flash 读写与擦除：SPI 时序与上拉 | RP2040 工具链命令速查表：SPI 时序与上拉（Raspberry Pi Pico W · R07-005） |
| [r07-rp2040-toolchain-006.md](./r07-rp2040-toolchain-006.md) | 工具链命令 | rp2040 | EEPROM/NVS 配置存储：掉电配置原子写 | RP2040 工具链命令速查表：掉电配置原子写（Pico WH · R07-006） |
| [r07-rp2040-toolchain-007.md](./r07-rp2040-toolchain-007.md) | 工具链命令 | rp2040 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | RP2040 工具链命令速查表：升级状态机与断电恢复（RP2040-Zero · R07-007） |
| [r07-rp2040-toolchain-008.md](./r07-rp2040-toolchain-008.md) | 工具链命令 | rp2040 | 分区表与启动布局：扇区与分区边界对齐 | RP2040 工具链命令速查表：扇区与分区边界对齐（XIAO RP2040 · R07-008） |
| [r07-rp2040-toolchain-009.md](./r07-rp2040-toolchain-009.md) | 工具链命令 | rp2040 | 文件系统与掉电一致性：空间不足与扩容 | RP2040 工具链命令速查表：空间不足与扩容（Adafruit Feather RP2040 · R07-009） |
| [r07-rp2040-toolchain-010.md](./r07-rp2040-toolchain-010.md) | 工具链命令 | rp2040 | Flash 读写与擦除：片选与总线共享 | RP2040 工具链命令速查表：片选与总线共享（Raspberry Pi Pico · R07-010） |
| [r07-rp2040-toolchain-011.md](./r07-rp2040-toolchain-011.md) | 工具链命令 | rp2040 | EEPROM/NVS 配置存储：双备份 CRC 配置块 | RP2040 工具链命令速查表：双备份 CRC 配置块（Raspberry Pi Pico W · R07-011） |
| [r07-rp2040-toolchain-012.md](./r07-rp2040-toolchain-012.md) | 工具链命令 | rp2040 | OTA/DFU/IAP 固件升级：防降级与版本号检查 | RP2040 工具链命令速查表：防降级与版本号检查（Pico WH · R07-012） |
| [r07-rp2040-toolchain-013.md](./r07-rp2040-toolchain-013.md) | 工具链命令 | rp2040 | 分区表与启动布局：分区表二进制校验 | RP2040 工具链命令速查表：分区表二进制校验（RP2040-Zero · R07-013） |
| [r07-rp2040-toolchain-014.md](./r07-rp2040-toolchain-014.md) | 工具链命令 | rp2040 | 文件系统与掉电一致性：只读文件系统恢复 | RP2040 工具链命令速查表：只读文件系统恢复（XIAO RP2040 · R07-014） |
| [r07-rp2040-toolchain-015.md](./r07-rp2040-toolchain-015.md) | 工具链命令 | rp2040 | Flash 读写与擦除：擦除时间与超时 | RP2040 工具链命令速查表：擦除时间与超时（Adafruit Feather RP2040 · R07-015） |
| [r07-rp2040-toolchain-016.md](./r07-rp2040-toolchain-016.md) | 工具链命令 | rp2040 | EEPROM/NVS 配置存储：配置版本迁移 | RP2040 工具链命令速查表：配置版本迁移（Raspberry Pi Pico · R07-016） |
| [r07-rp2040-toolchain-017.md](./r07-rp2040-toolchain-017.md) | 工具链命令 | rp2040 | OTA/DFU/IAP 固件升级：升级前后配置保留 | RP2040 工具链命令速查表：升级前后配置保留（Raspberry Pi Pico W · R07-017） |
| [r07-rp2040-toolchain-018.md](./r07-rp2040-toolchain-018.md) | 工具链命令 | rp2040 | 分区表与启动布局：分区标签命名 | RP2040 工具链命令速查表：分区标签命名（Pico WH · R07-018） |
| [r07-rp2040-toolchain-019.md](./r07-rp2040-toolchain-019.md) | 工具链命令 | rp2040 | 文件系统与掉电一致性：磨损均衡与块分配 | RP2040 工具链命令速查表：磨损均衡与块分配（RP2040-Zero · R07-019） |
| [r07-rp2040-toolchain-020.md](./r07-rp2040-toolchain-020.md) | 工具链命令 | rp2040 | Flash 读写与擦除：容量识别与 0x9F 命令 | RP2040 工具链命令速查表：容量识别与 0x9F 命令（XIAO RP2040 · R07-020） |
| [r07-rp2040-toolchain-021.md](./r07-rp2040-toolchain-021.md) | 工具链命令 | rp2040 | EEPROM/NVS 配置存储：写次数寿命预算 | RP2040 工具链命令速查表：写次数寿命预算（Adafruit Feather RP2040 · R07-021） |
| [r07-rp2040-toolchain-022.md](./r07-rp2040-toolchain-022.md) | 工具链命令 | rp2040 | OTA/DFU/IAP 固件升级：双 Bank 交换 | RP2040 工具链命令速查表：双 Bank 交换（Raspberry Pi Pico · R07-022） |
| [r07-rp2040-toolchain-023.md](./r07-rp2040-toolchain-023.md) | 工具链命令 | rp2040 | 分区表与启动布局：分区容量计算 | RP2040 工具链命令速查表：分区容量计算（Raspberry Pi Pico W · R07-023） |
| [r07-rp2040-toolchain-024.md](./r07-rp2040-toolchain-024.md) | 工具链命令 | rp2040 | 文件系统与掉电一致性：文件系统块大小 | RP2040 工具链命令速查表：文件系统块大小（Pico WH · R07-024） |
| [r07-rp2040-error-001.md](./r07-rp2040-error-001.md) | 错误码 | rp2040 | 分区表与启动布局：分区标签命名 | RP2040 错误码速查表：分区标签命名（XIAO RP2040 · R07-001） |
| [r07-rp2040-error-002.md](./r07-rp2040-error-002.md) | 错误码 | rp2040 | 文件系统与掉电一致性：磨损均衡与块分配 | RP2040 错误码速查表：磨损均衡与块分配（Adafruit Feather RP2040 · R07-002） |
| [r07-rp2040-error-003.md](./r07-rp2040-error-003.md) | 错误码 | rp2040 | Flash 读写与擦除：容量识别与 0x9F 命令 | RP2040 错误码速查表：容量识别与 0x9F 命令（Raspberry Pi Pico · R07-003） |
| [r07-rp2040-error-004.md](./r07-rp2040-error-004.md) | 错误码 | rp2040 | EEPROM/NVS 配置存储：配置版本迁移 | RP2040 错误码速查表：配置版本迁移（Raspberry Pi Pico W · R07-004） |
| [r07-rp2040-error-005.md](./r07-rp2040-error-005.md) | 错误码 | rp2040 | OTA/DFU/IAP 固件升级：升级前后配置保留 | RP2040 错误码速查表：升级前后配置保留（Pico WH · R07-005） |
| [r07-rp2040-error-006.md](./r07-rp2040-error-006.md) | 错误码 | rp2040 | 分区表与启动布局：分区容量计算 | RP2040 错误码速查表：分区容量计算（RP2040-Zero · R07-006） |
| [r07-rp2040-error-007.md](./r07-rp2040-error-007.md) | 错误码 | rp2040 | 文件系统与掉电一致性：文件系统块大小 | RP2040 错误码速查表：文件系统块大小（XIAO RP2040 · R07-007） |
| [r07-rp2040-error-008.md](./r07-rp2040-error-008.md) | 错误码 | rp2040 | Flash 读写与擦除：页编程对齐边界 | RP2040 错误码速查表：页编程对齐边界（Adafruit Feather RP2040 · R07-008） |
| [r07-rp2040-error-009.md](./r07-rp2040-error-009.md) | 错误码 | rp2040 | EEPROM/NVS 配置存储：写次数寿命预算 | RP2040 错误码速查表：写次数寿命预算（Raspberry Pi Pico · R07-009） |
| [r07-rp2040-error-010.md](./r07-rp2040-error-010.md) | 错误码 | rp2040 | OTA/DFU/IAP 固件升级：双 Bank 交换 | RP2040 错误码速查表：双 Bank 交换（Raspberry Pi Pico W · R07-010） |
| [r07-rp2040-error-011.md](./r07-rp2040-error-011.md) | 错误码 | rp2040 | 分区表与启动布局：OTA 分区最小尺寸 | RP2040 错误码速查表：OTA 分区最小尺寸（Pico WH · R07-011） |
| [r07-rp2040-error-012.md](./r07-rp2040-error-012.md) | 错误码 | rp2040 | 文件系统与掉电一致性：缓存与写回策略 | RP2040 错误码速查表：缓存与写回策略（RP2040-Zero · R07-012） |
| [r07-rp2040-error-013.md](./r07-rp2040-error-013.md) | 错误码 | rp2040 | Flash 读写与擦除：BUSY 轮询与超时 | RP2040 错误码速查表：BUSY 轮询与超时（XIAO RP2040 · R07-013） |
| [r07-rp2040-error-014.md](./r07-rp2040-error-014.md) | 错误码 | rp2040 | EEPROM/NVS 配置存储：I2C 上拉与波形 | RP2040 错误码速查表：I2C 上拉与波形（Adafruit Feather RP2040 · R07-014） |
| [r07-rp2040-error-015.md](./r07-rp2040-error-015.md) | 错误码 | rp2040 | OTA/DFU/IAP 固件升级：升级超时与重试 | RP2040 错误码速查表：升级超时与重试（Raspberry Pi Pico · R07-015） |
| [r07-rp2040-error-016.md](./r07-rp2040-error-016.md) | 错误码 | rp2040 | 分区表与启动布局：FATFS 分区对齐 | RP2040 错误码速查表：FATFS 分区对齐（Raspberry Pi Pico W · R07-016） |
| [r07-rp2040-error-017.md](./r07-rp2040-error-017.md) | 错误码 | rp2040 | 文件系统与掉电一致性：文件系统日志模式 | RP2040 错误码速查表：文件系统日志模式（Pico WH · R07-017） |
| [r07-rp2040-error-018.md](./r07-rp2040-error-018.md) | 错误码 | rp2040 | Flash 读写与擦除：Flash 寿命与数据保持 | RP2040 错误码速查表：Flash 寿命与数据保持（RP2040-Zero · R07-018） |
| [r07-rp2040-api-001.md](./r07-rp2040-api-001.md) | API 对照 | rp2040 | Flash 读写与擦除：Flash 寿命与数据保持 | RP2040 API 对照速查表：Flash 寿命与数据保持（Adafruit Feather RP2040 · R07-001） |
| [r07-rp2040-api-002.md](./r07-rp2040-api-002.md) | API 对照 | rp2040 | EEPROM/NVS 配置存储：配置区对齐与填充 | RP2040 API 对照速查表：配置区对齐与填充（Raspberry Pi Pico · R07-002） |
| [r07-rp2040-api-003.md](./r07-rp2040-api-003.md) | API 对照 | rp2040 | OTA/DFU/IAP 固件升级：升级日志与上报 | RP2040 API 对照速查表：升级日志与上报（Raspberry Pi Pico W · R07-003） |
| [r07-rp2040-api-004.md](./r07-rp2040-api-004.md) | API 对照 | rp2040 | 分区表与启动布局：FATFS 分区对齐 | RP2040 API 对照速查表：FATFS 分区对齐（Pico WH · R07-004） |
| [r07-rp2040-api-005.md](./r07-rp2040-api-005.md) | API 对照 | rp2040 | 文件系统与掉电一致性：文件系统日志模式 | RP2040 API 对照速查表：文件系统日志模式（RP2040-Zero · R07-005） |
| [r07-rp2040-api-006.md](./r07-rp2040-api-006.md) | API 对照 | rp2040 | Flash 读写与擦除：外部 Flash 供电与去耦 | RP2040 API 对照速查表：外部 Flash 供电与去耦（XIAO RP2040 · R07-006） |
| [r07-rp2040-api-007.md](./r07-rp2040-api-007.md) | API 对照 | rp2040 | EEPROM/NVS 配置存储：OTP 配置与密钥 | RP2040 API 对照速查表：OTP 配置与密钥（Adafruit Feather RP2040 · R07-007） |
| [r07-rp2040-api-008.md](./r07-rp2040-api-008.md) | API 对照 | rp2040 | OTA/DFU/IAP 固件升级：分区表匹配校验 | RP2040 API 对照速查表：分区表匹配校验（Raspberry Pi Pico · R07-008） |
| [r07-rp2040-api-009.md](./r07-rp2040-api-009.md) | API 对照 | rp2040 | 分区表与启动布局：LittleFS 分区起点 | RP2040 API 对照速查表：LittleFS 分区起点（Raspberry Pi Pico W · R07-009） |
| [r07-rp2040-api-010.md](./r07-rp2040-api-010.md) | API 对照 | rp2040 | 文件系统与掉电一致性：镜像制作与烧录 | RP2040 API 对照速查表：镜像制作与烧录（Pico WH · R07-010） |
| [r07-rp2040-api-011.md](./r07-rp2040-api-011.md) | API 对照 | rp2040 | Flash 读写与擦除：SPI 模式 0/3 核对 | RP2040 API 对照速查表：SPI 模式 0/3 核对（RP2040-Zero · R07-011） |
| [r07-rp2040-api-012.md](./r07-rp2040-api-012.md) | API 对照 | rp2040 | EEPROM/NVS 配置存储：RTC 备份寄存器 | RP2040 API 对照速查表：RTC 备份寄存器（XIAO RP2040 · R07-012） |
| [r07-rp2040-api-013.md](./r07-rp2040-api-013.md) | API 对照 | rp2040 | OTA/DFU/IAP 固件升级：固件校验和与 SHA-256 | RP2040 API 对照速查表：固件校验和与 SHA-256（Adafruit Feather RP2040 · R07-013） |
| [r07-rp2040-api-014.md](./r07-rp2040-api-014.md) | API 对照 | rp2040 | 分区表与启动布局：数据分区偏移规划 | RP2040 API 对照速查表：数据分区偏移规划（Raspberry Pi Pico · R07-014） |
| [r07-rp2040-api-015.md](./r07-rp2040-api-015.md) | API 对照 | rp2040 | 文件系统与掉电一致性：文件系统损坏恢复 | RP2040 API 对照速查表：文件系统损坏恢复（Raspberry Pi Pico W · R07-015） |
| [r07-rp2040-api-016.md](./r07-rp2040-api-016.md) | API 对照 | rp2040 | Flash 读写与擦除：量产烧录与校验 | RP2040 API 对照速查表：量产烧录与校验（Pico WH · R07-016） |
| [r07-rp2040-api-017.md](./r07-rp2040-api-017.md) | API 对照 | rp2040 | EEPROM/NVS 配置存储：配置回滚与默认值 | RP2040 API 对照速查表：配置回滚与默认值（RP2040-Zero · R07-017） |
| [r07-rp2040-api-018.md](./r07-rp2040-api-018.md) | API 对照 | rp2040 | OTA/DFU/IAP 固件升级：密文固件与解密 | RP2040 API 对照速查表：密文固件与解密（XIAO RP2040 · R07-018） |
| [r07-rp2040-porting-001.md](./r07-rp2040-porting-001.md) | 移植/验证 | rp2040 | OTA/DFU/IAP 固件升级：密文固件与解密 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——密文固件与解密（ESP32-S3 → RP2040 · R07-001） |
| [r07-rp2040-porting-002.md](./r07-rp2040-porting-002.md) | 移植/验证 | rp2040 | 分区表与启动布局：分区表文件与链接脚本 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——分区表文件与链接脚本（nRF52 → RP2040 · R07-002） |
| [r07-rp2040-porting-003.md](./r07-rp2040-porting-003.md) | 移植/验证 | rp2040 | 文件系统与掉电一致性：分区格式化 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——分区格式化（STM32F4 → RP2040 · R07-003） |
| [r07-rp2040-porting-004.md](./r07-rp2040-porting-004.md) | 移植/验证 | rp2040 | Flash 读写与擦除：量产烧录与校验 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——量产烧录与校验（STM32F4 → RP2040 · R07-004） |
| [r07-rp2040-porting-005.md](./r07-rp2040-porting-005.md) | 移植/验证 | rp2040 | EEPROM/NVS 配置存储：配置回滚与默认值 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——配置回滚与默认值（RP2350 → RP2040 · R07-005） |
| [r07-rp2040-porting-006.md](./r07-rp2040-porting-006.md) | 移植/验证 | rp2040 | OTA/DFU/IAP 固件升级：升级失败自动回退 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——升级失败自动回退（STM32F4 → RP2040 · R07-006） |
| [r07-rp2040-porting-007.md](./r07-rp2040-porting-007.md) | 移植/验证 | rp2040 | 分区表与启动布局：外部 Flash 分区映射 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——外部 Flash 分区映射（ESP32-S3 → RP2040 · R07-007） |
| [r07-rp2040-porting-008.md](./r07-rp2040-porting-008.md) | 移植/验证 | rp2040 | 文件系统与掉电一致性：挂载点与 fstab | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——挂载点与 fstab（nRF52 → RP2040 · R07-008） |
| [r07-rp2040-porting-009.md](./r07-rp2040-porting-009.md) | 移植/验证 | rp2040 | Flash 读写与擦除：读保护 RDP 与 WRP | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——读保护 RDP 与 WRP（STM32F4 → RP2040 · R07-009） |
| [r07-rp2040-porting-010.md](./r07-rp2040-porting-010.md) | 移植/验证 | rp2040 | EEPROM/NVS 配置存储：只读配置与校准表 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——只读配置与校准表（nRF52 → RP2040 · R07-010） |
| [r07-rp2040-porting-011.md](./r07-rp2040-porting-011.md) | 移植/验证 | rp2040 | OTA/DFU/IAP 固件升级：出厂恢复分区 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——出厂恢复分区（nRF52 → RP2040 · R07-011） |
| [r07-rp2040-porting-012.md](./r07-rp2040-porting-012.md) | 移植/验证 | rp2040 | 分区表与启动布局：boot2 与分区表布局 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——boot2 与分区表布局（ESP32-S3 → RP2040 · R07-012） |
| [r07-rp2040-rp2350-cross-pinout-001.md](./r07-rp2040-rp2350-cross-pinout-001.md) | 引脚映射 | rp2040-rp2350-cross | Flash 读写与擦除：SPI NOR 读 JEDEC ID | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI NOR 读 JEDEC ID（RP2040 ↔ RP2350 · R07-001） |
| [r07-rp2040-rp2350-cross-pinout-002.md](./r07-rp2040-rp2350-cross-pinout-002.md) | 引脚映射 | rp2040-rp2350-cross | EEPROM/NVS 配置存储：AT24C 页写与写周期 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：AT24C 页写与写周期（RP2040 ↔ RP2350 · R07-002） |
| [r07-rp2040-rp2350-cross-pinout-003.md](./r07-rp2040-rp2350-cross-pinout-003.md) | 引脚映射 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：A/B 双分区 OTA（RP2040 ↔ RP2350 · R07-003） |
| [r07-rp2040-rp2350-cross-pinout-004.md](./r07-rp2040-rp2350-cross-pinout-004.md) | 引脚映射 | rp2040-rp2350-cross | 分区表与启动布局：XIP 0x10000000 与 boot2 偏移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：XIP 0x10000000 与 boot2 偏移（RP2040 ↔ RP2350 · R07-004） |
| [r07-rp2040-rp2350-cross-pinout-005.md](./r07-rp2040-rp2350-cross-pinout-005.md) | 引脚映射 | rp2040-rp2350-cross | 文件系统与掉电一致性：LittleFS 挂载与恢复 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：LittleFS 挂载与恢复（RP2040 ↔ RP2350 · R07-005） |
| [r07-rp2040-rp2350-cross-pinout-006.md](./r07-rp2040-rp2350-cross-pinout-006.md) | 引脚映射 | rp2040-rp2350-cross | Flash 读写与擦除：QSPI 四线模式与模式位 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：QSPI 四线模式与模式位（RP2040 ↔ RP2350 · R07-006） |
| [r07-rp2040-rp2350-cross-pinout-007.md](./r07-rp2040-rp2350-cross-pinout-007.md) | 引脚映射 | rp2040-rp2350-cross | EEPROM/NVS 配置存储：ACK 轮询与超时 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：ACK 轮询与超时（RP2040 ↔ RP2350 · R07-007） |
| [r07-rp2040-rp2350-cross-pinout-008.md](./r07-rp2040-rp2350-cross-pinout-008.md) | 引脚映射 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：OTA 回滚与确认标志（RP2040 ↔ RP2350 · R07-008） |
| [r07-rp2040-rp2350-cross-pinout-009.md](./r07-rp2040-rp2350-cross-pinout-009.md) | 引脚映射 | rp2040-rp2350-cross | 分区表与启动布局：boot2/应用/数据分区 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：boot2/应用/数据分区（RP2040 ↔ RP2350 · R07-009） |
| [r07-rp2040-rp2350-cross-periph-001.md](./r07-rp2040-rp2350-cross-periph-001.md) | 外设/寄存器 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：USB DFU 升级 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：USB DFU 升级（RP2040 ↔ RP2350 · R07-001） |
| [r07-rp2040-rp2350-cross-periph-002.md](./r07-rp2040-rp2350-cross-periph-002.md) | 外设/寄存器 | rp2040-rp2350-cross | 分区表与启动布局：A/B 启动槽与标志 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：A/B 启动槽与标志（RP2040 ↔ RP2350 · R07-002） |
| [r07-rp2040-rp2350-cross-periph-003.md](./r07-rp2040-rp2350-cross-periph-003.md) | 外设/寄存器 | rp2040-rp2350-cross | 文件系统与掉电一致性：只读资源与数据区 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：只读资源与数据区（RP2040 ↔ RP2350 · R07-003） |
| [r07-rp2040-rp2350-cross-periph-004.md](./r07-rp2040-rp2350-cross-periph-004.md) | 外设/寄存器 | rp2040-rp2350-cross | Flash 读写与擦除：写保护与状态寄存器 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：写保护与状态寄存器（RP2040 ↔ RP2350 · R07-004） |
| [r07-rp2040-rp2350-cross-periph-005.md](./r07-rp2040-rp2350-cross-periph-005.md) | 外设/寄存器 | rp2040-rp2350-cross | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：I2C 地址偏移与 A2-A0（RP2040 ↔ RP2350 · R07-005） |
| [r07-rp2040-rp2350-cross-periph-006.md](./r07-rp2040-rp2350-cross-periph-006.md) | 外设/寄存器 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：UART IAP 升级 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART IAP 升级（RP2040 ↔ RP2350 · R07-006） |
| [r07-rp2040-rp2350-cross-periph-007.md](./r07-rp2040-rp2350-cross-periph-007.md) | 外设/寄存器 | rp2040-rp2350-cross | 分区表与启动布局：A/B 应用分区 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：A/B 应用分区（RP2040 ↔ RP2350 · R07-007） |
| [r07-rp2040-rp2350-cross-wiring-001.md](./r07-rp2040-rp2350-cross-wiring-001.md) | 模块接线 | rp2040-rp2350-cross | 文件系统与掉电一致性：临时文件写后替换 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：临时文件写后替换（RP2040 ↔ RP2350 · R07-001） |
| [r07-rp2040-rp2350-cross-wiring-002.md](./r07-rp2040-rp2350-cross-wiring-002.md) | 模块接线 | rp2040-rp2350-cross | Flash 读写与擦除：双 Bank 交换与回滚 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：双 Bank 交换与回滚（RP2040 ↔ RP2350 · R07-002） |
| [r07-rp2040-rp2350-cross-wiring-003.md](./r07-rp2040-rp2350-cross-wiring-003.md) | 模块接线 | rp2040-rp2350-cross | EEPROM/NVS 配置存储：配置记录与垃圾回收 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：配置记录与垃圾回收（RP2040 ↔ RP2350 · R07-003） |
| [r07-rp2040-rp2350-cross-wiring-004.md](./r07-rp2040-rp2350-cross-wiring-004.md) | 模块接线 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：UF2 拖拽与 picotool 升级 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：UF2 拖拽与 picotool 升级（RP2040 ↔ RP2350 · R07-004） |
| [r07-rp2040-rp2350-cross-wiring-005.md](./r07-rp2040-rp2350-cross-wiring-005.md) | 模块接线 | rp2040-rp2350-cross | 分区表与启动布局：链接脚本与 Flash 偏移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：链接脚本与 Flash 偏移（RP2040 ↔ RP2350 · R07-005） |
| [r07-rp2040-rp2350-cross-toolchain-001.md](./r07-rp2040-rp2350-cross-toolchain-001.md) | 工具链命令 | rp2040-rp2350-cross | EEPROM/NVS 配置存储：Flash 配置区重写策略 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：Flash 配置区重写策略（RP2040 ↔ RP2350 · R07-001） |
| [r07-rp2040-rp2350-cross-toolchain-002.md](./r07-rp2040-rp2350-cross-toolchain-002.md) | 工具链命令 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：Bootloader 自身升级（RP2040 ↔ RP2350 · R07-002） |
| [r07-rp2040-rp2350-cross-toolchain-003.md](./r07-rp2040-rp2350-cross-toolchain-003.md) | 工具链命令 | rp2040-rp2350-cross | 分区表与启动布局：参数页双备份 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：参数页双备份（RP2040 ↔ RP2350 · R07-003） |
| [r07-rp2040-rp2350-cross-toolchain-004.md](./r07-rp2040-rp2350-cross-toolchain-004.md) | 工具链命令 | rp2040-rp2350-cross | 文件系统与掉电一致性：挂载失败排查 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：挂载失败排查（RP2040 ↔ RP2350 · R07-004） |
| [r07-rp2040-rp2350-cross-toolchain-005.md](./r07-rp2040-rp2350-cross-toolchain-005.md) | 工具链命令 | rp2040-rp2350-cross | Flash 读写与擦除：SPI 时序与上拉 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：SPI 时序与上拉（RP2040 ↔ RP2350 · R07-005） |
| [r07-rp2040-rp2350-cross-toolchain-006.md](./r07-rp2040-rp2350-cross-toolchain-006.md) | 工具链命令 | rp2040-rp2350-cross | EEPROM/NVS 配置存储：掉电配置原子写 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：掉电配置原子写（RP2040 ↔ RP2350 · R07-006） |
| [r07-rp2040-rp2350-cross-error-001.md](./r07-rp2040-rp2350-cross-error-001.md) | 错误码 | rp2040-rp2350-cross | 分区表与启动布局：分区标签命名 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：分区标签命名（RP2040 ↔ RP2350 · R07-001） |
| [r07-rp2040-rp2350-cross-error-002.md](./r07-rp2040-rp2350-cross-error-002.md) | 错误码 | rp2040-rp2350-cross | 文件系统与掉电一致性：磨损均衡与块分配 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：磨损均衡与块分配（RP2040 ↔ RP2350 · R07-002） |
| [r07-rp2040-rp2350-cross-error-003.md](./r07-rp2040-rp2350-cross-error-003.md) | 错误码 | rp2040-rp2350-cross | Flash 读写与擦除：容量识别与 0x9F 命令 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：容量识别与 0x9F 命令（RP2040 ↔ RP2350 · R07-003） |
| [r07-rp2040-rp2350-cross-error-004.md](./r07-rp2040-rp2350-cross-error-004.md) | 错误码 | rp2040-rp2350-cross | EEPROM/NVS 配置存储：配置版本迁移 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：配置版本迁移（RP2040 ↔ RP2350 · R07-004） |
| [r07-rp2040-rp2350-cross-error-005.md](./r07-rp2040-rp2350-cross-error-005.md) | 错误码 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：升级前后配置保留 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：升级前后配置保留（RP2040 ↔ RP2350 · R07-005） |
| [r07-rp2040-rp2350-cross-api-001.md](./r07-rp2040-rp2350-cross-api-001.md) | API 对照 | rp2040-rp2350-cross | Flash 读写与擦除：Flash 寿命与数据保持 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：Flash 寿命与数据保持（RP2040 ↔ RP2350 · R07-001） |
| [r07-rp2040-rp2350-cross-api-002.md](./r07-rp2040-rp2350-cross-api-002.md) | API 对照 | rp2040-rp2350-cross | EEPROM/NVS 配置存储：配置区对齐与填充 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：配置区对齐与填充（RP2040 ↔ RP2350 · R07-002） |
| [r07-rp2040-rp2350-cross-api-003.md](./r07-rp2040-rp2350-cross-api-003.md) | API 对照 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：升级日志与上报 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：升级日志与上报（RP2040 ↔ RP2350 · R07-003） |
| [r07-rp2040-rp2350-cross-api-004.md](./r07-rp2040-rp2350-cross-api-004.md) | API 对照 | rp2040-rp2350-cross | 分区表与启动布局：FATFS 分区对齐 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：FATFS 分区对齐（RP2040 ↔ RP2350 · R07-004） |
| [r07-rp2040-rp2350-cross-api-005.md](./r07-rp2040-rp2350-cross-api-005.md) | API 对照 | rp2040-rp2350-cross | 文件系统与掉电一致性：文件系统日志模式 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：文件系统日志模式（RP2040 ↔ RP2350 · R07-005） |
| [r07-rp2040-rp2350-cross-porting-001.md](./r07-rp2040-rp2350-cross-porting-001.md) | 移植/验证 | rp2040-rp2350-cross | OTA/DFU/IAP 固件升级：密文固件与解密 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——密文固件与解密（R07-001） |
| [r07-rp2040-rp2350-cross-porting-002.md](./r07-rp2040-rp2350-cross-porting-002.md) | 移植/验证 | rp2040-rp2350-cross | 分区表与启动布局：分区表文件与链接脚本 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——分区表文件与链接脚本（R07-002） |
| [r07-rp2040-rp2350-cross-porting-003.md](./r07-rp2040-rp2350-cross-porting-003.md) | 移植/验证 | rp2040-rp2350-cross | 文件系统与掉电一致性：分区格式化 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——分区格式化（R07-003） |
| [r07-rp2350-pinout-001.md](./r07-rp2350-pinout-001.md) | 引脚映射 | rp2350 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | RP2350 引脚映射速查表：SPI NOR 读 JEDEC ID（Raspberry Pi Pico 2 · R07-001） |
| [r07-rp2350-pinout-002.md](./r07-rp2350-pinout-002.md) | 引脚映射 | rp2350 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | RP2350 引脚映射速查表：AT24C 页写与写周期（Raspberry Pi Pico 2 W · R07-002） |
| [r07-rp2350-pinout-003.md](./r07-rp2350-pinout-003.md) | 引脚映射 | rp2350 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | RP2350 引脚映射速查表：A/B 双分区 OTA（RP2350-Zero · R07-003） |
| [r07-rp2350-pinout-004.md](./r07-rp2350-pinout-004.md) | 引脚映射 | rp2350 | 分区表与启动布局：XIP 0x10000000 与 boot2 偏移 | RP2350 引脚映射速查表：XIP 0x10000000 与 boot2 偏移（Adafruit Feather RP2350 · R07-004） |
| [r07-rp2350-pinout-005.md](./r07-rp2350-pinout-005.md) | 引脚映射 | rp2350 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | RP2350 引脚映射速查表：LittleFS 挂载与恢复（Pimoroni Pico Plus 2 · R07-005） |
| [r07-rp2350-pinout-006.md](./r07-rp2350-pinout-006.md) | 引脚映射 | rp2350 | Flash 读写与擦除：QSPI 四线模式与模式位 | RP2350 引脚映射速查表：QSPI 四线模式与模式位（Raspberry Pi Pico 2 · R07-006） |
| [r07-rp2350-pinout-007.md](./r07-rp2350-pinout-007.md) | 引脚映射 | rp2350 | EEPROM/NVS 配置存储：ACK 轮询与超时 | RP2350 引脚映射速查表：ACK 轮询与超时（Raspberry Pi Pico 2 W · R07-007） |
| [r07-rp2350-pinout-008.md](./r07-rp2350-pinout-008.md) | 引脚映射 | rp2350 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | RP2350 引脚映射速查表：OTA 回滚与确认标志（RP2350-Zero · R07-008） |
| [r07-rp2350-pinout-009.md](./r07-rp2350-pinout-009.md) | 引脚映射 | rp2350 | 分区表与启动布局：boot2/应用/数据分区 | RP2350 引脚映射速查表：boot2/应用/数据分区（Adafruit Feather RP2350 · R07-009） |
| [r07-rp2350-pinout-010.md](./r07-rp2350-pinout-010.md) | 引脚映射 | rp2350 | 文件系统与掉电一致性：SPIFFS 与 LittleFS 选型 | RP2350 引脚映射速查表：SPIFFS 与 LittleFS 选型（Pimoroni Pico Plus 2 · R07-010） |
| [r07-rp2350-pinout-011.md](./r07-rp2350-pinout-011.md) | 引脚映射 | rp2350 | Flash 读写与擦除：擦除粒度与页编程 | RP2350 引脚映射速查表：擦除粒度与页编程（Raspberry Pi Pico 2 · R07-011） |
| [r07-rp2350-pinout-012.md](./r07-rp2350-pinout-012.md) | 引脚映射 | rp2350 | EEPROM/NVS 配置存储：WP 写保护引脚 | RP2350 引脚映射速查表：WP 写保护引脚（Raspberry Pi Pico 2 W · R07-012） |
| [r07-rp2350-pinout-013.md](./r07-rp2350-pinout-013.md) | 引脚映射 | rp2350 | OTA/DFU/IAP 固件升级：固件签名验证 | RP2350 引脚映射速查表：固件签名验证（RP2350-Zero · R07-013） |
| [r07-rp2350-periph-001.md](./r07-rp2350-periph-001.md) | 外设/寄存器 | rp2350 | OTA/DFU/IAP 固件升级：USB DFU 升级 | RP2350 外设/寄存器速查表：USB DFU 升级（Raspberry Pi Pico 2 W · R07-001） |
| [r07-rp2350-periph-002.md](./r07-rp2350-periph-002.md) | 外设/寄存器 | rp2350 | 分区表与启动布局：A/B 启动槽与标志 | RP2350 外设/寄存器速查表：A/B 启动槽与标志（RP2350-Zero · R07-002） |
| [r07-rp2350-periph-003.md](./r07-rp2350-periph-003.md) | 外设/寄存器 | rp2350 | 文件系统与掉电一致性：只读资源与数据区 | RP2350 外设/寄存器速查表：只读资源与数据区（Adafruit Feather RP2350 · R07-003） |
| [r07-rp2350-periph-004.md](./r07-rp2350-periph-004.md) | 外设/寄存器 | rp2350 | Flash 读写与擦除：写保护与状态寄存器 | RP2350 外设/寄存器速查表：写保护与状态寄存器（Pimoroni Pico Plus 2 · R07-004） |
| [r07-rp2350-periph-005.md](./r07-rp2350-periph-005.md) | 外设/寄存器 | rp2350 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | RP2350 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Raspberry Pi Pico 2 · R07-005） |
| [r07-rp2350-periph-006.md](./r07-rp2350-periph-006.md) | 外设/寄存器 | rp2350 | OTA/DFU/IAP 固件升级：UART IAP 升级 | RP2350 外设/寄存器速查表：UART IAP 升级（Raspberry Pi Pico 2 W · R07-006） |
| [r07-rp2350-periph-007.md](./r07-rp2350-periph-007.md) | 外设/寄存器 | rp2350 | 分区表与启动布局：A/B 应用分区 | RP2350 外设/寄存器速查表：A/B 应用分区（RP2350-Zero · R07-007） |
| [r07-rp2350-periph-008.md](./r07-rp2350-periph-008.md) | 外设/寄存器 | rp2350 | 文件系统与掉电一致性：坏块管理与掉电一致性 | RP2350 外设/寄存器速查表：坏块管理与掉电一致性（Adafruit Feather RP2350 · R07-008） |
| [r07-rp2350-periph-009.md](./r07-rp2350-periph-009.md) | 外设/寄存器 | rp2350 | Flash 读写与擦除：XIP 与内存映射 | RP2350 外设/寄存器速查表：XIP 与内存映射（Pimoroni Pico Plus 2 · R07-009） |
| [r07-rp2350-periph-010.md](./r07-rp2350-periph-010.md) | 外设/寄存器 | rp2350 | EEPROM/NVS 配置存储：Flash 配置区键值 | RP2350 外设/寄存器速查表：Flash 配置区键值（Raspberry Pi Pico 2 · R07-010） |
| [r07-rp2350-periph-011.md](./r07-rp2350-periph-011.md) | 外设/寄存器 | rp2350 | OTA/DFU/IAP 固件升级：A/B 启动分区 | RP2350 外设/寄存器速查表：A/B 启动分区（Raspberry Pi Pico 2 W · R07-011） |
| [r07-rp2350-wiring-001.md](./r07-rp2350-wiring-001.md) | 模块接线 | rp2350 | 文件系统与掉电一致性：临时文件写后替换 | RP2350 模块接线速查表：临时文件写后替换（RP2350-Zero · R07-001） |
| [r07-rp2350-wiring-002.md](./r07-rp2350-wiring-002.md) | 模块接线 | rp2350 | Flash 读写与擦除：双 Bank 交换与回滚 | RP2350 模块接线速查表：双 Bank 交换与回滚（Adafruit Feather RP2350 · R07-002） |
| [r07-rp2350-wiring-003.md](./r07-rp2350-wiring-003.md) | 模块接线 | rp2350 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | RP2350 模块接线速查表：配置记录与垃圾回收（Pimoroni Pico Plus 2 · R07-003） |
| [r07-rp2350-wiring-004.md](./r07-rp2350-wiring-004.md) | 模块接线 | rp2350 | OTA/DFU/IAP 固件升级：UF2 拖拽与 picotool 升级 | RP2350 模块接线速查表：UF2 拖拽与 picotool 升级（Raspberry Pi Pico 2 · R07-004） |
| [r07-rp2350-wiring-005.md](./r07-rp2350-wiring-005.md) | 模块接线 | rp2350 | 分区表与启动布局：链接脚本与 Flash 偏移 | RP2350 模块接线速查表：链接脚本与 Flash 偏移（Raspberry Pi Pico 2 W · R07-005） |
| [r07-rp2350-wiring-006.md](./r07-rp2350-wiring-006.md) | 模块接线 | rp2350 | 文件系统与掉电一致性：目录项与掉电恢复 | RP2350 模块接线速查表：目录项与掉电恢复（RP2350-Zero · R07-006） |
| [r07-rp2350-wiring-007.md](./r07-rp2350-wiring-007.md) | 模块接线 | rp2350 | Flash 读写与擦除：坏块与寿命管理 | RP2350 模块接线速查表：坏块与寿命管理（Adafruit Feather RP2350 · R07-007） |
| [r07-rp2350-toolchain-001.md](./r07-rp2350-toolchain-001.md) | 工具链命令 | rp2350 | EEPROM/NVS 配置存储：Flash 配置区重写策略 | RP2350 工具链命令速查表：Flash 配置区重写策略（Adafruit Feather RP2350 · R07-001） |
| [r07-rp2350-toolchain-002.md](./r07-rp2350-toolchain-002.md) | 工具链命令 | rp2350 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | RP2350 工具链命令速查表：Bootloader 自身升级（Pimoroni Pico Plus 2 · R07-002） |
| [r07-rp2350-toolchain-003.md](./r07-rp2350-toolchain-003.md) | 工具链命令 | rp2350 | 分区表与启动布局：参数页双备份 | RP2350 工具链命令速查表：参数页双备份（Raspberry Pi Pico 2 · R07-003） |
| [r07-rp2350-toolchain-004.md](./r07-rp2350-toolchain-004.md) | 工具链命令 | rp2350 | 文件系统与掉电一致性：挂载失败排查 | RP2350 工具链命令速查表：挂载失败排查（Raspberry Pi Pico 2 W · R07-004） |
| [r07-rp2350-toolchain-005.md](./r07-rp2350-toolchain-005.md) | 工具链命令 | rp2350 | Flash 读写与擦除：SPI 时序与上拉 | RP2350 工具链命令速查表：SPI 时序与上拉（RP2350-Zero · R07-005） |
| [r07-rp2350-toolchain-006.md](./r07-rp2350-toolchain-006.md) | 工具链命令 | rp2350 | EEPROM/NVS 配置存储：掉电配置原子写 | RP2350 工具链命令速查表：掉电配置原子写（Adafruit Feather RP2350 · R07-006） |
| [r07-rp2350-toolchain-007.md](./r07-rp2350-toolchain-007.md) | 工具链命令 | rp2350 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | RP2350 工具链命令速查表：升级状态机与断电恢复（Pimoroni Pico Plus 2 · R07-007） |
| [r07-rp2350-toolchain-008.md](./r07-rp2350-toolchain-008.md) | 工具链命令 | rp2350 | 分区表与启动布局：扇区与分区边界对齐 | RP2350 工具链命令速查表：扇区与分区边界对齐（Raspberry Pi Pico 2 · R07-008） |
| [r07-rp2350-toolchain-009.md](./r07-rp2350-toolchain-009.md) | 工具链命令 | rp2350 | 文件系统与掉电一致性：空间不足与扩容 | RP2350 工具链命令速查表：空间不足与扩容（Raspberry Pi Pico 2 W · R07-009） |
| [r07-rp2350-toolchain-010.md](./r07-rp2350-toolchain-010.md) | 工具链命令 | rp2350 | Flash 读写与擦除：片选与总线共享 | RP2350 工具链命令速查表：片选与总线共享（RP2350-Zero · R07-010） |
| [r07-rp2350-error-001.md](./r07-rp2350-error-001.md) | 错误码 | rp2350 | 分区表与启动布局：分区标签命名 | RP2350 错误码速查表：分区标签命名（Pimoroni Pico Plus 2 · R07-001） |
| [r07-rp2350-error-002.md](./r07-rp2350-error-002.md) | 错误码 | rp2350 | 文件系统与掉电一致性：磨损均衡与块分配 | RP2350 错误码速查表：磨损均衡与块分配（Raspberry Pi Pico 2 · R07-002） |
| [r07-rp2350-error-003.md](./r07-rp2350-error-003.md) | 错误码 | rp2350 | Flash 读写与擦除：容量识别与 0x9F 命令 | RP2350 错误码速查表：容量识别与 0x9F 命令（Raspberry Pi Pico 2 W · R07-003） |
| [r07-rp2350-error-004.md](./r07-rp2350-error-004.md) | 错误码 | rp2350 | EEPROM/NVS 配置存储：配置版本迁移 | RP2350 错误码速查表：配置版本迁移（RP2350-Zero · R07-004） |
| [r07-rp2350-error-005.md](./r07-rp2350-error-005.md) | 错误码 | rp2350 | OTA/DFU/IAP 固件升级：升级前后配置保留 | RP2350 错误码速查表：升级前后配置保留（Adafruit Feather RP2350 · R07-005） |
| [r07-rp2350-error-006.md](./r07-rp2350-error-006.md) | 错误码 | rp2350 | 分区表与启动布局：分区容量计算 | RP2350 错误码速查表：分区容量计算（Pimoroni Pico Plus 2 · R07-006） |
| [r07-rp2350-error-007.md](./r07-rp2350-error-007.md) | 错误码 | rp2350 | 文件系统与掉电一致性：文件系统块大小 | RP2350 错误码速查表：文件系统块大小（Raspberry Pi Pico 2 · R07-007） |
| [r07-rp2350-api-001.md](./r07-rp2350-api-001.md) | API 对照 | rp2350 | Flash 读写与擦除：Flash 寿命与数据保持 | RP2350 API 对照速查表：Flash 寿命与数据保持（Raspberry Pi Pico 2 · R07-001） |
| [r07-rp2350-api-002.md](./r07-rp2350-api-002.md) | API 对照 | rp2350 | EEPROM/NVS 配置存储：配置区对齐与填充 | RP2350 API 对照速查表：配置区对齐与填充（Raspberry Pi Pico 2 W · R07-002） |
| [r07-rp2350-api-003.md](./r07-rp2350-api-003.md) | API 对照 | rp2350 | OTA/DFU/IAP 固件升级：升级日志与上报 | RP2350 API 对照速查表：升级日志与上报（RP2350-Zero · R07-003） |
| [r07-rp2350-api-004.md](./r07-rp2350-api-004.md) | API 对照 | rp2350 | 分区表与启动布局：FATFS 分区对齐 | RP2350 API 对照速查表：FATFS 分区对齐（Adafruit Feather RP2350 · R07-004） |
| [r07-rp2350-api-005.md](./r07-rp2350-api-005.md) | API 对照 | rp2350 | 文件系统与掉电一致性：文件系统日志模式 | RP2350 API 对照速查表：文件系统日志模式（Pimoroni Pico Plus 2 · R07-005） |
| [r07-rp2350-api-006.md](./r07-rp2350-api-006.md) | API 对照 | rp2350 | Flash 读写与擦除：外部 Flash 供电与去耦 | RP2350 API 对照速查表：外部 Flash 供电与去耦（Raspberry Pi Pico 2 · R07-006） |
| [r07-rp2350-api-007.md](./r07-rp2350-api-007.md) | API 对照 | rp2350 | EEPROM/NVS 配置存储：OTP 配置与密钥 | RP2350 API 对照速查表：OTP 配置与密钥（Raspberry Pi Pico 2 W · R07-007） |
| [r07-rp2350-porting-001.md](./r07-rp2350-porting-001.md) | 移植/验证 | rp2350 | OTA/DFU/IAP 固件升级：密文固件与解密 | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——密文固件与解密（STM32F4 → RP2350 · R07-001） |
| [r07-rp2350-porting-002.md](./r07-rp2350-porting-002.md) | 移植/验证 | rp2350 | 分区表与启动布局：分区表文件与链接脚本 | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——分区表文件与链接脚本（nRF52 → RP2350 · R07-002） |
| [r07-rp2350-porting-003.md](./r07-rp2350-porting-003.md) | 移植/验证 | rp2350 | 文件系统与掉电一致性：分区格式化 | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——分区格式化（nRF52 → RP2350 · R07-003） |
| [r07-rp2350-porting-004.md](./r07-rp2350-porting-004.md) | 移植/验证 | rp2350 | Flash 读写与擦除：量产烧录与校验 | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——量产烧录与校验（STM32F4 → RP2350 · R07-004） |
| [r07-rp2350-porting-005.md](./r07-rp2350-porting-005.md) | 移植/验证 | rp2350 | EEPROM/NVS 配置存储：配置回滚与默认值 | RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——配置回滚与默认值（ESP32-S3 → RP2350 · R07-005） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 250 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 3 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 50 |
| 音频接口与采集（`i2s-audio`） | 50 |
| 摄像头采集与接口（`camera`） | 52 |
| 显示接口与图形（`display`） | 50 |
| 边缘 AI 推理与加速（`edge-ai`） | 48 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rp2040 | 150 | 引脚映射 33、外设/寄存器 27、模块接线 18、工具链命令 24、错误码 18、API 对照 18、移植/验证 12 |
| rp2350 | 60 | 引脚映射 13、外设/寄存器 11、模块接线 7、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| rp2040-rp2350-cross | 40 | 引脚映射 9、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-rp2040-pinout-001.md](./r08-rp2040-pinout-001.md) | 引脚映射 | rp2040 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | RP2040 引脚映射速查表：SPI 屏片选与 DC 时序（Raspberry Pi Pico · R08-001） |
| [r08-rp2040-pinout-002.md](./r08-rp2040-pinout-002.md) | 引脚映射 | rp2040 | 音频接口与采集：I2S 主从时钟与采样率 | RP2040 引脚映射速查表：I2S 主从时钟与采样率（Raspberry Pi Pico W · R08-002） |
| [r08-rp2040-pinout-003.md](./r08-rp2040-pinout-003.md) | 引脚映射 | rp2040 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | RP2040 引脚映射速查表：SPI/UART 摄像头模块时序（Pico WH · R08-003） |
| [r08-rp2040-pinout-004.md](./r08-rp2040-pinout-004.md) | 引脚映射 | rp2040 | 显示接口与图形：小尺寸 SPI 屏行场同步 | RP2040 引脚映射速查表：小尺寸 SPI 屏行场同步（RP2040-Zero · R08-004） |
| [r08-rp2040-pinout-005.md](./r08-rp2040-pinout-005.md) | 引脚映射 | rp2040 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | RP2040 引脚映射速查表：TinyML 模型量化 int8（XIAO RP2040 · R08-005） |
| [r08-rp2040-pinout-006.md](./r08-rp2040-pinout-006.md) | 引脚映射 | rp2040 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | RP2040 引脚映射速查表：SPI 时钟频率与刷新率（Adafruit Feather RP2040 · R08-006） |
| [r08-rp2040-pinout-007.md](./r08-rp2040-pinout-007.md) | 引脚映射 | rp2040 | 音频接口与采集：I2S 位深与帧格式 | RP2040 引脚映射速查表：I2S 位深与帧格式（Raspberry Pi Pico · R08-007） |
| [r08-rp2040-pinout-008.md](./r08-rp2040-pinout-008.md) | 引脚映射 | rp2040 | 摄像头采集与接口：摄像头串口链路 通道与速率 | RP2040 引脚映射速查表：摄像头串口链路 通道与速率（Raspberry Pi Pico W · R08-008） |
| [r08-rp2040-pinout-009.md](./r08-rp2040-pinout-009.md) | 引脚映射 | rp2040 | 显示接口与图形：SPI 屏初始化与通道核对 | RP2040 引脚映射速查表：SPI 屏初始化与通道核对（Pico WH · R08-009） |
| [r08-rp2040-pinout-010.md](./r08-rp2040-pinout-010.md) | 引脚映射 | rp2040 | 边缘 AI 推理与加速：模型算子与内存规划 | RP2040 引脚映射速查表：模型算子与内存规划（RP2040-Zero · R08-010） |
| [r08-rp2040-pinout-011.md](./r08-rp2040-pinout-011.md) | 引脚映射 | rp2040 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | RP2040 引脚映射速查表：I2C OLED 地址与页刷新（XIAO RP2040 · R08-011） |
| [r08-rp2040-pinout-012.md](./r08-rp2040-pinout-012.md) | 引脚映射 | rp2040 | 音频接口与采集：I2S DMA 循环缓冲 | RP2040 引脚映射速查表：I2S DMA 循环缓冲（Adafruit Feather RP2040 · R08-012） |
| [r08-rp2040-pinout-013.md](./r08-rp2040-pinout-013.md) | 引脚映射 | rp2040 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | RP2040 引脚映射速查表：摄像头 I2C 配置寄存器（Raspberry Pi Pico · R08-013） |
| [r08-rp2040-pinout-014.md](./r08-rp2040-pinout-014.md) | 引脚映射 | rp2040 | 显示接口与图形：SPI 屏与排线 | RP2040 引脚映射速查表：SPI 屏与排线（Raspberry Pi Pico W · R08-014） |
| [r08-rp2040-pinout-015.md](./r08-rp2040-pinout-015.md) | 引脚映射 | rp2040 | 边缘 AI 推理与加速：Tensor Arena 大小估算 | RP2040 引脚映射速查表：Tensor Arena 大小估算（Pico WH · R08-015） |
| [r08-rp2040-pinout-016.md](./r08-rp2040-pinout-016.md) | 引脚映射 | rp2040 | SPI/I2C 屏与触摸：字库与位图存储布局 | RP2040 引脚映射速查表：字库与位图存储布局（RP2040-Zero · R08-016） |
| [r08-rp2040-pinout-017.md](./r08-rp2040-pinout-017.md) | 引脚映射 | rp2040 | 音频接口与采集：数字麦克风 I2S 采集 | RP2040 引脚映射速查表：数字麦克风 I2S 采集（XIAO RP2040 · R08-017） |
| [r08-rp2040-pinout-018.md](./r08-rp2040-pinout-018.md) | 引脚映射 | rp2040 | 摄像头采集与接口：摄像头模块时钟与帧同步 | RP2040 引脚映射速查表：摄像头模块时钟与帧同步（Adafruit Feather RP2040 · R08-018） |
| [r08-rp2040-pinout-019.md](./r08-rp2040-pinout-019.md) | 引脚映射 | rp2040 | 显示接口与图形：小屏显示输出配置 | RP2040 引脚映射速查表：小屏显示输出配置（Raspberry Pi Pico · R08-019） |
| [r08-rp2040-pinout-020.md](./r08-rp2040-pinout-020.md) | 引脚映射 | rp2040 | 边缘 AI 推理与加速：推理时延测量 | RP2040 引脚映射速查表：推理时延测量（Raspberry Pi Pico W · R08-020） |
| [r08-rp2040-pinout-021.md](./r08-rp2040-pinout-021.md) | 引脚映射 | rp2040 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | RP2040 引脚映射速查表：LVGL 缓冲与刷新区域（Pico WH · R08-021） |
| [r08-rp2040-pinout-022.md](./r08-rp2040-pinout-022.md) | 引脚映射 | rp2040 | 音频接口与采集：I2S 与 I2S 接口差异 | RP2040 引脚映射速查表：I2S 与 I2S 接口差异（RP2040-Zero · R08-022） |
| [r08-rp2040-pinout-023.md](./r08-rp2040-pinout-023.md) | 引脚映射 | rp2040 | 摄像头采集与接口：帧缓冲与 DMA 采集 | RP2040 引脚映射速查表：帧缓冲与 DMA 采集（XIAO RP2040 · R08-023） |
| [r08-rp2040-pinout-024.md](./r08-rp2040-pinout-024.md) | 引脚映射 | rp2040 | 显示接口与图形：显示图层与窗口裁剪 | RP2040 引脚映射速查表：显示图层与窗口裁剪（Adafruit Feather RP2040 · R08-024） |
| [r08-rp2040-pinout-025.md](./r08-rp2040-pinout-025.md) | 引脚映射 | rp2040 | 边缘 AI 推理与加速：摄像头推理流水线 | RP2040 引脚映射速查表：摄像头推理流水线（Raspberry Pi Pico · R08-025） |
| [r08-rp2040-pinout-026.md](./r08-rp2040-pinout-026.md) | 引脚映射 | rp2040 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | RP2040 引脚映射速查表：触摸 I2C 读取与坐标校准（Raspberry Pi Pico W · R08-026） |
| [r08-rp2040-pinout-027.md](./r08-rp2040-pinout-027.md) | 引脚映射 | rp2040 | 音频接口与采集：PWM 音频与低通滤波 | RP2040 引脚映射速查表：PWM 音频与低通滤波（Pico WH · R08-027） |
| [r08-rp2040-pinout-028.md](./r08-rp2040-pinout-028.md) | 引脚映射 | rp2040 | 摄像头采集与接口：JPEG 帧获取与解码 | RP2040 引脚映射速查表：JPEG 帧获取与解码（RP2040-Zero · R08-028） |
| [r08-rp2040-pinout-029.md](./r08-rp2040-pinout-029.md) | 引脚映射 | rp2040 | 显示接口与图形：DMA/CPU 图形填充 | RP2040 引脚映射速查表：DMA/CPU 图形填充（XIAO RP2040 · R08-029） |
| [r08-rp2040-pinout-030.md](./r08-rp2040-pinout-030.md) | 引脚映射 | rp2040 | 边缘 AI 推理与加速：TinyML 算子适配 | RP2040 引脚映射速查表：TinyML 算子适配（Adafruit Feather RP2040 · R08-030） |
| [r08-rp2040-pinout-031.md](./r08-rp2040-pinout-031.md) | 引脚映射 | rp2040 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | RP2040 引脚映射速查表：背光 PWM 调光频率（Raspberry Pi Pico · R08-031） |
| [r08-rp2040-pinout-032.md](./r08-rp2040-pinout-032.md) | 引脚映射 | rp2040 | 音频接口与采集：ADC 麦克风采样与偏置 | RP2040 引脚映射速查表：ADC 麦克风采样与偏置（Raspberry Pi Pico W · R08-032） |
| [r08-rp2040-pinout-033.md](./r08-rp2040-pinout-033.md) | 引脚映射 | rp2040 | 摄像头采集与接口：自动曝光与白平衡 | RP2040 引脚映射速查表：自动曝光与白平衡（Pico WH · R08-033） |
| [r08-rp2040-periph-001.md](./r08-rp2040-periph-001.md) | 外设/寄存器 | rp2040 | 摄像头采集与接口：摄像头模块时钟与帧同步 | RP2040 外设/寄存器速查表：摄像头模块时钟与帧同步（Raspberry Pi Pico W · R08-001） |
| [r08-rp2040-periph-002.md](./r08-rp2040-periph-002.md) | 外设/寄存器 | rp2040 | 显示接口与图形：小屏显示输出配置 | RP2040 外设/寄存器速查表：小屏显示输出配置（Pico WH · R08-002） |
| [r08-rp2040-periph-003.md](./r08-rp2040-periph-003.md) | 外设/寄存器 | rp2040 | 边缘 AI 推理与加速：推理时延测量 | RP2040 外设/寄存器速查表：推理时延测量（RP2040-Zero · R08-003） |
| [r08-rp2040-periph-004.md](./r08-rp2040-periph-004.md) | 外设/寄存器 | rp2040 | SPI/I2C 屏与触摸：字库与位图存储布局 | RP2040 外设/寄存器速查表：字库与位图存储布局（XIAO RP2040 · R08-004） |
| [r08-rp2040-periph-005.md](./r08-rp2040-periph-005.md) | 外设/寄存器 | rp2040 | 音频接口与采集：数字麦克风 I2S 采集 | RP2040 外设/寄存器速查表：数字麦克风 I2S 采集（Adafruit Feather RP2040 · R08-005） |
| [r08-rp2040-periph-006.md](./r08-rp2040-periph-006.md) | 外设/寄存器 | rp2040 | 摄像头采集与接口：帧缓冲与 DMA 采集 | RP2040 外设/寄存器速查表：帧缓冲与 DMA 采集（Raspberry Pi Pico · R08-006） |
| [r08-rp2040-periph-007.md](./r08-rp2040-periph-007.md) | 外设/寄存器 | rp2040 | 显示接口与图形：显示图层与窗口裁剪 | RP2040 外设/寄存器速查表：显示图层与窗口裁剪（Raspberry Pi Pico W · R08-007） |
| [r08-rp2040-periph-008.md](./r08-rp2040-periph-008.md) | 外设/寄存器 | rp2040 | 边缘 AI 推理与加速：摄像头推理流水线 | RP2040 外设/寄存器速查表：摄像头推理流水线（Pico WH · R08-008） |
| [r08-rp2040-periph-009.md](./r08-rp2040-periph-009.md) | 外设/寄存器 | rp2040 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | RP2040 外设/寄存器速查表：LVGL 缓冲与刷新区域（RP2040-Zero · R08-009） |
| [r08-rp2040-periph-010.md](./r08-rp2040-periph-010.md) | 外设/寄存器 | rp2040 | 音频接口与采集：I2S 与 I2S 接口差异 | RP2040 外设/寄存器速查表：I2S 与 I2S 接口差异（XIAO RP2040 · R08-010） |
| [r08-rp2040-periph-011.md](./r08-rp2040-periph-011.md) | 外设/寄存器 | rp2040 | 摄像头采集与接口：JPEG 帧获取与解码 | RP2040 外设/寄存器速查表：JPEG 帧获取与解码（Adafruit Feather RP2040 · R08-011） |
| [r08-rp2040-periph-012.md](./r08-rp2040-periph-012.md) | 外设/寄存器 | rp2040 | 显示接口与图形：DMA/CPU 图形填充 | RP2040 外设/寄存器速查表：DMA/CPU 图形填充（Raspberry Pi Pico · R08-012） |
| [r08-rp2040-periph-013.md](./r08-rp2040-periph-013.md) | 外设/寄存器 | rp2040 | 边缘 AI 推理与加速：TinyML 算子适配 | RP2040 外设/寄存器速查表：TinyML 算子适配（Raspberry Pi Pico W · R08-013） |
| [r08-rp2040-periph-014.md](./r08-rp2040-periph-014.md) | 外设/寄存器 | rp2040 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | RP2040 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Pico WH · R08-014） |
| [r08-rp2040-periph-015.md](./r08-rp2040-periph-015.md) | 外设/寄存器 | rp2040 | 音频接口与采集：PWM 音频与低通滤波 | RP2040 外设/寄存器速查表：PWM 音频与低通滤波（RP2040-Zero · R08-015） |
| [r08-rp2040-periph-016.md](./r08-rp2040-periph-016.md) | 外设/寄存器 | rp2040 | 摄像头采集与接口：自动曝光与白平衡 | RP2040 外设/寄存器速查表：自动曝光与白平衡（XIAO RP2040 · R08-016） |
| [r08-rp2040-periph-017.md](./r08-rp2040-periph-017.md) | 外设/寄存器 | rp2040 | 显示接口与图形：帧缓冲双缓冲与撕裂 | RP2040 外设/寄存器速查表：帧缓冲双缓冲与撕裂（Adafruit Feather RP2040 · R08-017） |
| [r08-rp2040-periph-018.md](./r08-rp2040-periph-018.md) | 外设/寄存器 | rp2040 | 边缘 AI 推理与加速：CPU/TinyML 推理 | RP2040 外设/寄存器速查表：CPU/TinyML 推理（Raspberry Pi Pico · R08-018） |
| [r08-rp2040-periph-019.md](./r08-rp2040-periph-019.md) | 外设/寄存器 | rp2040 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | RP2040 外设/寄存器速查表：背光 PWM 调光频率（Raspberry Pi Pico W · R08-019） |
| [r08-rp2040-periph-020.md](./r08-rp2040-periph-020.md) | 外设/寄存器 | rp2040 | 音频接口与采集：ADC 麦克风采样与偏置 | RP2040 外设/寄存器速查表：ADC 麦克风采样与偏置（Pico WH · R08-020） |
| [r08-rp2040-periph-021.md](./r08-rp2040-periph-021.md) | 外设/寄存器 | rp2040 | 摄像头采集与接口：摄像头分辨率与帧率 | RP2040 外设/寄存器速查表：摄像头分辨率与帧率（RP2040-Zero · R08-021） |
| [r08-rp2040-periph-022.md](./r08-rp2040-periph-022.md) | 外设/寄存器 | rp2040 | 显示接口与图形：SPI 时钟与刷新率 | RP2040 外设/寄存器速查表：SPI 时钟与刷新率（XIAO RP2040 · R08-022） |
| [r08-rp2040-periph-023.md](./r08-rp2040-periph-023.md) | 外设/寄存器 | rp2040 | 边缘 AI 推理与加速：模型转换与校准集 | RP2040 外设/寄存器速查表：模型转换与校准集（Adafruit Feather RP2040 · R08-023） |
| [r08-rp2040-periph-024.md](./r08-rp2040-periph-024.md) | 外设/寄存器 | rp2040 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | RP2040 外设/寄存器速查表：SPI 屏初始化序列（Raspberry Pi Pico · R08-024） |
| [r08-rp2040-periph-025.md](./r08-rp2040-periph-025.md) | 外设/寄存器 | rp2040 | 音频接口与采集：DAC 与功放使能时序 | RP2040 外设/寄存器速查表：DAC 与功放使能时序（Raspberry Pi Pico W · R08-025） |
| [r08-rp2040-periph-026.md](./r08-rp2040-periph-026.md) | 外设/寄存器 | rp2040 | 摄像头采集与接口：镜头对焦与 IR-CUT | RP2040 外设/寄存器速查表：镜头对焦与 IR-CUT（Pico WH · R08-026） |
| [r08-rp2040-periph-027.md](./r08-rp2040-periph-027.md) | 外设/寄存器 | rp2040 | 显示接口与图形：背光升压与恒流 | RP2040 外设/寄存器速查表：背光升压与恒流（RP2040-Zero · R08-027） |
| [r08-rp2040-wiring-001.md](./r08-rp2040-wiring-001.md) | 模块接线 | rp2040 | 边缘 AI 推理与加速：CPU/TinyML 推理 | RP2040 模块接线速查表：CPU/TinyML 推理（Pico WH · R08-001） |
| [r08-rp2040-wiring-002.md](./r08-rp2040-wiring-002.md) | 模块接线 | rp2040 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | RP2040 模块接线速查表：背光 PWM 调光频率（RP2040-Zero · R08-002） |
| [r08-rp2040-wiring-003.md](./r08-rp2040-wiring-003.md) | 模块接线 | rp2040 | 音频接口与采集：ADC 麦克风采样与偏置 | RP2040 模块接线速查表：ADC 麦克风采样与偏置（XIAO RP2040 · R08-003） |
| [r08-rp2040-wiring-004.md](./r08-rp2040-wiring-004.md) | 模块接线 | rp2040 | 摄像头采集与接口：自动曝光与白平衡 | RP2040 模块接线速查表：自动曝光与白平衡（Adafruit Feather RP2040 · R08-004） |
| [r08-rp2040-wiring-005.md](./r08-rp2040-wiring-005.md) | 模块接线 | rp2040 | 显示接口与图形：帧缓冲双缓冲与撕裂 | RP2040 模块接线速查表：帧缓冲双缓冲与撕裂（Raspberry Pi Pico · R08-005） |
| [r08-rp2040-wiring-006.md](./r08-rp2040-wiring-006.md) | 模块接线 | rp2040 | 边缘 AI 推理与加速：模型转换与校准集 | RP2040 模块接线速查表：模型转换与校准集（Raspberry Pi Pico W · R08-006） |
| [r08-rp2040-wiring-007.md](./r08-rp2040-wiring-007.md) | 模块接线 | rp2040 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | RP2040 模块接线速查表：SPI 屏初始化序列（Pico WH · R08-007） |
| [r08-rp2040-wiring-008.md](./r08-rp2040-wiring-008.md) | 模块接线 | rp2040 | 音频接口与采集：DAC 与功放使能时序 | RP2040 模块接线速查表：DAC 与功放使能时序（RP2040-Zero · R08-008） |
| [r08-rp2040-wiring-009.md](./r08-rp2040-wiring-009.md) | 模块接线 | rp2040 | 摄像头采集与接口：摄像头分辨率与帧率 | RP2040 模块接线速查表：摄像头分辨率与帧率（XIAO RP2040 · R08-009） |
| [r08-rp2040-wiring-010.md](./r08-rp2040-wiring-010.md) | 模块接线 | rp2040 | 显示接口与图形：SPI 时钟与刷新率 | RP2040 模块接线速查表：SPI 时钟与刷新率（Adafruit Feather RP2040 · R08-010） |
| [r08-rp2040-wiring-011.md](./r08-rp2040-wiring-011.md) | 模块接线 | rp2040 | 边缘 AI 推理与加速：NMS 后处理 | RP2040 模块接线速查表：NMS 后处理（Raspberry Pi Pico · R08-011） |
| [r08-rp2040-wiring-012.md](./r08-rp2040-wiring-012.md) | 模块接线 | rp2040 | SPI/I2C 屏与触摸：局部刷新与全屏刷新取舍 | RP2040 模块接线速查表：局部刷新与全屏刷新取舍（Raspberry Pi Pico W · R08-012） |
| [r08-rp2040-wiring-013.md](./r08-rp2040-wiring-013.md) | 模块接线 | rp2040 | 音频接口与采集：D 类功放底噪与布局 | RP2040 模块接线速查表：D 类功放底噪与布局（Pico WH · R08-013） |
| [r08-rp2040-wiring-014.md](./r08-rp2040-wiring-014.md) | 模块接线 | rp2040 | 摄像头采集与接口：镜头对焦与 IR-CUT | RP2040 模块接线速查表：镜头对焦与 IR-CUT（RP2040-Zero · R08-014） |
| [r08-rp2040-wiring-015.md](./r08-rp2040-wiring-015.md) | 模块接线 | rp2040 | 显示接口与图形：背光升压与恒流 | RP2040 模块接线速查表：背光升压与恒流（XIAO RP2040 · R08-015） |
| [r08-rp2040-wiring-016.md](./r08-rp2040-wiring-016.md) | 模块接线 | rp2040 | 边缘 AI 推理与加速：关键词唤醒 KWS | RP2040 模块接线速查表：关键词唤醒 KWS（Adafruit Feather RP2040 · R08-016） |
| [r08-rp2040-wiring-017.md](./r08-rp2040-wiring-017.md) | 模块接线 | rp2040 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | RP2040 模块接线速查表：SPI 屏 DMA 刷新（Raspberry Pi Pico · R08-017） |
| [r08-rp2040-wiring-018.md](./r08-rp2040-wiring-018.md) | 模块接线 | rp2040 | 音频接口与采集：音频采样率换算 | RP2040 模块接线速查表：音频采样率换算（Raspberry Pi Pico W · R08-018） |
| [r08-rp2040-toolchain-001.md](./r08-rp2040-toolchain-001.md) | 工具链命令 | rp2040 | 音频接口与采集：音频采样率换算 | RP2040 工具链命令速查表：音频采样率换算（RP2040-Zero · R08-001） |
| [r08-rp2040-toolchain-002.md](./r08-rp2040-toolchain-002.md) | 工具链命令 | rp2040 | 摄像头采集与接口：摄像头供电与去耦 | RP2040 工具链命令速查表：摄像头供电与去耦（XIAO RP2040 · R08-002） |
| [r08-rp2040-toolchain-003.md](./r08-rp2040-toolchain-003.md) | 工具链命令 | rp2040 | 显示接口与图形：显示电源上电时序 | RP2040 工具链命令速查表：显示电源上电时序（Adafruit Feather RP2040 · R08-003） |
| [r08-rp2040-toolchain-004.md](./r08-rp2040-toolchain-004.md) | 工具链命令 | rp2040 | 边缘 AI 推理与加速：关键词唤醒 KWS | RP2040 工具链命令速查表：关键词唤醒 KWS（Raspberry Pi Pico · R08-004） |
| [r08-rp2040-toolchain-005.md](./r08-rp2040-toolchain-005.md) | 工具链命令 | rp2040 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | RP2040 工具链命令速查表：SPI 屏 DMA 刷新（Raspberry Pi Pico W · R08-005） |
| [r08-rp2040-toolchain-006.md](./r08-rp2040-toolchain-006.md) | 工具链命令 | rp2040 | 音频接口与采集：音频缓冲欠载处理 | RP2040 工具链命令速查表：音频缓冲欠载处理（Pico WH · R08-006） |
| [r08-rp2040-toolchain-007.md](./r08-rp2040-toolchain-007.md) | 工具链命令 | rp2040 | 摄像头采集与接口：排线长度与信号完整性 | RP2040 工具链命令速查表：排线长度与信号完整性（RP2040-Zero · R08-007） |
| [r08-rp2040-toolchain-008.md](./r08-rp2040-toolchain-008.md) | 工具链命令 | rp2040 | 显示接口与图形：屏初始化命令序列 | RP2040 工具链命令速查表：屏初始化命令序列（XIAO RP2040 · R08-008） |
| [r08-rp2040-toolchain-009.md](./r08-rp2040-toolchain-009.md) | 工具链命令 | rp2040 | 边缘 AI 推理与加速：视觉唤醒词 | RP2040 工具链命令速查表：视觉唤醒词（Adafruit Feather RP2040 · R08-009） |
| [r08-rp2040-toolchain-010.md](./r08-rp2040-toolchain-010.md) | 工具链命令 | rp2040 | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | RP2040 工具链命令速查表：显示屏排线与电平匹配（Raspberry Pi Pico · R08-010） |
| [r08-rp2040-toolchain-011.md](./r08-rp2040-toolchain-011.md) | 工具链命令 | rp2040 | 音频接口与采集：音量调节与限幅 | RP2040 工具链命令速查表：音量调节与限幅（Raspberry Pi Pico W · R08-011） |
| [r08-rp2040-toolchain-012.md](./r08-rp2040-toolchain-012.md) | 工具链命令 | rp2040 | 摄像头采集与接口：串口/SPI 帧协议解析 | RP2040 工具链命令速查表：串口/SPI 帧协议解析（Pico WH · R08-012） |
| [r08-rp2040-toolchain-013.md](./r08-rp2040-toolchain-013.md) | 工具链命令 | rp2040 | 显示接口与图形：显示旋转与镜像 | RP2040 工具链命令速查表：显示旋转与镜像（RP2040-Zero · R08-013） |
| [r08-rp2040-toolchain-014.md](./r08-rp2040-toolchain-014.md) | 工具链命令 | rp2040 | 边缘 AI 推理与加速：模型剪枝与蒸馏 | RP2040 工具链命令速查表：模型剪枝与蒸馏（XIAO RP2040 · R08-014） |
| [r08-rp2040-toolchain-015.md](./r08-rp2040-toolchain-015.md) | 工具链命令 | rp2040 | SPI/I2C 屏与触摸：屏幕供电与去耦 | RP2040 工具链命令速查表：屏幕供电与去耦（Adafruit Feather RP2040 · R08-015） |
| [r08-rp2040-toolchain-016.md](./r08-rp2040-toolchain-016.md) | 工具链命令 | rp2040 | 音频接口与采集：音频回环测试方法 | RP2040 工具链命令速查表：音频回环测试方法（Raspberry Pi Pico · R08-016） |
| [r08-rp2040-toolchain-017.md](./r08-rp2040-toolchain-017.md) | 工具链命令 | rp2040 | 摄像头采集与接口：摄像头帧丢弃排查 | RP2040 工具链命令速查表：摄像头帧丢弃排查（Raspberry Pi Pico W · R08-017） |
| [r08-rp2040-toolchain-018.md](./r08-rp2040-toolchain-018.md) | 工具链命令 | rp2040 | 显示接口与图形：窗口叠加与透明色 | RP2040 工具链命令速查表：窗口叠加与透明色（Pico WH · R08-018） |
| [r08-rp2040-toolchain-019.md](./r08-rp2040-toolchain-019.md) | 工具链命令 | rp2040 | 边缘 AI 推理与加速：内存带宽与推理 | RP2040 工具链命令速查表：内存带宽与推理（RP2040-Zero · R08-019） |
| [r08-rp2040-toolchain-020.md](./r08-rp2040-toolchain-020.md) | 工具链命令 | rp2040 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | RP2040 工具链命令速查表：RGB565 颜色格式转换（XIAO RP2040 · R08-020） |
| [r08-rp2040-toolchain-021.md](./r08-rp2040-toolchain-021.md) | 工具链命令 | rp2040 | 音频接口与采集：I2S 引脚复用核对 | RP2040 工具链命令速查表：I2S 引脚复用核对（Adafruit Feather RP2040 · R08-021） |
| [r08-rp2040-toolchain-022.md](./r08-rp2040-toolchain-022.md) | 工具链命令 | rp2040 | 摄像头采集与接口：图像旋转与裁剪 | RP2040 工具链命令速查表：图像旋转与裁剪（Raspberry Pi Pico · R08-022） |
| [r08-rp2040-toolchain-023.md](./r08-rp2040-toolchain-023.md) | 工具链命令 | rp2040 | 显示接口与图形：显示色彩格式与色深 | RP2040 工具链命令速查表：显示色彩格式与色深（Raspberry Pi Pico W · R08-023） |
| [r08-rp2040-toolchain-024.md](./r08-rp2040-toolchain-024.md) | 工具链命令 | rp2040 | 边缘 AI 推理与加速：双缓冲采集推理 | RP2040 工具链命令速查表：双缓冲采集推理（Pico WH · R08-024） |
| [r08-rp2040-error-001.md](./r08-rp2040-error-001.md) | 错误码 | rp2040 | 显示接口与图形：窗口叠加与透明色 | RP2040 错误码速查表：窗口叠加与透明色（XIAO RP2040 · R08-001） |
| [r08-rp2040-error-002.md](./r08-rp2040-error-002.md) | 错误码 | rp2040 | 边缘 AI 推理与加速：内存带宽与推理 | RP2040 错误码速查表：内存带宽与推理（Adafruit Feather RP2040 · R08-002） |
| [r08-rp2040-error-003.md](./r08-rp2040-error-003.md) | 错误码 | rp2040 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | RP2040 错误码速查表：RGB565 颜色格式转换（Raspberry Pi Pico · R08-003） |
| [r08-rp2040-error-004.md](./r08-rp2040-error-004.md) | 错误码 | rp2040 | 音频接口与采集：音频回环测试方法 | RP2040 错误码速查表：音频回环测试方法（Raspberry Pi Pico W · R08-004） |
| [r08-rp2040-error-005.md](./r08-rp2040-error-005.md) | 错误码 | rp2040 | 摄像头采集与接口：摄像头帧丢弃排查 | RP2040 错误码速查表：摄像头帧丢弃排查（Pico WH · R08-005） |
| [r08-rp2040-error-006.md](./r08-rp2040-error-006.md) | 错误码 | rp2040 | 显示接口与图形：显示色彩格式与色深 | RP2040 错误码速查表：显示色彩格式与色深（RP2040-Zero · R08-006） |
| [r08-rp2040-error-007.md](./r08-rp2040-error-007.md) | 错误码 | rp2040 | 边缘 AI 推理与加速：双缓冲采集推理 | RP2040 错误码速查表：双缓冲采集推理（XIAO RP2040 · R08-007） |
| [r08-rp2040-error-008.md](./r08-rp2040-error-008.md) | 错误码 | rp2040 | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | RP2040 错误码速查表：SPI 屏双缓冲与撕裂（Adafruit Feather RP2040 · R08-008） |
| [r08-rp2040-error-009.md](./r08-rp2040-error-009.md) | 错误码 | rp2040 | 音频接口与采集：I2S 引脚复用核对 | RP2040 错误码速查表：I2S 引脚复用核对（Raspberry Pi Pico · R08-009） |
| [r08-rp2040-error-010.md](./r08-rp2040-error-010.md) | 错误码 | rp2040 | 摄像头采集与接口：图像旋转与裁剪 | RP2040 错误码速查表：图像旋转与裁剪（Raspberry Pi Pico W · R08-010） |
| [r08-rp2040-error-011.md](./r08-rp2040-error-011.md) | 错误码 | rp2040 | 显示接口与图形：帧缓冲内存预算 | RP2040 错误码速查表：帧缓冲内存预算（Pico WH · R08-011） |
| [r08-rp2040-error-012.md](./r08-rp2040-error-012.md) | 错误码 | rp2040 | 边缘 AI 推理与加速：模型版本与校验 | RP2040 错误码速查表：模型版本与校验（RP2040-Zero · R08-012） |
| [r08-rp2040-error-013.md](./r08-rp2040-error-013.md) | 错误码 | rp2040 | SPI/I2C 屏与触摸：触摸中断与去抖 | RP2040 错误码速查表：触摸中断与去抖（XIAO RP2040 · R08-013） |
| [r08-rp2040-error-014.md](./r08-rp2040-error-014.md) | 错误码 | rp2040 | 音频接口与采集：MCLK/BCLK 时钟配置 | RP2040 错误码速查表：MCLK/BCLK 时钟配置（Adafruit Feather RP2040 · R08-014） |
| [r08-rp2040-error-015.md](./r08-rp2040-error-015.md) | 错误码 | rp2040 | 摄像头采集与接口：摄像头多路复用 | RP2040 错误码速查表：摄像头多路复用（Raspberry Pi Pico · R08-015） |
| [r08-rp2040-error-016.md](./r08-rp2040-error-016.md) | 错误码 | rp2040 | 显示接口与图形：图形显示管线 | RP2040 错误码速查表：图形显示管线（Raspberry Pi Pico W · R08-016） |
| [r08-rp2040-error-017.md](./r08-rp2040-error-017.md) | 错误码 | rp2040 | 边缘 AI 推理与加速：推理功耗与散热 | RP2040 错误码速查表：推理功耗与散热（Pico WH · R08-017） |
| [r08-rp2040-error-018.md](./r08-rp2040-error-018.md) | 错误码 | rp2040 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | RP2040 错误码速查表：OLED 对比度与偏压设置（RP2040-Zero · R08-018） |
| [r08-rp2040-api-001.md](./r08-rp2040-api-001.md) | API 对照 | rp2040 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | RP2040 API 对照速查表：OLED 对比度与偏压设置（Adafruit Feather RP2040 · R08-001） |
| [r08-rp2040-api-002.md](./r08-rp2040-api-002.md) | API 对照 | rp2040 | 音频接口与采集：麦克风增益与高通滤波 | RP2040 API 对照速查表：麦克风增益与高通滤波（Raspberry Pi Pico · R08-002） |
| [r08-rp2040-api-003.md](./r08-rp2040-api-003.md) | API 对照 | rp2040 | 摄像头采集与接口：摄像头时钟干扰 | RP2040 API 对照速查表：摄像头时钟干扰（Raspberry Pi Pico W · R08-003） |
| [r08-rp2040-api-004.md](./r08-rp2040-api-004.md) | API 对照 | rp2040 | 显示接口与图形：图形显示管线 | RP2040 API 对照速查表：图形显示管线（Pico WH · R08-004） |
| [r08-rp2040-api-005.md](./r08-rp2040-api-005.md) | API 对照 | rp2040 | 边缘 AI 推理与加速：推理功耗与散热 | RP2040 API 对照速查表：推理功耗与散热（RP2040-Zero · R08-005） |
| [r08-rp2040-api-006.md](./r08-rp2040-api-006.md) | API 对照 | rp2040 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | RP2040 API 对照速查表：TFT 复位与上电时序（XIAO RP2040 · R08-006） |
| [r08-rp2040-api-007.md](./r08-rp2040-api-007.md) | API 对照 | rp2040 | 音频接口与采集：麦克风偏置与隔直电容 | RP2040 API 对照速查表：麦克风偏置与隔直电容（Adafruit Feather RP2040 · R08-007） |
| [r08-rp2040-api-008.md](./r08-rp2040-api-008.md) | API 对照 | rp2040 | 摄像头采集与接口：图像格式 RGB/YUV | RP2040 API 对照速查表：图像格式 RGB/YUV（Raspberry Pi Pico · R08-008） |
| [r08-rp2040-api-009.md](./r08-rp2040-api-009.md) | API 对照 | rp2040 | 显示接口与图形：显示图案与刷新调试 | RP2040 API 对照速查表：显示图案与刷新调试（Raspberry Pi Pico W · R08-009） |
| [r08-rp2040-api-010.md](./r08-rp2040-api-010.md) | API 对照 | rp2040 | 边缘 AI 推理与加速：量化误差评估 | RP2040 API 对照速查表：量化误差评估（Pico WH · R08-010） |
| [r08-rp2040-api-011.md](./r08-rp2040-api-011.md) | API 对照 | rp2040 | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | RP2040 API 对照速查表：SPI 屏窗口裁剪（RP2040-Zero · R08-011） |
| [r08-rp2040-api-012.md](./r08-rp2040-api-012.md) | API 对照 | rp2040 | 音频接口与采集：扬声器功率与阻抗匹配 | RP2040 API 对照速查表：扬声器功率与阻抗匹配（XIAO RP2040 · R08-012） |
| [r08-rp2040-api-013.md](./r08-rp2040-api-013.md) | API 对照 | rp2040 | 摄像头采集与接口：低照度与补光 | RP2040 API 对照速查表：低照度与补光（Adafruit Feather RP2040 · R08-013） |
| [r08-rp2040-api-014.md](./r08-rp2040-api-014.md) | API 对照 | rp2040 | 显示接口与图形：SPI 屏排线与 EMC | RP2040 API 对照速查表：SPI 屏排线与 EMC（Raspberry Pi Pico · R08-014） |
| [r08-rp2040-api-015.md](./r08-rp2040-api-015.md) | API 对照 | rp2040 | 边缘 AI 推理与加速：推理批处理与并发 | RP2040 API 对照速查表：推理批处理与并发（Raspberry Pi Pico W · R08-015） |
| [r08-rp2040-api-016.md](./r08-rp2040-api-016.md) | API 对照 | rp2040 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | RP2040 API 对照速查表：低功耗显示刷新策略（Pico WH · R08-016） |
| [r08-rp2040-api-017.md](./r08-rp2040-api-017.md) | API 对照 | rp2040 | 音频接口与采集：音频 THD 测量 | RP2040 API 对照速查表：音频 THD 测量（RP2040-Zero · R08-017） |
| [r08-rp2040-api-018.md](./r08-rp2040-api-018.md) | API 对照 | rp2040 | 摄像头采集与接口：摄像头待机功耗 | RP2040 API 对照速查表：摄像头待机功耗（XIAO RP2040 · R08-018） |
| [r08-rp2040-porting-001.md](./r08-rp2040-porting-001.md) | 移植/验证 | rp2040 | 摄像头采集与接口：摄像头待机功耗 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——摄像头待机功耗（STM32F4 → RP2040 · R08-001） |
| [r08-rp2040-porting-002.md](./r08-rp2040-porting-002.md) | 移植/验证 | rp2040 | 显示接口与图形：显示撕裂与刷新同步 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——显示撕裂与刷新同步（ESP32-S3 → RP2040 · R08-002） |
| [r08-rp2040-porting-003.md](./r08-rp2040-porting-003.md) | 移植/验证 | rp2040 | 边缘 AI 推理与加速：边缘模型存储与加载 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——边缘模型存储与加载（nRF52 → RP2040 · R08-003） |
| [r08-rp2040-porting-004.md](./r08-rp2040-porting-004.md) | 移植/验证 | rp2040 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——低功耗显示刷新策略（STM32F4 → RP2040 · R08-004） |
| [r08-rp2040-porting-005.md](./r08-rp2040-porting-005.md) | 移植/验证 | rp2040 | 音频接口与采集：音频 THD 测量 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——音频 THD 测量（nRF52 → RP2040 · R08-005） |
| [r08-rp2040-porting-006.md](./r08-rp2040-porting-006.md) | 移植/验证 | rp2040 | 摄像头采集与接口：图像校验与坏帧 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——图像校验与坏帧（nRF52 → RP2040 · R08-006） |
| [r08-rp2040-porting-007.md](./r08-rp2040-porting-007.md) | 移植/验证 | rp2040 | 显示接口与图形：屏初始化参数读取 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——屏初始化参数读取（RP2350 → RP2040 · R08-007） |
| [r08-rp2040-porting-008.md](./r08-rp2040-porting-008.md) | 移植/验证 | rp2040 | 边缘 AI 推理与加速：外部推理模块调用 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外部推理模块调用（nRF52 → RP2040 · R08-008） |
| [r08-rp2040-porting-009.md](./r08-rp2040-porting-009.md) | 移植/验证 | rp2040 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——显示内容 CRC 校验（nRF52 → RP2040 · R08-009） |
| [r08-rp2040-porting-010.md](./r08-rp2040-porting-010.md) | 移植/验证 | rp2040 | 音频接口与采集：音频 DMA 半传输中断 | RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——音频 DMA 半传输中断（RP2350 → RP2040 · R08-010） |
| [r08-rp2040-porting-011.md](./r08-rp2040-porting-011.md) | 移植/验证 | rp2040 | 摄像头采集与接口：双摄像头切换 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——双摄像头切换（ESP32-S3 → RP2040 · R08-011） |
| [r08-rp2040-porting-012.md](./r08-rp2040-porting-012.md) | 移植/验证 | rp2040 | 显示接口与图形：屏 ID 与初始化识别 | RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——屏 ID 与初始化识别（ESP32-S3 → RP2040 · R08-012） |
| [r08-rp2040-rp2350-cross-pinout-001.md](./r08-rp2040-rp2350-cross-pinout-001.md) | 引脚映射 | rp2040-rp2350-cross | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 屏片选与 DC 时序（RP2040 ↔ RP2350 · R08-001） |
| [r08-rp2040-rp2350-cross-pinout-002.md](./r08-rp2040-rp2350-cross-pinout-002.md) | 引脚映射 | rp2040-rp2350-cross | 音频接口与采集：I2S 主从时钟与采样率 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：I2S 主从时钟与采样率（RP2040 ↔ RP2350 · R08-002） |
| [r08-rp2040-rp2350-cross-pinout-003.md](./r08-rp2040-rp2350-cross-pinout-003.md) | 引脚映射 | rp2040-rp2350-cross | 摄像头采集与接口：SPI/UART 摄像头模块时序 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI/UART 摄像头模块时序（RP2040 ↔ RP2350 · R08-003） |
| [r08-rp2040-rp2350-cross-pinout-004.md](./r08-rp2040-rp2350-cross-pinout-004.md) | 引脚映射 | rp2040-rp2350-cross | 显示接口与图形：小尺寸 SPI 屏行场同步 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：小尺寸 SPI 屏行场同步（RP2040 ↔ RP2350 · R08-004） |
| [r08-rp2040-rp2350-cross-pinout-005.md](./r08-rp2040-rp2350-cross-pinout-005.md) | 引脚映射 | rp2040-rp2350-cross | 边缘 AI 推理与加速：TinyML 模型量化 int8 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：TinyML 模型量化 int8（RP2040 ↔ RP2350 · R08-005） |
| [r08-rp2040-rp2350-cross-pinout-006.md](./r08-rp2040-rp2350-cross-pinout-006.md) | 引脚映射 | rp2040-rp2350-cross | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 时钟频率与刷新率（RP2040 ↔ RP2350 · R08-006） |
| [r08-rp2040-rp2350-cross-pinout-007.md](./r08-rp2040-rp2350-cross-pinout-007.md) | 引脚映射 | rp2040-rp2350-cross | 音频接口与采集：I2S 位深与帧格式 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：I2S 位深与帧格式（RP2040 ↔ RP2350 · R08-007） |
| [r08-rp2040-rp2350-cross-pinout-008.md](./r08-rp2040-rp2350-cross-pinout-008.md) | 引脚映射 | rp2040-rp2350-cross | 摄像头采集与接口：摄像头串口链路 通道与速率 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：摄像头串口链路 通道与速率（RP2040 ↔ RP2350 · R08-008） |
| [r08-rp2040-rp2350-cross-pinout-009.md](./r08-rp2040-rp2350-cross-pinout-009.md) | 引脚映射 | rp2040-rp2350-cross | 显示接口与图形：SPI 屏初始化与通道核对 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 屏初始化与通道核对（RP2040 ↔ RP2350 · R08-009） |
| [r08-rp2040-rp2350-cross-periph-001.md](./r08-rp2040-rp2350-cross-periph-001.md) | 外设/寄存器 | rp2040-rp2350-cross | 摄像头采集与接口：摄像头模块时钟与帧同步 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：摄像头模块时钟与帧同步（RP2040 ↔ RP2350 · R08-001） |
| [r08-rp2040-rp2350-cross-periph-002.md](./r08-rp2040-rp2350-cross-periph-002.md) | 外设/寄存器 | rp2040-rp2350-cross | 显示接口与图形：小屏显示输出配置 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：小屏显示输出配置（RP2040 ↔ RP2350 · R08-002） |
| [r08-rp2040-rp2350-cross-periph-003.md](./r08-rp2040-rp2350-cross-periph-003.md) | 外设/寄存器 | rp2040-rp2350-cross | 边缘 AI 推理与加速：推理时延测量 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：推理时延测量（RP2040 ↔ RP2350 · R08-003） |
| [r08-rp2040-rp2350-cross-periph-004.md](./r08-rp2040-rp2350-cross-periph-004.md) | 外设/寄存器 | rp2040-rp2350-cross | SPI/I2C 屏与触摸：字库与位图存储布局 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：字库与位图存储布局（RP2040 ↔ RP2350 · R08-004） |
| [r08-rp2040-rp2350-cross-periph-005.md](./r08-rp2040-rp2350-cross-periph-005.md) | 外设/寄存器 | rp2040-rp2350-cross | 音频接口与采集：数字麦克风 I2S 采集 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：数字麦克风 I2S 采集（RP2040 ↔ RP2350 · R08-005） |
| [r08-rp2040-rp2350-cross-periph-006.md](./r08-rp2040-rp2350-cross-periph-006.md) | 外设/寄存器 | rp2040-rp2350-cross | 摄像头采集与接口：帧缓冲与 DMA 采集 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：帧缓冲与 DMA 采集（RP2040 ↔ RP2350 · R08-006） |
| [r08-rp2040-rp2350-cross-periph-007.md](./r08-rp2040-rp2350-cross-periph-007.md) | 外设/寄存器 | rp2040-rp2350-cross | 显示接口与图形：显示图层与窗口裁剪 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：显示图层与窗口裁剪（RP2040 ↔ RP2350 · R08-007） |
| [r08-rp2040-rp2350-cross-wiring-001.md](./r08-rp2040-rp2350-cross-wiring-001.md) | 模块接线 | rp2040-rp2350-cross | 边缘 AI 推理与加速：CPU/TinyML 推理 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：CPU/TinyML 推理（RP2040 ↔ RP2350 · R08-001） |
| [r08-rp2040-rp2350-cross-wiring-002.md](./r08-rp2040-rp2350-cross-wiring-002.md) | 模块接线 | rp2040-rp2350-cross | SPI/I2C 屏与触摸：背光 PWM 调光频率 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：背光 PWM 调光频率（RP2040 ↔ RP2350 · R08-002） |
| [r08-rp2040-rp2350-cross-wiring-003.md](./r08-rp2040-rp2350-cross-wiring-003.md) | 模块接线 | rp2040-rp2350-cross | 音频接口与采集：ADC 麦克风采样与偏置 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：ADC 麦克风采样与偏置（RP2040 ↔ RP2350 · R08-003） |
| [r08-rp2040-rp2350-cross-wiring-004.md](./r08-rp2040-rp2350-cross-wiring-004.md) | 模块接线 | rp2040-rp2350-cross | 摄像头采集与接口：自动曝光与白平衡 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：自动曝光与白平衡（RP2040 ↔ RP2350 · R08-004） |
| [r08-rp2040-rp2350-cross-wiring-005.md](./r08-rp2040-rp2350-cross-wiring-005.md) | 模块接线 | rp2040-rp2350-cross | 显示接口与图形：帧缓冲双缓冲与撕裂 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：帧缓冲双缓冲与撕裂（RP2040 ↔ RP2350 · R08-005） |
| [r08-rp2040-rp2350-cross-toolchain-001.md](./r08-rp2040-rp2350-cross-toolchain-001.md) | 工具链命令 | rp2040-rp2350-cross | 音频接口与采集：音频采样率换算 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：音频采样率换算（RP2040 ↔ RP2350 · R08-001） |
| [r08-rp2040-rp2350-cross-toolchain-002.md](./r08-rp2040-rp2350-cross-toolchain-002.md) | 工具链命令 | rp2040-rp2350-cross | 摄像头采集与接口：摄像头供电与去耦 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：摄像头供电与去耦（RP2040 ↔ RP2350 · R08-002） |
| [r08-rp2040-rp2350-cross-toolchain-003.md](./r08-rp2040-rp2350-cross-toolchain-003.md) | 工具链命令 | rp2040-rp2350-cross | 显示接口与图形：显示电源上电时序 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：显示电源上电时序（RP2040 ↔ RP2350 · R08-003） |
| [r08-rp2040-rp2350-cross-toolchain-004.md](./r08-rp2040-rp2350-cross-toolchain-004.md) | 工具链命令 | rp2040-rp2350-cross | 边缘 AI 推理与加速：关键词唤醒 KWS | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：关键词唤醒 KWS（RP2040 ↔ RP2350 · R08-004） |
| [r08-rp2040-rp2350-cross-toolchain-005.md](./r08-rp2040-rp2350-cross-toolchain-005.md) | 工具链命令 | rp2040-rp2350-cross | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：SPI 屏 DMA 刷新（RP2040 ↔ RP2350 · R08-005） |
| [r08-rp2040-rp2350-cross-toolchain-006.md](./r08-rp2040-rp2350-cross-toolchain-006.md) | 工具链命令 | rp2040-rp2350-cross | 音频接口与采集：音频缓冲欠载处理 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：音频缓冲欠载处理（RP2040 ↔ RP2350 · R08-006） |
| [r08-rp2040-rp2350-cross-error-001.md](./r08-rp2040-rp2350-cross-error-001.md) | 错误码 | rp2040-rp2350-cross | 显示接口与图形：窗口叠加与透明色 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：窗口叠加与透明色（RP2040 ↔ RP2350 · R08-001） |
| [r08-rp2040-rp2350-cross-error-002.md](./r08-rp2040-rp2350-cross-error-002.md) | 错误码 | rp2040-rp2350-cross | 边缘 AI 推理与加速：内存带宽与推理 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：内存带宽与推理（RP2040 ↔ RP2350 · R08-002） |
| [r08-rp2040-rp2350-cross-error-003.md](./r08-rp2040-rp2350-cross-error-003.md) | 错误码 | rp2040-rp2350-cross | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：RGB565 颜色格式转换（RP2040 ↔ RP2350 · R08-003） |
| [r08-rp2040-rp2350-cross-error-004.md](./r08-rp2040-rp2350-cross-error-004.md) | 错误码 | rp2040-rp2350-cross | 音频接口与采集：音频回环测试方法 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：音频回环测试方法（RP2040 ↔ RP2350 · R08-004） |
| [r08-rp2040-rp2350-cross-error-005.md](./r08-rp2040-rp2350-cross-error-005.md) | 错误码 | rp2040-rp2350-cross | 摄像头采集与接口：摄像头帧丢弃排查 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：摄像头帧丢弃排查（RP2040 ↔ RP2350 · R08-005） |
| [r08-rp2040-rp2350-cross-api-001.md](./r08-rp2040-rp2350-cross-api-001.md) | API 对照 | rp2040-rp2350-cross | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：OLED 对比度与偏压设置（RP2040 ↔ RP2350 · R08-001） |
| [r08-rp2040-rp2350-cross-api-002.md](./r08-rp2040-rp2350-cross-api-002.md) | API 对照 | rp2040-rp2350-cross | 音频接口与采集：麦克风增益与高通滤波 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：麦克风增益与高通滤波（RP2040 ↔ RP2350 · R08-002） |
| [r08-rp2040-rp2350-cross-api-003.md](./r08-rp2040-rp2350-cross-api-003.md) | API 对照 | rp2040-rp2350-cross | 摄像头采集与接口：摄像头时钟干扰 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：摄像头时钟干扰（RP2040 ↔ RP2350 · R08-003） |
| [r08-rp2040-rp2350-cross-api-004.md](./r08-rp2040-rp2350-cross-api-004.md) | API 对照 | rp2040-rp2350-cross | 显示接口与图形：图形显示管线 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：图形显示管线（RP2040 ↔ RP2350 · R08-004） |
| [r08-rp2040-rp2350-cross-api-005.md](./r08-rp2040-rp2350-cross-api-005.md) | API 对照 | rp2040-rp2350-cross | 边缘 AI 推理与加速：推理功耗与散热 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 API 对照速查表：推理功耗与散热（RP2040 ↔ RP2350 · R08-005） |
| [r08-rp2040-rp2350-cross-porting-001.md](./r08-rp2040-rp2350-cross-porting-001.md) | 移植/验证 | rp2040-rp2350-cross | 摄像头采集与接口：摄像头待机功耗 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——摄像头待机功耗（R08-001） |
| [r08-rp2040-rp2350-cross-porting-002.md](./r08-rp2040-rp2350-cross-porting-002.md) | 移植/验证 | rp2040-rp2350-cross | 显示接口与图形：显示撕裂与刷新同步 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——显示撕裂与刷新同步（R08-002） |
| [r08-rp2040-rp2350-cross-porting-003.md](./r08-rp2040-rp2350-cross-porting-003.md) | 移植/验证 | rp2040-rp2350-cross | 边缘 AI 推理与加速：边缘模型存储与加载 | RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——边缘模型存储与加载（R08-003） |
| [r08-rp2350-pinout-001.md](./r08-rp2350-pinout-001.md) | 引脚映射 | rp2350 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | RP2350 引脚映射速查表：SPI 屏片选与 DC 时序（Raspberry Pi Pico 2 · R08-001） |
| [r08-rp2350-pinout-002.md](./r08-rp2350-pinout-002.md) | 引脚映射 | rp2350 | 音频接口与采集：I2S 主从时钟与采样率 | RP2350 引脚映射速查表：I2S 主从时钟与采样率（Raspberry Pi Pico 2 W · R08-002） |
| [r08-rp2350-pinout-003.md](./r08-rp2350-pinout-003.md) | 引脚映射 | rp2350 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | RP2350 引脚映射速查表：SPI/UART 摄像头模块时序（RP2350-Zero · R08-003） |
| [r08-rp2350-pinout-004.md](./r08-rp2350-pinout-004.md) | 引脚映射 | rp2350 | 显示接口与图形：小尺寸 SPI 屏行场同步 | RP2350 引脚映射速查表：小尺寸 SPI 屏行场同步（Adafruit Feather RP2350 · R08-004） |
| [r08-rp2350-pinout-005.md](./r08-rp2350-pinout-005.md) | 引脚映射 | rp2350 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | RP2350 引脚映射速查表：TinyML 模型量化 int8（Pimoroni Pico Plus 2 · R08-005） |
| [r08-rp2350-pinout-006.md](./r08-rp2350-pinout-006.md) | 引脚映射 | rp2350 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | RP2350 引脚映射速查表：SPI 时钟频率与刷新率（Raspberry Pi Pico 2 · R08-006） |
| [r08-rp2350-pinout-007.md](./r08-rp2350-pinout-007.md) | 引脚映射 | rp2350 | 音频接口与采集：I2S 位深与帧格式 | RP2350 引脚映射速查表：I2S 位深与帧格式（Raspberry Pi Pico 2 W · R08-007） |
| [r08-rp2350-pinout-008.md](./r08-rp2350-pinout-008.md) | 引脚映射 | rp2350 | 摄像头采集与接口：摄像头串口链路 通道与速率 | RP2350 引脚映射速查表：摄像头串口链路 通道与速率（RP2350-Zero · R08-008） |
| [r08-rp2350-pinout-009.md](./r08-rp2350-pinout-009.md) | 引脚映射 | rp2350 | 显示接口与图形：SPI 屏初始化与通道核对 | RP2350 引脚映射速查表：SPI 屏初始化与通道核对（Adafruit Feather RP2350 · R08-009） |
| [r08-rp2350-pinout-010.md](./r08-rp2350-pinout-010.md) | 引脚映射 | rp2350 | 边缘 AI 推理与加速：模型算子与内存规划 | RP2350 引脚映射速查表：模型算子与内存规划（Pimoroni Pico Plus 2 · R08-010） |
| [r08-rp2350-pinout-011.md](./r08-rp2350-pinout-011.md) | 引脚映射 | rp2350 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | RP2350 引脚映射速查表：I2C OLED 地址与页刷新（Raspberry Pi Pico 2 · R08-011） |
| [r08-rp2350-pinout-012.md](./r08-rp2350-pinout-012.md) | 引脚映射 | rp2350 | 音频接口与采集：I2S DMA 循环缓冲 | RP2350 引脚映射速查表：I2S DMA 循环缓冲（Raspberry Pi Pico 2 W · R08-012） |
| [r08-rp2350-pinout-013.md](./r08-rp2350-pinout-013.md) | 引脚映射 | rp2350 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | RP2350 引脚映射速查表：摄像头 I2C 配置寄存器（RP2350-Zero · R08-013） |
| [r08-rp2350-periph-001.md](./r08-rp2350-periph-001.md) | 外设/寄存器 | rp2350 | 摄像头采集与接口：摄像头模块时钟与帧同步 | RP2350 外设/寄存器速查表：摄像头模块时钟与帧同步（Raspberry Pi Pico 2 W · R08-001） |
| [r08-rp2350-periph-002.md](./r08-rp2350-periph-002.md) | 外设/寄存器 | rp2350 | 显示接口与图形：小屏显示输出配置 | RP2350 外设/寄存器速查表：小屏显示输出配置（RP2350-Zero · R08-002） |
| [r08-rp2350-periph-003.md](./r08-rp2350-periph-003.md) | 外设/寄存器 | rp2350 | 边缘 AI 推理与加速：推理时延测量 | RP2350 外设/寄存器速查表：推理时延测量（Adafruit Feather RP2350 · R08-003） |
| [r08-rp2350-periph-004.md](./r08-rp2350-periph-004.md) | 外设/寄存器 | rp2350 | SPI/I2C 屏与触摸：字库与位图存储布局 | RP2350 外设/寄存器速查表：字库与位图存储布局（Pimoroni Pico Plus 2 · R08-004） |
| [r08-rp2350-periph-005.md](./r08-rp2350-periph-005.md) | 外设/寄存器 | rp2350 | 音频接口与采集：数字麦克风 I2S 采集 | RP2350 外设/寄存器速查表：数字麦克风 I2S 采集（Raspberry Pi Pico 2 · R08-005） |
| [r08-rp2350-periph-006.md](./r08-rp2350-periph-006.md) | 外设/寄存器 | rp2350 | 摄像头采集与接口：帧缓冲与 DMA 采集 | RP2350 外设/寄存器速查表：帧缓冲与 DMA 采集（Raspberry Pi Pico 2 W · R08-006） |
| [r08-rp2350-periph-007.md](./r08-rp2350-periph-007.md) | 外设/寄存器 | rp2350 | 显示接口与图形：显示图层与窗口裁剪 | RP2350 外设/寄存器速查表：显示图层与窗口裁剪（RP2350-Zero · R08-007） |
| [r08-rp2350-periph-008.md](./r08-rp2350-periph-008.md) | 外设/寄存器 | rp2350 | 边缘 AI 推理与加速：摄像头推理流水线 | RP2350 外设/寄存器速查表：摄像头推理流水线（Adafruit Feather RP2350 · R08-008） |
| [r08-rp2350-periph-009.md](./r08-rp2350-periph-009.md) | 外设/寄存器 | rp2350 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | RP2350 外设/寄存器速查表：LVGL 缓冲与刷新区域（Pimoroni Pico Plus 2 · R08-009） |
| [r08-rp2350-periph-010.md](./r08-rp2350-periph-010.md) | 外设/寄存器 | rp2350 | 音频接口与采集：I2S 与 I2S 接口差异 | RP2350 外设/寄存器速查表：I2S 与 I2S 接口差异（Raspberry Pi Pico 2 · R08-010） |
| [r08-rp2350-periph-011.md](./r08-rp2350-periph-011.md) | 外设/寄存器 | rp2350 | 摄像头采集与接口：JPEG 帧获取与解码 | RP2350 外设/寄存器速查表：JPEG 帧获取与解码（Raspberry Pi Pico 2 W · R08-011） |
| [r08-rp2350-wiring-001.md](./r08-rp2350-wiring-001.md) | 模块接线 | rp2350 | 边缘 AI 推理与加速：CPU/TinyML 推理 | RP2350 模块接线速查表：CPU/TinyML 推理（RP2350-Zero · R08-001） |
| [r08-rp2350-wiring-002.md](./r08-rp2350-wiring-002.md) | 模块接线 | rp2350 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | RP2350 模块接线速查表：背光 PWM 调光频率（Adafruit Feather RP2350 · R08-002） |
| [r08-rp2350-wiring-003.md](./r08-rp2350-wiring-003.md) | 模块接线 | rp2350 | 音频接口与采集：ADC 麦克风采样与偏置 | RP2350 模块接线速查表：ADC 麦克风采样与偏置（Pimoroni Pico Plus 2 · R08-003） |
| [r08-rp2350-wiring-004.md](./r08-rp2350-wiring-004.md) | 模块接线 | rp2350 | 摄像头采集与接口：自动曝光与白平衡 | RP2350 模块接线速查表：自动曝光与白平衡（Raspberry Pi Pico 2 · R08-004） |
| [r08-rp2350-wiring-005.md](./r08-rp2350-wiring-005.md) | 模块接线 | rp2350 | 显示接口与图形：帧缓冲双缓冲与撕裂 | RP2350 模块接线速查表：帧缓冲双缓冲与撕裂（Raspberry Pi Pico 2 W · R08-005） |
| [r08-rp2350-wiring-006.md](./r08-rp2350-wiring-006.md) | 模块接线 | rp2350 | 边缘 AI 推理与加速：模型转换与校准集 | RP2350 模块接线速查表：模型转换与校准集（RP2350-Zero · R08-006） |
| [r08-rp2350-wiring-007.md](./r08-rp2350-wiring-007.md) | 模块接线 | rp2350 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | RP2350 模块接线速查表：SPI 屏初始化序列（Adafruit Feather RP2350 · R08-007） |
| [r08-rp2350-toolchain-001.md](./r08-rp2350-toolchain-001.md) | 工具链命令 | rp2350 | 音频接口与采集：音频采样率换算 | RP2350 工具链命令速查表：音频采样率换算（Adafruit Feather RP2350 · R08-001） |
| [r08-rp2350-toolchain-002.md](./r08-rp2350-toolchain-002.md) | 工具链命令 | rp2350 | 摄像头采集与接口：摄像头供电与去耦 | RP2350 工具链命令速查表：摄像头供电与去耦（Pimoroni Pico Plus 2 · R08-002） |
| [r08-rp2350-toolchain-003.md](./r08-rp2350-toolchain-003.md) | 工具链命令 | rp2350 | 显示接口与图形：显示电源上电时序 | RP2350 工具链命令速查表：显示电源上电时序（Raspberry Pi Pico 2 · R08-003） |
| [r08-rp2350-toolchain-004.md](./r08-rp2350-toolchain-004.md) | 工具链命令 | rp2350 | 边缘 AI 推理与加速：关键词唤醒 KWS | RP2350 工具链命令速查表：关键词唤醒 KWS（Raspberry Pi Pico 2 W · R08-004） |
| [r08-rp2350-toolchain-005.md](./r08-rp2350-toolchain-005.md) | 工具链命令 | rp2350 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | RP2350 工具链命令速查表：SPI 屏 DMA 刷新（RP2350-Zero · R08-005） |
| [r08-rp2350-toolchain-006.md](./r08-rp2350-toolchain-006.md) | 工具链命令 | rp2350 | 音频接口与采集：音频缓冲欠载处理 | RP2350 工具链命令速查表：音频缓冲欠载处理（Adafruit Feather RP2350 · R08-006） |
| [r08-rp2350-toolchain-007.md](./r08-rp2350-toolchain-007.md) | 工具链命令 | rp2350 | 摄像头采集与接口：排线长度与信号完整性 | RP2350 工具链命令速查表：排线长度与信号完整性（Pimoroni Pico Plus 2 · R08-007） |
| [r08-rp2350-toolchain-008.md](./r08-rp2350-toolchain-008.md) | 工具链命令 | rp2350 | 显示接口与图形：屏初始化命令序列 | RP2350 工具链命令速查表：屏初始化命令序列（Raspberry Pi Pico 2 · R08-008） |
| [r08-rp2350-toolchain-009.md](./r08-rp2350-toolchain-009.md) | 工具链命令 | rp2350 | 边缘 AI 推理与加速：视觉唤醒词 | RP2350 工具链命令速查表：视觉唤醒词（Raspberry Pi Pico 2 W · R08-009） |
| [r08-rp2350-toolchain-010.md](./r08-rp2350-toolchain-010.md) | 工具链命令 | rp2350 | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | RP2350 工具链命令速查表：显示屏排线与电平匹配（RP2350-Zero · R08-010） |
| [r08-rp2350-error-001.md](./r08-rp2350-error-001.md) | 错误码 | rp2350 | 显示接口与图形：窗口叠加与透明色 | RP2350 错误码速查表：窗口叠加与透明色（Pimoroni Pico Plus 2 · R08-001） |
| [r08-rp2350-error-002.md](./r08-rp2350-error-002.md) | 错误码 | rp2350 | 边缘 AI 推理与加速：内存带宽与推理 | RP2350 错误码速查表：内存带宽与推理（Raspberry Pi Pico 2 · R08-002） |
| [r08-rp2350-error-003.md](./r08-rp2350-error-003.md) | 错误码 | rp2350 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | RP2350 错误码速查表：RGB565 颜色格式转换（Raspberry Pi Pico 2 W · R08-003） |
| [r08-rp2350-error-004.md](./r08-rp2350-error-004.md) | 错误码 | rp2350 | 音频接口与采集：音频回环测试方法 | RP2350 错误码速查表：音频回环测试方法（RP2350-Zero · R08-004） |
| [r08-rp2350-error-005.md](./r08-rp2350-error-005.md) | 错误码 | rp2350 | 摄像头采集与接口：摄像头帧丢弃排查 | RP2350 错误码速查表：摄像头帧丢弃排查（Adafruit Feather RP2350 · R08-005） |
| [r08-rp2350-error-006.md](./r08-rp2350-error-006.md) | 错误码 | rp2350 | 显示接口与图形：显示色彩格式与色深 | RP2350 错误码速查表：显示色彩格式与色深（Pimoroni Pico Plus 2 · R08-006） |
| [r08-rp2350-error-007.md](./r08-rp2350-error-007.md) | 错误码 | rp2350 | 边缘 AI 推理与加速：双缓冲采集推理 | RP2350 错误码速查表：双缓冲采集推理（Raspberry Pi Pico 2 · R08-007） |
| [r08-rp2350-api-001.md](./r08-rp2350-api-001.md) | API 对照 | rp2350 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | RP2350 API 对照速查表：OLED 对比度与偏压设置（Raspberry Pi Pico 2 · R08-001） |
| [r08-rp2350-api-002.md](./r08-rp2350-api-002.md) | API 对照 | rp2350 | 音频接口与采集：麦克风增益与高通滤波 | RP2350 API 对照速查表：麦克风增益与高通滤波（Raspberry Pi Pico 2 W · R08-002） |
| [r08-rp2350-api-003.md](./r08-rp2350-api-003.md) | API 对照 | rp2350 | 摄像头采集与接口：摄像头时钟干扰 | RP2350 API 对照速查表：摄像头时钟干扰（RP2350-Zero · R08-003） |
| [r08-rp2350-api-004.md](./r08-rp2350-api-004.md) | API 对照 | rp2350 | 显示接口与图形：图形显示管线 | RP2350 API 对照速查表：图形显示管线（Adafruit Feather RP2350 · R08-004） |
| [r08-rp2350-api-005.md](./r08-rp2350-api-005.md) | API 对照 | rp2350 | 边缘 AI 推理与加速：推理功耗与散热 | RP2350 API 对照速查表：推理功耗与散热（Pimoroni Pico Plus 2 · R08-005） |
| [r08-rp2350-api-006.md](./r08-rp2350-api-006.md) | API 对照 | rp2350 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | RP2350 API 对照速查表：TFT 复位与上电时序（Raspberry Pi Pico 2 · R08-006） |
| [r08-rp2350-api-007.md](./r08-rp2350-api-007.md) | API 对照 | rp2350 | 音频接口与采集：麦克风偏置与隔直电容 | RP2350 API 对照速查表：麦克风偏置与隔直电容（Raspberry Pi Pico 2 W · R08-007） |
| [r08-rp2350-porting-001.md](./r08-rp2350-porting-001.md) | 移植/验证 | rp2350 | 摄像头采集与接口：摄像头待机功耗 | RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——摄像头待机功耗（STM32F4 → RP2350 · R08-001） |
| [r08-rp2350-porting-002.md](./r08-rp2350-porting-002.md) | 移植/验证 | rp2350 | 显示接口与图形：显示撕裂与刷新同步 | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——显示撕裂与刷新同步（nRF52 → RP2350 · R08-002） |
| [r08-rp2350-porting-003.md](./r08-rp2350-porting-003.md) | 移植/验证 | rp2350 | 边缘 AI 推理与加速：边缘模型存储与加载 | RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——边缘模型存储与加载（nRF52 → RP2350 · R08-003） |
| [r08-rp2350-porting-004.md](./r08-rp2350-porting-004.md) | 移植/验证 | rp2350 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——低功耗显示刷新策略（ESP32-S3 → RP2350 · R08-004） |
| [r08-rp2350-porting-005.md](./r08-rp2350-porting-005.md) | 移植/验证 | rp2350 | 音频接口与采集：音频 THD 测量 | RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——音频 THD 测量（ESP32-S3 → RP2350 · R08-005） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
