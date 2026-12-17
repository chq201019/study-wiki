---
title: "AVR/ATmega 硬件速查表（R01）"
sidebar_label: "AVR/ATmega"
---

# AVR/ATmega 硬件速查表（R01）

> 本组共 300 张速查表，覆盖 6 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| atmega328p（ATmega328P） | 70 | 引脚映射 17、外设/寄存器 14、模块接线 8、工具链命令 10、错误码 7、API 对照 7、移植/验证 7 |
| atmega2560（ATmega2560） | 45 | 引脚映射 10、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 5、API 对照 5、移植/验证 4 |
| atmega32u4（ATmega32U4） | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |
| attiny（ATtiny） | 45 | 引脚映射 11、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 4、API 对照 4、移植/验证 5 |
| avr-other（其他 AVR） | 60 | 引脚映射 14、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 6、API 对照 6、移植/验证 6 |
| avr-toolchain（AVR 工具链/熔丝/ISP） | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-atmega2560-api-001.md](./r01-atmega2560-api-001.md) | API 对照 | ATmega2560 | ATmega2560 API 对照速查表：PWM 输出（ATmega2560 (Arduino Mega 2560 R3) · R01-001） |
| [r01-atmega2560-api-002.md](./r01-atmega2560-api-002.md) | API 对照 | ATmega2560 | ATmega2560 API 对照速查表：外部中断（ATmega2560-16AU · R01-002） |
| [r01-atmega2560-api-003.md](./r01-atmega2560-api-003.md) | API 对照 | ATmega2560 | ATmega2560 API 对照速查表：看门狗（Arduino Mega 2560 PRO · R01-003） |
| [r01-atmega2560-api-004.md](./r01-atmega2560-api-004.md) | API 对照 | ATmega2560 | ATmega2560 API 对照速查表：模拟比较器（ATmega2560 (Arduino Mega 2560 R3) · R01-004） |
| [r01-atmega2560-api-005.md](./r01-atmega2560-api-005.md) | API 对照 | ATmega2560 | ATmega2560 API 对照速查表：延时/毫秒计时（ATmega2560-16AU · R01-005） |
| [r01-atmega2560-error-001.md](./r01-atmega2560-error-001.md) | 错误码 | ATmega2560 | ATmega2560 错误码速查表：avrdude: stk500_getsync() attempt …（ATmega2560 (Arduino Mega 2560 R3) · R01-001） |
| [r01-atmega2560-error-002.md](./r01-atmega2560-error-002.md) | 错误码 | ATmega2560 | ATmega2560 错误码速查表：I2C/SPI 与外部模块冲突导致程序跑飞/复位（ATmega2560-16AU · R01-002） |
| [r01-atmega2560-error-003.md](./r01-atmega2560-error-003.md) | 错误码 | ATmega2560 | ATmega2560 错误码速查表：Arduino: avrdude: stk500_program_e…（Arduino Mega 2560 PRO · R01-003） |
| [r01-atmega2560-error-004.md](./r01-atmega2560-error-004.md) | 错误码 | ATmega2560 | ATmega2560 错误码速查表：avrdude: expected signature for AT…（ATmega2560 (Arduino Mega 2560 R3) · R01-004） |
| [r01-atmega2560-error-005.md](./r01-atmega2560-error-005.md) | 错误码 | ATmega2560 | ATmega2560 错误码速查表：avr-gcc: error: unrecognized comma…（ATmega2560-16AU · R01-005） |
| [r01-atmega2560-periph-001.md](./r01-atmega2560-periph-001.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：USI（ATtiny 等）（ATmega2560 (Arduino Mega 2560 R3) · R01-001） |
| [r01-atmega2560-periph-002.md](./r01-atmega2560-periph-002.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：跨平台 Flash/NVS（ATmega2560-16AU · R01-002） |
| [r01-atmega2560-periph-003.md](./r01-atmega2560-periph-003.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：跨平台工具链构建（Arduino Mega 2560 PRO · R01-003） |
| [r01-atmega2560-periph-004.md](./r01-atmega2560-periph-004.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：引脚变化中断/引脚复用（ATmega2560 (Arduino Mega 2560 R3) · R01-004） |
| [r01-atmega2560-periph-005.md](./r01-atmega2560-periph-005.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：Timer0 / Timer1 / Timer2（ATmega2560-16AU · R01-005） |
| [r01-atmega2560-periph-006.md](./r01-atmega2560-periph-006.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：USI（ATtiny 等）（Arduino Mega 2560 PRO · R01-006） |
| [r01-atmega2560-periph-007.md](./r01-atmega2560-periph-007.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：SPI（ATmega2560 (Arduino Mega 2560 R3) · R01-007） |
| [r01-atmega2560-periph-008.md](./r01-atmega2560-periph-008.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：EEPROM（ATmega2560-16AU · R01-008） |
| [r01-atmega2560-periph-009.md](./r01-atmega2560-periph-009.md) | 外设/寄存器 | ATmega2560 | ATmega2560 外设/寄存器速查表：跨平台低功耗（Arduino Mega 2560 PRO · R01-009） |
| [r01-atmega2560-pinout-001.md](./r01-atmega2560-pinout-001.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：ADC/模拟输入（ATmega2560）（ATmega2560 (Arduino Mega 2560 R3) · R01-001） |
| [r01-atmega2560-pinout-002.md](./r01-atmega2560-pinout-002.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：D8–D13 (PH4–PH6/PB4–PB7 等)（ATmega2560-16AU · R01-002） |
| [r01-atmega2560-pinout-003.md](./r01-atmega2560-pinout-003.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：D38–D41 (PD2–PD7 按 Mega 引脚图)（Arduino Mega 2560 PRO · R01-003） |
| [r01-atmega2560-pinout-004.md](./r01-atmega2560-pinout-004.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：PWM/定时器资源（ATmega2560）（ATmega2560 (Arduino Mega 2560 R3) · R01-004） |
| [r01-atmega2560-pinout-005.md](./r01-atmega2560-pinout-005.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：Flash/PSRAM/存储占用（ATmega2560）（ATmega2560-16AU · R01-005） |
| [r01-atmega2560-pinout-006.md](./r01-atmega2560-pinout-006.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：A0–A7 (PF0–PF7)（Arduino Mega 2560 PRO · R01-006） |
| [r01-atmega2560-pinout-007.md](./r01-atmega2560-pinout-007.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：下载与调试接口（ATmega2560）（ATmega2560 (Arduino Mega 2560 R3) · R01-007） |
| [r01-atmega2560-pinout-008.md](./r01-atmega2560-pinout-008.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：D14–D19 (PJ0–PJ5)（ATmega2560-16AU · R01-008） |
| [r01-atmega2560-pinout-009.md](./r01-atmega2560-pinout-009.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：D44–D46 (PL3–PL5 等)（Arduino Mega 2560 PRO · R01-009） |
| [r01-atmega2560-pinout-010.md](./r01-atmega2560-pinout-010.md) | 引脚映射 | ATmega2560 | ATmega2560 引脚映射速查表：USB 接口（ATmega16U2）（ATmega2560 (Arduino Mega 2560 R3) · R01-010） |
| [r01-atmega2560-porting-001.md](./r01-atmega2560-porting-001.md) | 移植/验证 | ATmega2560 | ATmega2560 移植/验证速查表：从 ATmega328P 迁到 ATmega2560：GPIO 与引脚映射（ATmega2560 (Arduino Mega 2560 R3) · R01-001） |
| [r01-atmega2560-porting-002.md](./r01-atmega2560-porting-002.md) | 移植/验证 | ATmega2560 | ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时（ATmega2560-16AU · R01-002） |
| [r01-atmega2560-porting-003.md](./r01-atmega2560-porting-003.md) | 移植/验证 | ATmega2560 | ATmega2560 移植/验证速查表：从 ATmega328P 迁到 ATmega2560：UART/I2C/SPI 外设（Arduino Mega 2560 PRO · R01-003） |
| [r01-atmega2560-porting-004.md](./r01-atmega2560-porting-004.md) | 移植/验证 | ATmega2560 | ATmega2560 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：中断与定时器（ATmega2560 (Arduino Mega 2560 R3) · R01-004） |
| [r01-atmega2560-toolchain-001.md](./r01-atmega2560-toolchain-001.md) | 工具链命令 | ATmega2560 | ATmega2560 工具链命令速查表：读取/写熔丝位（ATmega2560 (Arduino Mega 2560 R3) · R01-001） |
| [r01-atmega2560-toolchain-002.md](./r01-atmega2560-toolchain-002.md) | 工具链命令 | ATmega2560 | ATmega2560 工具链命令速查表：串口/ISP 权限（ATmega2560-16AU · R01-002） |
| [r01-atmega2560-toolchain-003.md](./r01-atmega2560-toolchain-003.md) | 工具链命令 | ATmega2560 | ATmega2560 工具链命令速查表：AVR 熔丝恢复（Arduino Mega 2560 PRO · R01-003） |
| [r01-atmega2560-toolchain-004.md](./r01-atmega2560-toolchain-004.md) | 工具链命令 | ATmega2560 | ATmega2560 工具链命令速查表：ESP/无线模块调试（ATmega2560 (Arduino Mega 2560 R3) · R01-004） |
| [r01-atmega2560-toolchain-005.md](./r01-atmega2560-toolchain-005.md) | 工具链命令 | ATmega2560 | ATmega2560 工具链命令速查表：avr-gcc 直接编译（ATmega2560-16AU · R01-005） |
| [r01-atmega2560-toolchain-006.md](./r01-atmega2560-toolchain-006.md) | 工具链命令 | ATmega2560 | ATmega2560 工具链命令速查表：安装 AVR 核心（Arduino Mega 2560 PRO · R01-006） |
| [r01-atmega2560-toolchain-007.md](./r01-atmega2560-toolchain-007.md) | 工具链命令 | ATmega2560 | ATmega2560 工具链命令速查表：查看开发板/端口（ATmega2560 (Arduino Mega 2560 R3) · R01-007） |
| [r01-atmega2560-wiring-001.md](./r01-atmega2560-wiring-001.md) | 模块接线 | ATmega2560 | ATmega2560 模块接线速查表：MPU6050（3.3V 模块）（ATmega2560 (Arduino Mega 2560 R3) · R01-001） |
| [r01-atmega2560-wiring-002.md](./r01-atmega2560-wiring-002.md) | 模块接线 | ATmega2560 | ATmega2560 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATmega2560-16AU · R01-002） |
| [r01-atmega2560-wiring-003.md](./r01-atmega2560-wiring-003.md) | 模块接线 | ATmega2560 | ATmega2560 模块接线速查表：microSD（SPI）（Arduino Mega 2560 PRO · R01-003） |
| [r01-atmega2560-wiring-004.md](./r01-atmega2560-wiring-004.md) | 模块接线 | ATmega2560 | ATmega2560 模块接线速查表：旋转编码器/按键（ATmega2560 (Arduino Mega 2560 R3) · R01-004） |
| [r01-atmega2560-wiring-005.md](./r01-atmega2560-wiring-005.md) | 模块接线 | ATmega2560 | ATmega2560 模块接线速查表：ESP8266 ESP-01（AT）（ATmega2560-16AU · R01-005） |
| [r01-atmega328p-api-001.md](./r01-atmega328p-api-001.md) | API 对照 | ATmega328P | ATmega328P API 对照速查表：GPIO 方向/输出（ATmega328P-PU (Arduino UNO R3) · R01-001） |
| [r01-atmega328p-api-002.md](./r01-atmega328p-api-002.md) | API 对照 | ATmega328P | ATmega328P API 对照速查表：定时器输出比较/PWM（ATmega328P-AU (Arduino Nano) · R01-002） |
| [r01-atmega328p-api-003.md](./r01-atmega328p-api-003.md) | API 对照 | ATmega328P | ATmega328P API 对照速查表：外部中断（Pro Mini 3.3V/5V · R01-003） |
| [r01-atmega328p-api-004.md](./r01-atmega328p-api-004.md) | API 对照 | ATmega328P | ATmega328P API 对照速查表：延时/毫秒计时（ATmega328PB · R01-004） |
| [r01-atmega328p-api-005.md](./r01-atmega328p-api-005.md) | API 对照 | ATmega328P | ATmega328P API 对照速查表：GPIO 方向/输出（ATmega328P-PU (Arduino UNO R3) · R01-005） |
| [r01-atmega328p-api-006.md](./r01-atmega328p-api-006.md) | API 对照 | ATmega328P | ATmega328P API 对照速查表：Wire/OneWire/SPI 库（ATmega328P-AU (Arduino Nano) · R01-006） |
| [r01-atmega328p-api-007.md](./r01-atmega328p-api-007.md) | API 对照 | ATmega328P | ATmega328P API 对照速查表：休眠/省电（Pro Mini 3.3V/5V · R01-007） |
| [r01-atmega328p-error-001.md](./r01-atmega328p-error-001.md) | 错误码 | ATmega328P | ATmega328P 错误码速查表：芯片被锁无法 ISP 下载（RSTDISBL/DWEN/SPIEN …（ATmega328P-PU (Arduino UNO R3) · R01-001） |
| [r01-atmega328p-error-002.md](./r01-atmega328p-error-002.md) | 错误码 | ATmega328P | ATmega328P 错误码速查表：avrdude: stk500_recv(): programmer…（ATmega328P-AU (Arduino Nano) · R01-002） |
| [r01-atmega328p-error-003.md](./r01-atmega328p-error-003.md) | 错误码 | ATmega328P | ATmega328P 错误码速查表：avrdude: stk500_recv(): programmer…（Pro Mini 3.3V/5V · R01-003） |
| [r01-atmega328p-error-004.md](./r01-atmega328p-error-004.md) | 错误码 | ATmega328P | ATmega328P 错误码速查表：Arduino: avrdude: stk500_program_e…（ATmega328PB · R01-004） |
| [r01-atmega328p-error-005.md](./r01-atmega328p-error-005.md) | 错误码 | ATmega328P | ATmega328P 错误码速查表：multiple definition of ... / undef…（ATmega328P-PU (Arduino UNO R3) · R01-005） |
| [r01-atmega328p-error-006.md](./r01-atmega328p-error-006.md) | 错误码 | ATmega328P | ATmega328P 错误码速查表：avrdude: stk500_getsync() attempt …（ATmega328P-AU (Arduino Nano) · R01-006） |
| [r01-atmega328p-error-007.md](./r01-atmega328p-error-007.md) | 错误码 | ATmega328P | ATmega328P 错误码速查表：avrdude: stk500_getsync() attempt …（Pro Mini 3.3V/5V · R01-007） |
| [r01-atmega328p-periph-001.md](./r01-atmega328p-periph-001.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：模拟比较器 / 基准（ATmega328P-PU (Arduino UNO R3) · R01-001） |
| [r01-atmega328p-periph-002.md](./r01-atmega328p-periph-002.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：Fuse / Lock（ATmega328P-AU (Arduino Nano) · R01-002） |
| [r01-atmega328p-periph-003.md](./r01-atmega328p-periph-003.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：TWI（I2C）（Pro Mini 3.3V/5V · R01-003） |
| [r01-atmega328p-periph-004.md](./r01-atmega328p-periph-004.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：模拟比较器 / 基准（ATmega328PB · R01-004） |
| [r01-atmega328p-periph-005.md](./r01-atmega328p-periph-005.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：Fuse / Lock（ATmega328P-PU (Arduino UNO R3) · R01-005） |
| [r01-atmega328p-periph-006.md](./r01-atmega328p-periph-006.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：EEPROM（ATmega328P-AU (Arduino Nano) · R01-006） |
| [r01-atmega328p-periph-007.md](./r01-atmega328p-periph-007.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：跨平台 Flash/NVS（Pro Mini 3.3V/5V · R01-007） |
| [r01-atmega328p-periph-008.md](./r01-atmega328p-periph-008.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：调试与编程接口（ATmega328PB · R01-008） |
| [r01-atmega328p-periph-009.md](./r01-atmega328p-periph-009.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：跨平台时钟树（ATmega328P-PU (Arduino UNO R3) · R01-009） |
| [r01-atmega328p-periph-010.md](./r01-atmega328p-periph-010.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：看门狗（ATmega328P-AU (Arduino Nano) · R01-010） |
| [r01-atmega328p-periph-011.md](./r01-atmega328p-periph-011.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：USB（ATmega32U4 等）（Pro Mini 3.3V/5V · R01-011） |
| [r01-atmega328p-periph-012.md](./r01-atmega328p-periph-012.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：跨平台低功耗（ATmega328PB · R01-012） |
| [r01-atmega328p-periph-013.md](./r01-atmega328p-periph-013.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：跨平台寄存器抽象（ATmega328P-PU (Arduino UNO R3) · R01-013） |
| [r01-atmega328p-periph-014.md](./r01-atmega328p-periph-014.md) | 外设/寄存器 | ATmega328P | ATmega328P 外设/寄存器速查表：模拟外设/内部资源（ATmega328P-AU (Arduino Nano) · R01-014） |
| [r01-atmega328p-pinout-001.md](./r01-atmega328p-pinout-001.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：低功耗/唤醒（ATmega328P）（ATmega328P-PU (Arduino UNO R3) · R01-001） |
| [r01-atmega328p-pinout-002.md](./r01-atmega328p-pinout-002.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：串口/总线默认引脚（ATmega328P）（ATmega328P-AU (Arduino Nano) · R01-002） |
| [r01-atmega328p-pinout-003.md](./r01-atmega328p-pinout-003.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：D4 (PD4)（Pro Mini 3.3V/5V · R01-003） |
| [r01-atmega328p-pinout-004.md](./r01-atmega328p-pinout-004.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：A3 (PC3)（ATmega328PB · R01-004） |
| [r01-atmega328p-pinout-005.md](./r01-atmega328p-pinout-005.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：A6 (ADC6)（ATmega328P-PU (Arduino UNO R3) · R01-005） |
| [r01-atmega328p-pinout-006.md](./r01-atmega328p-pinout-006.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：PWM/定时器资源（ATmega328P）（ATmega328P-AU (Arduino Nano) · R01-006） |
| [r01-atmega328p-pinout-007.md](./r01-atmega328p-pinout-007.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：电气与驱动能力（ATmega328P）（Pro Mini 3.3V/5V · R01-007） |
| [r01-atmega328p-pinout-008.md](./r01-atmega328p-pinout-008.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：XTAL1 / XTAL2（ATmega328PB · R01-008） |
| [r01-atmega328p-pinout-009.md](./r01-atmega328p-pinout-009.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：D12 (PB4)（ATmega328P-PU (Arduino UNO R3) · R01-009） |
| [r01-atmega328p-pinout-010.md](./r01-atmega328p-pinout-010.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：D3 (PD3)（ATmega328P-AU (Arduino Nano) · R01-010） |
| [r01-atmega328p-pinout-011.md](./r01-atmega328p-pinout-011.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：下载与调试接口（ATmega328P）（Pro Mini 3.3V/5V · R01-011） |
| [r01-atmega328p-pinout-012.md](./r01-atmega328p-pinout-012.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：Fuse 位（ATmega328PB · R01-012） |
| [r01-atmega328p-pinout-013.md](./r01-atmega328p-pinout-013.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：D12 (PB4)（ATmega328P-PU (Arduino UNO R3) · R01-013） |
| [r01-atmega328p-pinout-014.md](./r01-atmega328p-pinout-014.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：A6 (ADC6)（ATmega328P-AU (Arduino Nano) · R01-014） |
| [r01-atmega328p-pinout-015.md](./r01-atmega328p-pinout-015.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：电气与驱动能力（ATmega328P）（Pro Mini 3.3V/5V · R01-015） |
| [r01-atmega328p-pinout-016.md](./r01-atmega328p-pinout-016.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：电源与去耦（ATmega328P）（ATmega328PB · R01-016） |
| [r01-atmega328p-pinout-017.md](./r01-atmega328p-pinout-017.md) | 引脚映射 | ATmega328P | ATmega328P 引脚映射速查表：下载与调试接口（ATmega328P）（ATmega328P-PU (Arduino UNO R3) · R01-017） |
| [r01-atmega328p-porting-001.md](./r01-atmega328p-porting-001.md) | 移植/验证 | ATmega328P | ATmega328P 移植/验证速查表：从 ATmega328P 迁到 RP2040：GPIO 与引脚映射（ATmega328P-PU (Arduino UNO R3) · R01-001） |
| [r01-atmega328p-porting-002.md](./r01-atmega328p-porting-002.md) | 移植/验证 | ATmega328P | ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时（ATmega328P-AU (Arduino Nano) · R01-002） |
| [r01-atmega328p-porting-003.md](./r01-atmega328p-porting-003.md) | 移植/验证 | ATmega328P | ATmega328P 移植/验证速查表：从 ATmega328P 迁到 STM32F1：UART/I2C/SPI 外设（Pro Mini 3.3V/5V · R01-003） |
| [r01-atmega328p-porting-004.md](./r01-atmega328p-porting-004.md) | 移植/验证 | ATmega328P | ATmega328P 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：中断与定时器（ATmega328PB · R01-004） |
| [r01-atmega328p-porting-005.md](./r01-atmega328p-porting-005.md) | 移植/验证 | ATmega328P | ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：ADC/PWM 模拟外设（ATmega328P-PU (Arduino UNO R3) · R01-005） |
| [r01-atmega328p-porting-006.md](./r01-atmega328p-porting-006.md) | 移植/验证 | ATmega328P | ATmega328P 移植/验证速查表：从 ATmega328P 迁到 RP2040：DMA 与缓冲（ATmega328P-AU (Arduino Nano) · R01-006） |
| [r01-atmega328p-porting-007.md](./r01-atmega328p-porting-007.md) | 移植/验证 | ATmega328P | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P：低功耗与唤醒（Pro Mini 3.3V/5V · R01-007） |
| [r01-atmega328p-toolchain-001.md](./r01-atmega328p-toolchain-001.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：PlatformIO 编译烧录（ATmega328P-PU (Arduino UNO R3) · R01-001） |
| [r01-atmega328p-toolchain-002.md](./r01-atmega328p-toolchain-002.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：串口权限/设备（ATmega328P-AU (Arduino Nano) · R01-002） |
| [r01-atmega328p-toolchain-003.md](./r01-atmega328p-toolchain-003.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：UPDI 下载（megaAVR 0）（Pro Mini 3.3V/5V · R01-003） |
| [r01-atmega328p-toolchain-004.md](./r01-atmega328p-toolchain-004.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：读取/写熔丝位（ATmega328PB · R01-004） |
| [r01-atmega328p-toolchain-005.md](./r01-atmega328p-toolchain-005.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：烧录 bootloader（ATmega328P-PU (Arduino UNO R3) · R01-005） |
| [r01-atmega328p-toolchain-006.md](./r01-atmega328p-toolchain-006.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：AVR 熔丝恢复（ATmega328P-AU (Arduino Nano) · R01-006） |
| [r01-atmega328p-toolchain-007.md](./r01-atmega328p-toolchain-007.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：反汇编/调试（Pro Mini 3.3V/5V · R01-007） |
| [r01-atmega328p-toolchain-008.md](./r01-atmega328p-toolchain-008.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：串口/ISP 权限（ATmega328PB · R01-008） |
| [r01-atmega328p-toolchain-009.md](./r01-atmega328p-toolchain-009.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：熔丝计算/备份（ATmega328P-PU (Arduino UNO R3) · R01-009） |
| [r01-atmega328p-toolchain-010.md](./r01-atmega328p-toolchain-010.md) | 工具链命令 | ATmega328P | ATmega328P 工具链命令速查表：Arduino 库管理（ATmega328P-AU (Arduino Nano) · R01-010） |
| [r01-atmega328p-wiring-001.md](./r01-atmega328p-wiring-001.md) | 模块接线 | ATmega328P | ATmega328P 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATmega328P-PU (Arduino UNO R3) · R01-001） |
| [r01-atmega328p-wiring-002.md](./r01-atmega328p-wiring-002.md) | 模块接线 | ATmega328P | ATmega328P 模块接线速查表：DS18B20（ATmega328P-AU (Arduino Nano) · R01-002） |
| [r01-atmega328p-wiring-003.md](./r01-atmega328p-wiring-003.md) | 模块接线 | ATmega328P | ATmega328P 模块接线速查表：NRF24L01+（Pro Mini 3.3V/5V · R01-003） |
| [r01-atmega328p-wiring-004.md](./r01-atmega328p-wiring-004.md) | 模块接线 | ATmega328P | ATmega328P 模块接线速查表：DS18B20（ATmega328PB · R01-004） |
| [r01-atmega328p-wiring-005.md](./r01-atmega328p-wiring-005.md) | 模块接线 | ATmega328P | ATmega328P 模块接线速查表：I2C OLED SSD1306（ATmega328P-PU (Arduino UNO R3) · R01-005） |
| [r01-atmega328p-wiring-006.md](./r01-atmega328p-wiring-006.md) | 模块接线 | ATmega328P | ATmega328P 模块接线速查表：L298N/TB6612 电机驱动（ATmega328P-AU (Arduino Nano) · R01-006） |
| [r01-atmega328p-wiring-007.md](./r01-atmega328p-wiring-007.md) | 模块接线 | ATmega328P | ATmega328P 模块接线速查表：BME280/BMP280（3.3V）（Pro Mini 3.3V/5V · R01-007） |
| [r01-atmega328p-wiring-008.md](./r01-atmega328p-wiring-008.md) | 模块接线 | ATmega328P | ATmega328P 模块接线速查表：HX711 称重（ATmega328PB · R01-008） |
| [r01-atmega32u4-api-001.md](./r01-atmega32u4-api-001.md) | API 对照 | ATmega32U4 | ATmega32U4 API 对照速查表：GPIO 方向/输出（ATmega32U4 (Arduino Leonardo) · R01-001） |
| [r01-atmega32u4-api-002.md](./r01-atmega32u4-api-002.md) | API 对照 | ATmega32U4 | ATmega32U4 API 对照速查表：模拟读取 ADC（Arduino Micro · R01-002） |
| [r01-atmega32u4-api-003.md](./r01-atmega32u4-api-003.md) | API 对照 | ATmega32U4 | ATmega32U4 API 对照速查表：休眠/省电（Pro Micro (ATmega32U4) · R01-003） |
| [r01-atmega32u4-api-004.md](./r01-atmega32u4-api-004.md) | API 对照 | ATmega32U4 | ATmega32U4 API 对照速查表：定时器中断（ATmega32U4-AU · R01-004） |
| [r01-atmega32u4-error-001.md](./r01-atmega32u4-error-001.md) | 错误码 | ATmega32U4 | ATmega32U4 错误码速查表：I2C 设备扫描不到/通信失败（ATmega32U4 (Arduino Leonardo) · R01-001） |
| [r01-atmega32u4-error-002.md](./r01-atmega32u4-error-002.md) | 错误码 | ATmega32U4 | ATmega32U4 错误码速查表：avrdude: expected signature for AT…（Arduino Micro · R01-002） |
| [r01-atmega32u4-error-003.md](./r01-atmega32u4-error-003.md) | 错误码 | ATmega32U4 | ATmega32U4 错误码速查表：avrdude: stk500_recv(): programmer…（Pro Micro (ATmega32U4) · R01-003） |
| [r01-atmega32u4-error-004.md](./r01-atmega32u4-error-004.md) | 错误码 | ATmega32U4 | ATmega32U4 错误码速查表：avrdude: stk500_getsync() attempt …（ATmega32U4-AU · R01-004） |
| [r01-atmega32u4-periph-001.md](./r01-atmega32u4-periph-001.md) | 外设/寄存器 | ATmega32U4 | ATmega32U4 外设/寄存器速查表：引脚变化中断/引脚复用（ATmega32U4 (Arduino Leonardo) · R01-001） |
| [r01-atmega32u4-periph-002.md](./r01-atmega32u4-periph-002.md) | 外设/寄存器 | ATmega32U4 | ATmega32U4 外设/寄存器速查表：睡眠模式（Arduino Micro · R01-002） |
| [r01-atmega32u4-periph-003.md](./r01-atmega32u4-periph-003.md) | 外设/寄存器 | ATmega32U4 | ATmega32U4 外设/寄存器速查表：跨平台中断模型（Pro Micro (ATmega32U4) · R01-003） |
| [r01-atmega32u4-periph-004.md](./r01-atmega32u4-periph-004.md) | 外设/寄存器 | ATmega32U4 | ATmega32U4 外设/寄存器速查表：SPI（ATmega32U4-AU · R01-004） |
| [r01-atmega32u4-periph-005.md](./r01-atmega32u4-periph-005.md) | 外设/寄存器 | ATmega32U4 | ATmega32U4 外设/寄存器速查表：模拟比较器 / 基准（ATmega32U4 (Arduino Leonardo) · R01-005） |
| [r01-atmega32u4-periph-006.md](./r01-atmega32u4-periph-006.md) | 外设/寄存器 | ATmega32U4 | ATmega32U4 外设/寄存器速查表：SPI（Arduino Micro · R01-006） |
| [r01-atmega32u4-periph-007.md](./r01-atmega32u4-periph-007.md) | 外设/寄存器 | ATmega32U4 | ATmega32U4 外设/寄存器速查表：跨平台寄存器抽象（Pro Micro (ATmega32U4) · R01-007） |
| [r01-atmega32u4-periph-008.md](./r01-atmega32u4-periph-008.md) | 外设/寄存器 | ATmega32U4 | ATmega32U4 外设/寄存器速查表：跨平台时钟树（ATmega32U4-AU · R01-008） |
| [r01-atmega32u4-pinout-001.md](./r01-atmega32u4-pinout-001.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：引脚分配与 strapping 检查（ATmega32U4）（ATmega32U4 (Arduino Leonardo) · R01-001） |
| [r01-atmega32u4-pinout-002.md](./r01-atmega32u4-pinout-002.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：低功耗/唤醒（ATmega32U4）（Arduino Micro · R01-002） |
| [r01-atmega32u4-pinout-003.md](./r01-atmega32u4-pinout-003.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：D3 (PD0)（Pro Micro (ATmega32U4) · R01-003） |
| [r01-atmega32u4-pinout-004.md](./r01-atmega32u4-pinout-004.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：D13 (PC7)（ATmega32U4-AU · R01-004） |
| [r01-atmega32u4-pinout-005.md](./r01-atmega32u4-pinout-005.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：D12 (PD6)（ATmega32U4 (Arduino Leonardo) · R01-005） |
| [r01-atmega32u4-pinout-006.md](./r01-atmega32u4-pinout-006.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：D16 (PB2)（Arduino Micro · R01-006） |
| [r01-atmega32u4-pinout-007.md](./r01-atmega32u4-pinout-007.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：低功耗/唤醒（ATmega32U4）（Pro Micro (ATmega32U4) · R01-007） |
| [r01-atmega32u4-pinout-008.md](./r01-atmega32u4-pinout-008.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：D11 (PB7)（ATmega32U4-AU · R01-008） |
| [r01-atmega32u4-pinout-009.md](./r01-atmega32u4-pinout-009.md) | 引脚映射 | ATmega32U4 | ATmega32U4 引脚映射速查表：电气与驱动能力（ATmega32U4）（ATmega32U4 (Arduino Leonardo) · R01-009） |
| [r01-atmega32u4-porting-001.md](./r01-atmega32u4-porting-001.md) | 移植/验证 | ATmega32U4 | ATmega32U4 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：GPIO 与引脚映射（ATmega32U4 (Arduino Leonardo) · R01-001） |
| [r01-atmega32u4-porting-002.md](./r01-atmega32u4-porting-002.md) | 移植/验证 | ATmega32U4 | ATmega32U4 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时（Arduino Micro · R01-002） |
| [r01-atmega32u4-porting-003.md](./r01-atmega32u4-porting-003.md) | 移植/验证 | ATmega32U4 | ATmega32U4 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：UART/I2C/SPI 外设（Pro Micro (ATmega32U4) · R01-003） |
| [r01-atmega32u4-porting-004.md](./r01-atmega32u4-porting-004.md) | 移植/验证 | ATmega32U4 | ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：中断与定时器（ATmega32U4-AU · R01-004） |
| [r01-atmega32u4-toolchain-001.md](./r01-atmega32u4-toolchain-001.md) | 工具链命令 | ATmega32U4 | ATmega32U4 工具链命令速查表：清理/重编（ATmega32U4 (Arduino Leonardo) · R01-001） |
| [r01-atmega32u4-toolchain-002.md](./r01-atmega32u4-toolchain-002.md) | 工具链命令 | ATmega32U4 | ATmega32U4 工具链命令速查表：清理/重编（Arduino Micro · R01-002） |
| [r01-atmega32u4-toolchain-003.md](./r01-atmega32u4-toolchain-003.md) | 工具链命令 | ATmega32U4 | ATmega32U4 工具链命令速查表：清理/重编（Pro Micro (ATmega32U4) · R01-003） |
| [r01-atmega32u4-toolchain-004.md](./r01-atmega32u4-toolchain-004.md) | 工具链命令 | ATmega32U4 | ATmega32U4 工具链命令速查表：读取/写熔丝位（ATmega32U4-AU · R01-004） |
| [r01-atmega32u4-toolchain-005.md](./r01-atmega32u4-toolchain-005.md) | 工具链命令 | ATmega32U4 | ATmega32U4 工具链命令速查表：编译错误定位（ATmega32U4 (Arduino Leonardo) · R01-005） |
| [r01-atmega32u4-toolchain-006.md](./r01-atmega32u4-toolchain-006.md) | 工具链命令 | ATmega32U4 | ATmega32U4 工具链命令速查表：UPDI 下载（megaAVR 0）（Arduino Micro · R01-006） |
| [r01-atmega32u4-wiring-001.md](./r01-atmega32u4-wiring-001.md) | 模块接线 | ATmega32U4 | ATmega32U4 模块接线速查表：ESP8266 ESP-01（AT）（ATmega32U4 (Arduino Leonardo) · R01-001） |
| [r01-atmega32u4-wiring-002.md](./r01-atmega32u4-wiring-002.md) | 模块接线 | ATmega32U4 | ATmega32U4 模块接线速查表：GPS NEO-6M（Arduino Micro · R01-002） |
| [r01-atmega32u4-wiring-003.md](./r01-atmega32u4-wiring-003.md) | 模块接线 | ATmega32U4 | ATmega32U4 模块接线速查表：HX711 称重（Pro Micro (ATmega32U4) · R01-003） |
| [r01-atmega32u4-wiring-004.md](./r01-atmega32u4-wiring-004.md) | 模块接线 | ATmega32U4 | ATmega32U4 模块接线速查表：旋转编码器/按键（ATmega32U4-AU · R01-004） |
| [r01-atmega32u4-wiring-005.md](./r01-atmega32u4-wiring-005.md) | 模块接线 | ATmega32U4 | ATmega32U4 模块接线速查表：ESP8266 ESP-01（AT）（ATmega32U4 (Arduino Leonardo) · R01-005） |
| [r01-attiny-api-001.md](./r01-attiny-api-001.md) | API 对照 | ATtiny | ATtiny API 对照速查表：Arduino 核心 vs 裸机（ATtiny85 · R01-001） |
| [r01-attiny-api-002.md](./r01-attiny-api-002.md) | API 对照 | ATtiny | ATtiny API 对照速查表：Wire/OneWire/SPI 库（ATtiny84 · R01-002） |
| [r01-attiny-api-003.md](./r01-attiny-api-003.md) | API 对照 | ATtiny | ATtiny API 对照速查表：I2C 主机读写（ATtiny2313 · R01-003） |
| [r01-attiny-api-004.md](./r01-attiny-api-004.md) | API 对照 | ATtiny | ATtiny API 对照速查表：PCINT 引脚变化中断（ATtiny1614 (tinyAVR 1-series) · R01-004） |
| [r01-attiny-error-001.md](./r01-attiny-error-001.md) | 错误码 | ATtiny | ATtiny 错误码速查表：PWM 频率不对/analogWrite 无输出（ATtiny85 · R01-001） |
| [r01-attiny-error-002.md](./r01-attiny-error-002.md) | 错误码 | ATtiny | ATtiny 错误码速查表：串口乱码/无输出（ATtiny84 · R01-002） |
| [r01-attiny-error-003.md](./r01-attiny-error-003.md) | 错误码 | ATtiny | ATtiny 错误码速查表：avr-gcc: error: unrecognized comma…（ATtiny2313 · R01-003） |
| [r01-attiny-error-004.md](./r01-attiny-error-004.md) | 错误码 | ATtiny | ATtiny 错误码速查表：SPI 通信无响应/数据错位（ATtiny1614 (tinyAVR 1-series) · R01-004） |
| [r01-attiny-periph-001.md](./r01-attiny-periph-001.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：调试与编程接口（ATtiny85 · R01-001） |
| [r01-attiny-periph-002.md](./r01-attiny-periph-002.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：跨平台低功耗（ATtiny84 · R01-002） |
| [r01-attiny-periph-003.md](./r01-attiny-periph-003.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：调试与编程接口（ATtiny2313 · R01-003） |
| [r01-attiny-periph-004.md](./r01-attiny-periph-004.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：EEPROM（ATtiny1614 (tinyAVR 1-series) · R01-004） |
| [r01-attiny-periph-005.md](./r01-attiny-periph-005.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：Flash / Bootloader / SPM（ATtiny13A · R01-005） |
| [r01-attiny-periph-006.md](./r01-attiny-periph-006.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：跨平台寄存器抽象（ATtiny85 · R01-006） |
| [r01-attiny-periph-007.md](./r01-attiny-periph-007.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：Flash / Bootloader / SPM（ATtiny84 · R01-007） |
| [r01-attiny-periph-008.md](./r01-attiny-periph-008.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：SPI（ATtiny2313 · R01-008） |
| [r01-attiny-periph-009.md](./r01-attiny-periph-009.md) | 外设/寄存器 | ATtiny | ATtiny 外设/寄存器速查表：模拟比较器 / 基准（ATtiny1614 (tinyAVR 1-series) · R01-009） |
| [r01-attiny-pinout-001.md](./r01-attiny-pinout-001.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：USI（ATtiny85 · R01-001） |
| [r01-attiny-pinout-002.md](./r01-attiny-pinout-002.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：VCC / GND（ATtiny84 · R01-002） |
| [r01-attiny-pinout-003.md](./r01-attiny-pinout-003.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：USART TX/RX（ATtiny2313/1614）（ATtiny2313 · R01-003） |
| [r01-attiny-pinout-004.md](./r01-attiny-pinout-004.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：VCC/GND/去耦（ATtiny1614 (tinyAVR 1-series) · R01-004） |
| [r01-attiny-pinout-005.md](./r01-attiny-pinout-005.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：下载与调试接口（ATtiny）（ATtiny13A · R01-005） |
| [r01-attiny-pinout-006.md](./r01-attiny-pinout-006.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：PB0 (ATtiny85)（ATtiny85 · R01-006） |
| [r01-attiny-pinout-007.md](./r01-attiny-pinout-007.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny84 · R01-007） |
| [r01-attiny-pinout-008.md](./r01-attiny-pinout-008.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny2313 · R01-008） |
| [r01-attiny-pinout-009.md](./r01-attiny-pinout-009.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：PA/PB 端口（ATtiny1614 (tinyAVR 1-series) · R01-009） |
| [r01-attiny-pinout-010.md](./r01-attiny-pinout-010.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny13A · R01-010） |
| [r01-attiny-pinout-011.md](./r01-attiny-pinout-011.md) | 引脚映射 | ATtiny | ATtiny 引脚映射速查表：ADC/模拟输入（ATtiny）（ATtiny85 · R01-011） |
| [r01-attiny-porting-001.md](./r01-attiny-porting-001.md) | 移植/验证 | ATtiny | ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：GPIO 与引脚映射（ATtiny85 · R01-001） |
| [r01-attiny-porting-002.md](./r01-attiny-porting-002.md) | 移植/验证 | ATtiny | ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时（ATtiny84 · R01-002） |
| [r01-attiny-porting-003.md](./r01-attiny-porting-003.md) | 移植/验证 | ATtiny | ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设（ATtiny2313 · R01-003） |
| [r01-attiny-porting-004.md](./r01-attiny-porting-004.md) | 移植/验证 | ATtiny | ATtiny 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：中断与定时器（ATtiny1614 (tinyAVR 1-series) · R01-004） |
| [r01-attiny-porting-005.md](./r01-attiny-porting-005.md) | 移植/验证 | ATtiny | ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：ADC/PWM 模拟外设（ATtiny13A · R01-005） |
| [r01-attiny-toolchain-001.md](./r01-attiny-toolchain-001.md) | 工具链命令 | ATtiny | ATtiny 工具链命令速查表：反汇编/调试（ATtiny85 · R01-001） |
| [r01-attiny-toolchain-002.md](./r01-attiny-toolchain-002.md) | 工具链命令 | ATtiny | ATtiny 工具链命令速查表：Arduino CLI 上传（ATtiny84 · R01-002） |
| [r01-attiny-toolchain-003.md](./r01-attiny-toolchain-003.md) | 工具链命令 | ATtiny | ATtiny 工具链命令速查表：avrdude 读取 Flash（ATtiny2313 · R01-003） |
| [r01-attiny-toolchain-004.md](./r01-attiny-toolchain-004.md) | 工具链命令 | ATtiny | ATtiny 工具链命令速查表：ESP/无线模块调试（ATtiny1614 (tinyAVR 1-series) · R01-004） |
| [r01-attiny-toolchain-005.md](./r01-attiny-toolchain-005.md) | 工具链命令 | ATtiny | ATtiny 工具链命令速查表：串口/ISP 权限（ATtiny13A · R01-005） |
| [r01-attiny-toolchain-006.md](./r01-attiny-toolchain-006.md) | 工具链命令 | ATtiny | ATtiny 工具链命令速查表：AVR 熔丝恢复（ATtiny85 · R01-006） |
| [r01-attiny-toolchain-007.md](./r01-attiny-toolchain-007.md) | 工具链命令 | ATtiny | ATtiny 工具链命令速查表：烧录 bootloader（ATtiny84 · R01-007） |
| [r01-attiny-wiring-001.md](./r01-attiny-wiring-001.md) | 模块接线 | ATtiny | ATtiny 模块接线速查表：I2C OLED SSD1306（ATtiny85 · R01-001） |
| [r01-attiny-wiring-002.md](./r01-attiny-wiring-002.md) | 模块接线 | ATtiny | ATtiny 模块接线速查表：LED/蜂鸣器/继电器（ATtiny84 · R01-002） |
| [r01-attiny-wiring-003.md](./r01-attiny-wiring-003.md) | 模块接线 | ATtiny | ATtiny 模块接线速查表：MAX485 RS485（ATtiny2313 · R01-003） |
| [r01-attiny-wiring-004.md](./r01-attiny-wiring-004.md) | 模块接线 | ATtiny | ATtiny 模块接线速查表：SX1278 LoRa（ATtiny1614 (tinyAVR 1-series) · R01-004） |
| [r01-attiny-wiring-005.md](./r01-attiny-wiring-005.md) | 模块接线 | ATtiny | ATtiny 模块接线速查表：NRF24L01+（ATtiny13A · R01-005） |
| [r01-avr-other-api-001.md](./r01-avr-other-api-001.md) | API 对照 | 其他 AVR | 其他 AVR API 对照速查表：延时/毫秒计时（ATmega16/32 · R01-001） |
| [r01-avr-other-api-002.md](./r01-avr-other-api-002.md) | API 对照 | 其他 AVR | 其他 AVR API 对照速查表：定时器中断（ATmega1284P · R01-002） |
| [r01-avr-other-api-003.md](./r01-avr-other-api-003.md) | API 对照 | 其他 AVR | 其他 AVR API 对照速查表：模拟比较器（ATmega4809 (megaAVR 0-series) · R01-003） |
| [r01-avr-other-api-004.md](./r01-avr-other-api-004.md) | API 对照 | 其他 AVR | 其他 AVR API 对照速查表：I2C 主机读写（ATmega32A · R01-004） |
| [r01-avr-other-api-005.md](./r01-avr-other-api-005.md) | API 对照 | 其他 AVR | 其他 AVR API 对照速查表：睡眠模式（AT90USB1286 · R01-005） |
| [r01-avr-other-api-006.md](./r01-avr-other-api-006.md) | API 对照 | 其他 AVR | 其他 AVR API 对照速查表：SPI 收发（ATmega16/32 · R01-006） |
| [r01-avr-other-error-001.md](./r01-avr-other-error-001.md) | 错误码 | 其他 AVR | 其他 AVR 错误码速查表：I2C/SPI 与外部模块冲突导致程序跑飞/复位（ATmega16/32 · R01-001） |
| [r01-avr-other-error-002.md](./r01-avr-other-error-002.md) | 错误码 | 其他 AVR | 其他 AVR 错误码速查表：avr-gcc: error: unrecognized comma…（ATmega1284P · R01-002） |
| [r01-avr-other-error-003.md](./r01-avr-other-error-003.md) | 错误码 | 其他 AVR | 其他 AVR 错误码速查表：avrdude: stk500_recv(): programmer…（ATmega4809 (megaAVR 0-series) · R01-003） |
| [r01-avr-other-error-004.md](./r01-avr-other-error-004.md) | 错误码 | 其他 AVR | 其他 AVR 错误码速查表：megaAVR 0（ATmega4809）烧录失败（ATmega32A · R01-004） |
| [r01-avr-other-error-005.md](./r01-avr-other-error-005.md) | 错误码 | 其他 AVR | 其他 AVR 错误码速查表：region 'text' overflowed by N byte…（AT90USB1286 · R01-005） |
| [r01-avr-other-error-006.md](./r01-avr-other-error-006.md) | 错误码 | 其他 AVR | 其他 AVR 错误码速查表：I2C 设备扫描不到/通信失败（ATmega16/32 · R01-006） |
| [r01-avr-other-periph-001.md](./r01-avr-other-periph-001.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：Timer0 / Timer1 / Timer2（ATmega16/32 · R01-001） |
| [r01-avr-other-periph-002.md](./r01-avr-other-periph-002.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：Flash / Bootloader / SPM（ATmega1284P · R01-002） |
| [r01-avr-other-periph-003.md](./r01-avr-other-periph-003.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：调试与编程接口（ATmega4809 (megaAVR 0-series) · R01-003） |
| [r01-avr-other-periph-004.md](./r01-avr-other-periph-004.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：USART0（/USART1 等）（ATmega32A · R01-004） |
| [r01-avr-other-periph-005.md](./r01-avr-other-periph-005.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：看门狗（AT90USB1286 · R01-005） |
| [r01-avr-other-periph-006.md](./r01-avr-other-periph-006.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：USI（ATtiny 等）（ATmega16/32 · R01-006） |
| [r01-avr-other-periph-007.md](./r01-avr-other-periph-007.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：模拟外设/内部资源（ATmega1284P · R01-007） |
| [r01-avr-other-periph-008.md](./r01-avr-other-periph-008.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：GPIO 端口（ATmega4809 (megaAVR 0-series) · R01-008） |
| [r01-avr-other-periph-009.md](./r01-avr-other-periph-009.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：跨平台时钟树（ATmega32A · R01-009） |
| [r01-avr-other-periph-010.md](./r01-avr-other-periph-010.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：GPIO 端口（AT90USB1286 · R01-010） |
| [r01-avr-other-periph-011.md](./r01-avr-other-periph-011.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：ADC（ATmega16/32 · R01-011） |
| [r01-avr-other-periph-012.md](./r01-avr-other-periph-012.md) | 外设/寄存器 | 其他 AVR | 其他 AVR 外设/寄存器速查表：跨平台中断模型（ATmega1284P · R01-012） |
| [r01-avr-other-pinout-001.md](./r01-avr-other-pinout-001.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：引脚分配与 strapping 检查（其他 AVR）（ATmega16/32 · R01-001） |
| [r01-avr-other-pinout-002.md](./r01-avr-other-pinout-002.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：UPDI / PDI / ISP（ATmega1284P · R01-002） |
| [r01-avr-other-pinout-003.md](./r01-avr-other-pinout-003.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：ATmega4809 定时器 TCA/TCB/TCD（ATmega4809 (megaAVR 0-series) · R01-003） |
| [r01-avr-other-pinout-004.md](./r01-avr-other-pinout-004.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：PG0–PG7（ATmega32A · R01-004） |
| [r01-avr-other-pinout-005.md](./r01-avr-other-pinout-005.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：下载与调试接口（其他 AVR）（AT90USB1286 · R01-005） |
| [r01-avr-other-pinout-006.md](./r01-avr-other-pinout-006.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：PWM/定时器资源（其他 AVR）（ATmega16/32 · R01-006） |
| [r01-avr-other-pinout-007.md](./r01-avr-other-pinout-007.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：PWM/定时器资源（其他 AVR）（ATmega1284P · R01-007） |
| [r01-avr-other-pinout-008.md](./r01-avr-other-pinout-008.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：PC0–PC7（ATmega4809 (megaAVR 0-series) · R01-008） |
| [r01-avr-other-pinout-009.md](./r01-avr-other-pinout-009.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：电气与驱动能力（其他 AVR）（ATmega32A · R01-009） |
| [r01-avr-other-pinout-010.md](./r01-avr-other-pinout-010.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：ATmega4809 定时器 TCA/TCB/TCD（AT90USB1286 · R01-010） |
| [r01-avr-other-pinout-011.md](./r01-avr-other-pinout-011.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：电气与驱动能力（其他 AVR）（ATmega16/32 · R01-011） |
| [r01-avr-other-pinout-012.md](./r01-avr-other-pinout-012.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：ATmega1284P 双 UART/SPI/I2C（ATmega1284P · R01-012） |
| [r01-avr-other-pinout-013.md](./r01-avr-other-pinout-013.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：PH / PJ / PK 端口（ATmega4809 (megaAVR 0-series) · R01-013） |
| [r01-avr-other-pinout-014.md](./r01-avr-other-pinout-014.md) | 引脚映射 | 其他 AVR | 其他 AVR 引脚映射速查表：Timer/计数器（ATmega32A · R01-014） |
| [r01-avr-other-porting-001.md](./r01-avr-other-porting-001.md) | 移植/验证 | 其他 AVR | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：GPIO 与引脚映射（ATmega16/32 · R01-001） |
| [r01-avr-other-porting-002.md](./r01-avr-other-porting-002.md) | 移植/验证 | 其他 AVR | 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时（ATmega1284P · R01-002） |
| [r01-avr-other-porting-003.md](./r01-avr-other-porting-003.md) | 移植/验证 | 其他 AVR | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：UART/I2C/SPI 外设（ATmega4809 (megaAVR 0-series) · R01-003） |
| [r01-avr-other-porting-004.md](./r01-avr-other-porting-004.md) | 移植/验证 | 其他 AVR | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：中断与定时器（ATmega32A · R01-004） |
| [r01-avr-other-porting-005.md](./r01-avr-other-porting-005.md) | 移植/验证 | 其他 AVR | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：ADC/PWM 模拟外设（AT90USB1286 · R01-005） |
| [r01-avr-other-porting-006.md](./r01-avr-other-porting-006.md) | 移植/验证 | 其他 AVR | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 RP2040：DMA 与缓冲（ATmega16/32 · R01-006） |
| [r01-avr-other-toolchain-001.md](./r01-avr-other-toolchain-001.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：Arduino 库管理（ATmega16/32 · R01-001） |
| [r01-avr-other-toolchain-002.md](./r01-avr-other-toolchain-002.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：avrdude 读取 Flash（ATmega1284P · R01-002） |
| [r01-avr-other-toolchain-003.md](./r01-avr-other-toolchain-003.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：生成 HEX/size（ATmega4809 (megaAVR 0-series) · R01-003） |
| [r01-avr-other-toolchain-004.md](./r01-avr-other-toolchain-004.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：Arduino CLI 编译（ATmega32A · R01-004） |
| [r01-avr-other-toolchain-005.md](./r01-avr-other-toolchain-005.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：反汇编/调试（AT90USB1286 · R01-005） |
| [r01-avr-other-toolchain-006.md](./r01-avr-other-toolchain-006.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：Arduino CLI 上传（ATmega16/32 · R01-006） |
| [r01-avr-other-toolchain-007.md](./r01-avr-other-toolchain-007.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：avr-gcc 直接编译（ATmega1284P · R01-007） |
| [r01-avr-other-toolchain-008.md](./r01-avr-other-toolchain-008.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：烧录 bootloader（ATmega4809 (megaAVR 0-series) · R01-008） |
| [r01-avr-other-toolchain-009.md](./r01-avr-other-toolchain-009.md) | 工具链命令 | 其他 AVR | 其他 AVR 工具链命令速查表：查看开发板/端口（ATmega32A · R01-009） |
| [r01-avr-other-wiring-001.md](./r01-avr-other-wiring-001.md) | 模块接线 | 其他 AVR | 其他 AVR 模块接线速查表：SG90/MG996R 舵机（ATmega16/32 · R01-001） |
| [r01-avr-other-wiring-002.md](./r01-avr-other-wiring-002.md) | 模块接线 | 其他 AVR | 其他 AVR 模块接线速查表：MPU6050（3.3V 模块）（ATmega1284P · R01-002） |
| [r01-avr-other-wiring-003.md](./r01-avr-other-wiring-003.md) | 模块接线 | 其他 AVR | 其他 AVR 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATmega4809 (megaAVR 0-series) · R01-003） |
| [r01-avr-other-wiring-004.md](./r01-avr-other-wiring-004.md) | 模块接线 | 其他 AVR | 其他 AVR 模块接线速查表：SX1278 LoRa（ATmega32A · R01-004） |
| [r01-avr-other-wiring-005.md](./r01-avr-other-wiring-005.md) | 模块接线 | 其他 AVR | 其他 AVR 模块接线速查表：MAX485 RS485（AT90USB1286 · R01-005） |
| [r01-avr-other-wiring-006.md](./r01-avr-other-wiring-006.md) | 模块接线 | 其他 AVR | 其他 AVR 模块接线速查表：MPU6050（3.3V 模块）（ATmega16/32 · R01-006） |
| [r01-avr-other-wiring-007.md](./r01-avr-other-wiring-007.md) | 模块接线 | 其他 AVR | 其他 AVR 模块接线速查表：DHT22/DHT11（ATmega1284P · R01-007） |
| [r01-avr-toolchain-api-001.md](./r01-avr-toolchain-api-001.md) | API 对照 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP API 对照速查表：定时器中断（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-001） |
| [r01-avr-toolchain-api-002.md](./r01-avr-toolchain-api-002.md) | API 对照 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP API 对照速查表：定时器 PWM（舵机）（Arduino UNO / Nano / Mega / Pro Micro · R01-002） |
| [r01-avr-toolchain-api-003.md](./r01-avr-toolchain-api-003.md) | API 对照 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP API 对照速查表：PWM 输出（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-003） |
| [r01-avr-toolchain-api-004.md](./r01-avr-toolchain-api-004.md) | API 对照 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP API 对照速查表：休眠/省电（Arduino UNO / Nano / Mega / Pro Micro · R01-004） |
| [r01-avr-toolchain-error-001.md](./r01-avr-toolchain-error-001.md) | 错误码 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 错误码速查表：avrdude: stk500_getsync() attempt …（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-001） |
| [r01-avr-toolchain-error-002.md](./r01-avr-toolchain-error-002.md) | 错误码 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 错误码速查表：region 'text' overflowed by N byte…（Arduino UNO / Nano / Mega / Pro Micro · R01-002） |
| [r01-avr-toolchain-error-003.md](./r01-avr-toolchain-error-003.md) | 错误码 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 错误码速查表：PWM 频率不对/analogWrite 无输出（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-003） |
| [r01-avr-toolchain-error-004.md](./r01-avr-toolchain-error-004.md) | 错误码 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 错误码速查表：megaAVR 0（ATmega4809）烧录失败（Arduino UNO / Nano / Mega / Pro Micro · R01-004） |
| [r01-avr-toolchain-periph-001.md](./r01-avr-toolchain-periph-001.md) | 外设/寄存器 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 外设/寄存器速查表：SPI（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-001） |
| [r01-avr-toolchain-periph-002.md](./r01-avr-toolchain-periph-002.md) | 外设/寄存器 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 外设/寄存器速查表：EEPROM（Arduino UNO / Nano / Mega / Pro Micro · R01-002） |
| [r01-avr-toolchain-periph-003.md](./r01-avr-toolchain-periph-003.md) | 外设/寄存器 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 外设/寄存器速查表：调试与编程接口（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-003） |
| [r01-avr-toolchain-periph-004.md](./r01-avr-toolchain-periph-004.md) | 外设/寄存器 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 外设/寄存器速查表：引脚变化中断/引脚复用（Arduino UNO / Nano / Mega / Pro Micro · R01-004） |
| [r01-avr-toolchain-periph-005.md](./r01-avr-toolchain-periph-005.md) | 外设/寄存器 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 外设/寄存器速查表：睡眠模式（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-005） |
| [r01-avr-toolchain-periph-006.md](./r01-avr-toolchain-periph-006.md) | 外设/寄存器 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 外设/寄存器速查表：跨平台低功耗（Arduino UNO / Nano / Mega / Pro Micro · R01-006） |
| [r01-avr-toolchain-periph-007.md](./r01-avr-toolchain-periph-007.md) | 外设/寄存器 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 外设/寄存器速查表：跨平台低功耗（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-007） |
| [r01-avr-toolchain-periph-008.md](./r01-avr-toolchain-periph-008.md) | 外设/寄存器 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 外设/寄存器速查表：跨平台时钟树（Arduino UNO / Nano / Mega / Pro Micro · R01-008） |
| [r01-avr-toolchain-pinout-001.md](./r01-avr-toolchain-pinout-001.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：UPDI（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-001） |
| [r01-avr-toolchain-pinout-002.md](./r01-avr-toolchain-pinout-002.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：VCC 供电（Arduino UNO / Nano / Mega / Pro Micro · R01-002） |
| [r01-avr-toolchain-pinout-003.md](./r01-avr-toolchain-pinout-003.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：VCC 供电（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-003） |
| [r01-avr-toolchain-pinout-004.md](./r01-avr-toolchain-pinout-004.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：GND 共地（Arduino UNO / Nano / Mega / Pro Micro · R01-004） |
| [r01-avr-toolchain-pinout-005.md](./r01-avr-toolchain-pinout-005.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：Lock bits（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-005） |
| [r01-avr-toolchain-pinout-006.md](./r01-avr-toolchain-pinout-006.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：UART: TXD / RXD（Arduino UNO / Nano / Mega / Pro Micro · R01-006） |
| [r01-avr-toolchain-pinout-007.md](./r01-avr-toolchain-pinout-007.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：高压编程（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-007） |
| [r01-avr-toolchain-pinout-008.md](./r01-avr-toolchain-pinout-008.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：ADC/模拟输入（AVR 工具链/熔丝/ISP）（Arduino UNO / Nano / Mega / Pro Micro · R01-008） |
| [r01-avr-toolchain-pinout-009.md](./r01-avr-toolchain-pinout-009.md) | 引脚映射 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 引脚映射速查表：Bootloader 恢复（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-009） |
| [r01-avr-toolchain-porting-001.md](./r01-avr-toolchain-porting-001.md) | 移植/验证 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 STM32F1：GPIO 与引脚映射（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-001） |
| [r01-avr-toolchain-porting-002.md](./r01-avr-toolchain-porting-002.md) | 移植/验证 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时（Arduino UNO / Nano / Mega / Pro Micro · R01-002） |
| [r01-avr-toolchain-porting-003.md](./r01-avr-toolchain-porting-003.md) | 移植/验证 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-003） |
| [r01-avr-toolchain-porting-004.md](./r01-avr-toolchain-porting-004.md) | 移植/验证 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 其他 AVR：中断与定时器（Arduino UNO / Nano / Mega / Pro Micro · R01-004） |
| [r01-avr-toolchain-toolchain-001.md](./r01-avr-toolchain-toolchain-001.md) | 工具链命令 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 工具链命令速查表：设置 Lock 位（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-001） |
| [r01-avr-toolchain-toolchain-002.md](./r01-avr-toolchain-toolchain-002.md) | 工具链命令 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 工具链命令速查表：Arduino CLI 编译（Arduino UNO / Nano / Mega / Pro Micro · R01-002） |
| [r01-avr-toolchain-toolchain-003.md](./r01-avr-toolchain-toolchain-003.md) | 工具链命令 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 工具链命令速查表：USBasp 固件/跳线（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-003） |
| [r01-avr-toolchain-toolchain-004.md](./r01-avr-toolchain-toolchain-004.md) | 工具链命令 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 工具链命令速查表：工具链版本（Arduino UNO / Nano / Mega / Pro Micro · R01-004） |
| [r01-avr-toolchain-toolchain-005.md](./r01-avr-toolchain-toolchain-005.md) | 工具链命令 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 工具链命令速查表：UPDI 烧录（megaAVR 0）（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-005） |
| [r01-avr-toolchain-toolchain-006.md](./r01-avr-toolchain-toolchain-006.md) | 工具链命令 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 工具链命令速查表：USBasp 烧录（Arduino UNO / Nano / Mega / Pro Micro · R01-006） |
| [r01-avr-toolchain-wiring-001.md](./r01-avr-toolchain-wiring-001.md) | 模块接线 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 模块接线速查表：HC-SR04（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-001） |
| [r01-avr-toolchain-wiring-002.md](./r01-avr-toolchain-wiring-002.md) | 模块接线 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 模块接线速查表：LED/蜂鸣器/继电器（Arduino UNO / Nano / Mega / Pro Micro · R01-002） |
| [r01-avr-toolchain-wiring-003.md](./r01-avr-toolchain-wiring-003.md) | 模块接线 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 模块接线速查表：DHT22/DHT11（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-003） |
| [r01-avr-toolchain-wiring-004.md](./r01-avr-toolchain-wiring-004.md) | 模块接线 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 模块接线速查表：旋转编码器/按键（Arduino UNO / Nano / Mega / Pro Micro · R01-004） |
| [r01-avr-toolchain-wiring-005.md](./r01-avr-toolchain-wiring-005.md) | 模块接线 | AVR 工具链/熔丝/ISP | AVR 工具链/熔丝/ISP 模块接线速查表：WS2812B 灯带（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 · R01-005） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 300 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 6 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| atmega328p | 70 | 引脚映射 17、外设/寄存器 14、模块接线 8、工具链命令 10、错误码 7、API 对照 7、移植/验证 7 |
| atmega2560 | 45 | 引脚映射 10、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 5、API 对照 5、移植/验证 4 |
| atmega32u4 | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |
| attiny | 45 | 引脚映射 11、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 4、API 对照 4、移植/验证 5 |
| avr-other | 60 | 引脚映射 14、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 6、API 对照 6、移植/验证 6 |
| avr-toolchain | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-atmega2560-pinout-001.md](./r02-atmega2560-pinout-001.md) | 引脚映射 | atmega2560 | GPIO 输入输出与上下拉 | ATmega2560 引脚映射速查表：GPIO 输入输出与上下拉（Arduino Mega 2560 R3 · R02-001） |
| [r02-atmega2560-pinout-002.md](./r02-atmega2560-pinout-002.md) | 引脚映射 | atmega2560 | 中断引脚与边沿触发映射 | ATmega2560 引脚映射速查表：中断引脚与边沿触发映射（Arduino Mega 2560 Pro · R02-002） |
| [r02-atmega2560-pinout-003.md](./r02-atmega2560-pinout-003.md) | 引脚映射 | atmega2560 | 定时器通道与 PWM 输出引脚 | ATmega2560 引脚映射速查表：定时器通道与 PWM 输出引脚（ATmega2560-16AU（TQFP-100） · R02-003） |
| [r02-atmega2560-pinout-004.md](./r02-atmega2560-pinout-004.md) | 引脚映射 | atmega2560 | AVR 引脚复用与 ISP 调试引脚 | ATmega2560 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega2560-16CU · R02-004） |
| [r02-atmega2560-pinout-005.md](./r02-atmega2560-pinout-005.md) | 引脚映射 | atmega2560 | 低功耗唤醒引脚 | ATmega2560 引脚映射速查表：低功耗唤醒引脚（RAMPS 1.4 控制板 · R02-005） |
| [r02-atmega2560-pinout-006.md](./r02-atmega2560-pinout-006.md) | 引脚映射 | atmega2560 | 启动/Strapping 与复位引脚 | ATmega2560 引脚映射速查表：启动/Strapping 与复位引脚（Arduino Mega 2560 R3 · R02-006） |
| [r02-atmega2560-pinout-007.md](./r02-atmega2560-pinout-007.md) | 引脚映射 | atmega2560 | ADC/模拟输入与参考电压 | ATmega2560 引脚映射速查表：ADC/模拟输入与参考电压（Arduino Mega 2560 Pro · R02-007） |
| [r02-atmega2560-pinout-008.md](./r02-atmega2560-pinout-008.md) | 引脚映射 | atmega2560 | I2C/SPI/UART 复用引脚 | ATmega2560 引脚映射速查表：I2C/SPI/UART 复用引脚（ATmega2560-16AU（TQFP-100） · R02-008） |
| [r02-atmega2560-pinout-009.md](./r02-atmega2560-pinout-009.md) | 引脚映射 | atmega2560 | 板载 LED 与按键引脚 | ATmega2560 引脚映射速查表：板载 LED 与按键引脚（ATmega2560-16CU · R02-009） |
| [r02-atmega2560-pinout-010.md](./r02-atmega2560-pinout-010.md) | 引脚映射 | atmega2560 | 电源、地与去耦引脚 | ATmega2560 引脚映射速查表：电源、地与去耦引脚（RAMPS 1.4 控制板 · R02-010） |
| [r02-atmega2560-periph-001.md](./r02-atmega2560-periph-001.md) | 外设/寄存器 | atmega2560 | TCCR/OCR PWM 通道寄存器 | ATmega2560 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（Arduino Mega 2560 R3 · R02-001） |
| [r02-atmega2560-periph-002.md](./r02-atmega2560-periph-002.md) | 外设/寄存器 | atmega2560 | Timer 输出比较与安全停机 | ATmega2560 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino Mega 2560 Pro · R02-002） |
| [r02-atmega2560-periph-003.md](./r02-atmega2560-periph-003.md) | 外设/寄存器 | atmega2560 | 低功耗模式与唤醒寄存器 | ATmega2560 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega2560-16AU（TQFP-100） · R02-003） |
| [r02-atmega2560-periph-004.md](./r02-atmega2560-periph-004.md) | 外设/寄存器 | atmega2560 | WDTCSR 看门狗寄存器 | ATmega2560 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATmega2560-16CU · R02-004） |
| [r02-atmega2560-periph-005.md](./r02-atmega2560-periph-005.md) | 外设/寄存器 | atmega2560 | 外设时钟使能与复位 | ATmega2560 外设/寄存器速查表：外设时钟使能与复位（RAMPS 1.4 控制板 · R02-005） |
| [r02-atmega2560-periph-006.md](./r02-atmega2560-periph-006.md) | 外设/寄存器 | atmega2560 | DDRx/PORTx 方向与上拉寄存器 | ATmega2560 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（Arduino Mega 2560 R3 · R02-006） |
| [r02-atmega2560-periph-007.md](./r02-atmega2560-periph-007.md) | 外设/寄存器 | atmega2560 | ICP1 输入捕获与 Timer 编码 | ATmega2560 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino Mega 2560 Pro · R02-007） |
| [r02-atmega2560-periph-008.md](./r02-atmega2560-periph-008.md) | 外设/寄存器 | atmega2560 | ADC/比较器触发与采样寄存器 | ATmega2560 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega2560-16AU（TQFP-100） · R02-008） |
| [r02-atmega2560-periph-009.md](./r02-atmega2560-periph-009.md) | 外设/寄存器 | atmega2560 | Timer2 异步与睡眠定时 | ATmega2560 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega2560-16CU · R02-009） |
| [r02-atmega2560-wiring-001.md](./r02-atmega2560-wiring-001.md) | 模块接线 | atmega2560 | 光敏/LDR 与 ADC 分压 | ATmega2560 模块接线速查表：光敏/LDR 与 ADC 分压（Arduino Mega 2560 R3 · R02-001） |
| [r02-atmega2560-wiring-002.md](./r02-atmega2560-wiring-002.md) | 模块接线 | atmega2560 | 1-Wire DS18B20 温度传感器 | ATmega2560 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino Mega 2560 Pro · R02-002） |
| [r02-atmega2560-wiring-003.md](./r02-atmega2560-wiring-003.md) | 模块接线 | atmega2560 | 电机驱动 A4988/TB6612 | ATmega2560 模块接线速查表：电机驱动 A4988/TB6612（ATmega2560-16AU（TQFP-100） · R02-003） |
| [r02-atmega2560-wiring-004.md](./r02-atmega2560-wiring-004.md) | 模块接线 | atmega2560 | 旋转编码器 + 定时器正交解码 | ATmega2560 模块接线速查表：旋转编码器 + 定时器正交解码（ATmega2560-16CU · R02-004） |
| [r02-atmega2560-wiring-005.md](./r02-atmega2560-wiring-005.md) | 模块接线 | atmega2560 | 中断按键与低功耗唤醒 | ATmega2560 模块接线速查表：中断按键与低功耗唤醒（RAMPS 1.4 控制板 · R02-005） |
| [r02-atmega2560-toolchain-001.md](./r02-atmega2560-toolchain-001.md) | 工具链命令 | atmega2560 | CMake/Kconfig 配置 | ATmega2560 工具链命令速查表：CMake/Kconfig 配置（Arduino Mega 2560 R3 · R02-001） |
| [r02-atmega2560-toolchain-002.md](./r02-atmega2560-toolchain-002.md) | 工具链命令 | atmega2560 | OpenOCD/GDB 脚本 | ATmega2560 工具链命令速查表：OpenOCD/GDB 脚本（Arduino Mega 2560 Pro · R02-002） |
| [r02-atmega2560-toolchain-003.md](./r02-atmega2560-toolchain-003.md) | 工具链命令 | atmega2560 | USB/串口设备权限排查 | ATmega2560 工具链命令速查表：USB/串口设备权限排查（ATmega2560-16AU（TQFP-100） · R02-003） |
| [r02-atmega2560-toolchain-004.md](./r02-atmega2560-toolchain-004.md) | 工具链命令 | atmega2560 | 批量编译与复现构建 | ATmega2560 工具链命令速查表：批量编译与复现构建（ATmega2560-16CU · R02-004） |
| [r02-atmega2560-toolchain-005.md](./r02-atmega2560-toolchain-005.md) | 工具链命令 | atmega2560 | 迁移后的工具链切换 | ATmega2560 工具链命令速查表：迁移后的工具链切换（RAMPS 1.4 控制板 · R02-005） |
| [r02-atmega2560-toolchain-006.md](./r02-atmega2560-toolchain-006.md) | 工具链命令 | atmega2560 | SDK 安装与版本检查 | ATmega2560 工具链命令速查表：SDK 安装与版本检查（Arduino Mega 2560 R3 · R02-006） |
| [r02-atmega2560-toolchain-007.md](./r02-atmega2560-toolchain-007.md) | 工具链命令 | atmega2560 | 目标芯片/板级选择 | ATmega2560 工具链命令速查表：目标芯片/板级选择（Arduino Mega 2560 Pro · R02-007） |
| [r02-atmega2560-error-001.md](./r02-atmega2560-error-001.md) | 错误码 | atmega2560 | 跑飞/复位与栈溢出 | ATmega2560 错误码速查表：跑飞/复位与栈溢出（Arduino Mega 2560 R3 · R02-001） |
| [r02-atmega2560-error-002.md](./r02-atmega2560-error-002.md) | 错误码 | atmega2560 | GPIO 输出无效/引脚占用 | ATmega2560 错误码速查表：GPIO 输出无效/引脚占用（Arduino Mega 2560 Pro · R02-002） |
| [r02-atmega2560-error-003.md](./r02-atmega2560-error-003.md) | 错误码 | atmega2560 | 中断不进与中断风暴 | ATmega2560 错误码速查表：中断不进与中断风暴（ATmega2560-16AU（TQFP-100） · R02-003） |
| [r02-atmega2560-error-004.md](./r02-atmega2560-error-004.md) | 错误码 | atmega2560 | 定时器/PWM 无输出 | ATmega2560 错误码速查表：定时器/PWM 无输出（ATmega2560-16CU · R02-004） |
| [r02-atmega2560-error-005.md](./r02-atmega2560-error-005.md) | 错误码 | atmega2560 | 时钟/波特率偏差 | ATmega2560 错误码速查表：时钟/波特率偏差（RAMPS 1.4 控制板 · R02-005） |
| [r02-atmega2560-api-001.md](./r02-atmega2560-api-001.md) | API 对照 | atmega2560 | 低功耗进入与唤醒 API | ATmega2560 API 对照速查表：低功耗进入与唤醒 API（Arduino Mega 2560 R3 · R02-001） |
| [r02-atmega2560-api-002.md](./r02-atmega2560-api-002.md) | API 对照 | atmega2560 | 看门狗 API | ATmega2560 API 对照速查表：看门狗 API（Arduino Mega 2560 Pro · R02-002） |
| [r02-atmega2560-api-003.md](./r02-atmega2560-api-003.md) | API 对照 | atmega2560 | RTC/低功耗定时 API | ATmega2560 API 对照速查表：RTC/低功耗定时 API（ATmega2560-16AU（TQFP-100） · R02-003） |
| [r02-atmega2560-api-004.md](./r02-atmega2560-api-004.md) | API 对照 | atmega2560 | 外设时钟配置 API | ATmega2560 API 对照速查表：外设时钟配置 API（ATmega2560-16CU · R02-004） |
| [r02-atmega2560-api-005.md](./r02-atmega2560-api-005.md) | API 对照 | atmega2560 | GPIO 复用/引脚配置 API | ATmega2560 API 对照速查表：GPIO 复用/引脚配置 API（RAMPS 1.4 控制板 · R02-005） |
| [r02-atmega2560-porting-001.md](./r02-atmega2560-porting-001.md) | 移植/验证 | atmega2560 | 引脚复用与启动约束迁移 | ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——引脚复用与启动约束迁移（ATtiny → ATmega2560 · R02-001） |
| [r02-atmega2560-porting-002.md](./r02-atmega2560-porting-002.md) | 移植/验证 | atmega2560 | RTOS/SDK 适配迁移 | ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——RTOS/SDK 适配迁移（STM32F1 → ATmega2560 · R02-002） |
| [r02-atmega2560-porting-003.md](./r02-atmega2560-porting-003.md) | 移植/验证 | atmega2560 | 调试引脚与烧录接口迁移 | ATmega2560 移植/验证速查表：从 其他 AVR 迁到 ATmega2560——调试引脚与烧录接口迁移（其他 AVR → ATmega2560 · R02-003） |
| [r02-atmega2560-porting-004.md](./r02-atmega2560-porting-004.md) | 移植/验证 | atmega2560 | RTC/低功耗定时迁移 | ATmega2560 移植/验证速查表：从 ESP32-S3 迁到 ATmega2560——RTC/低功耗定时迁移（ESP32-S3 → ATmega2560 · R02-004） |
| [r02-atmega328p-pinout-001.md](./r02-atmega328p-pinout-001.md) | 引脚映射 | atmega328p | GPIO 输入输出与上下拉 | ATmega328P 引脚映射速查表：GPIO 输入输出与上下拉（Arduino Uno R3 · R02-001） |
| [r02-atmega328p-pinout-002.md](./r02-atmega328p-pinout-002.md) | 引脚映射 | atmega328p | 中断引脚与边沿触发映射 | ATmega328P 引脚映射速查表：中断引脚与边沿触发映射（Arduino Nano V3 · R02-002） |
| [r02-atmega328p-pinout-003.md](./r02-atmega328p-pinout-003.md) | 引脚映射 | atmega328p | 定时器通道与 PWM 输出引脚 | ATmega328P 引脚映射速查表：定时器通道与 PWM 输出引脚（ATmega328P-PU（DIP-28） · R02-003） |
| [r02-atmega328p-pinout-004.md](./r02-atmega328p-pinout-004.md) | 引脚映射 | atmega328p | AVR 引脚复用与 ISP 调试引脚 | ATmega328P 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega328P-AU（TQFP-32） · R02-004） |
| [r02-atmega328p-pinout-005.md](./r02-atmega328p-pinout-005.md) | 引脚映射 | atmega328p | 低功耗唤醒引脚 | ATmega328P 引脚映射速查表：低功耗唤醒引脚（Pro Mini 3.3V/5V · R02-005） |
| [r02-atmega328p-pinout-006.md](./r02-atmega328p-pinout-006.md) | 引脚映射 | atmega328p | 启动/Strapping 与复位引脚 | ATmega328P 引脚映射速查表：启动/Strapping 与复位引脚（Arduino Uno R3 · R02-006） |
| [r02-atmega328p-pinout-007.md](./r02-atmega328p-pinout-007.md) | 引脚映射 | atmega328p | ADC/模拟输入与参考电压 | ATmega328P 引脚映射速查表：ADC/模拟输入与参考电压（Arduino Nano V3 · R02-007） |
| [r02-atmega328p-pinout-008.md](./r02-atmega328p-pinout-008.md) | 引脚映射 | atmega328p | I2C/SPI/UART 复用引脚 | ATmega328P 引脚映射速查表：I2C/SPI/UART 复用引脚（ATmega328P-PU（DIP-28） · R02-008） |
| [r02-atmega328p-pinout-009.md](./r02-atmega328p-pinout-009.md) | 引脚映射 | atmega328p | 板载 LED 与按键引脚 | ATmega328P 引脚映射速查表：板载 LED 与按键引脚（ATmega328P-AU（TQFP-32） · R02-009） |
| [r02-atmega328p-pinout-010.md](./r02-atmega328p-pinout-010.md) | 引脚映射 | atmega328p | 电源、地与去耦引脚 | ATmega328P 引脚映射速查表：电源、地与去耦引脚（Pro Mini 3.3V/5V · R02-010） |
| [r02-atmega328p-pinout-011.md](./r02-atmega328p-pinout-011.md) | 引脚映射 | atmega328p | 晶振与时钟引脚 | ATmega328P 引脚映射速查表：晶振与时钟引脚（Arduino Uno R3 · R02-011） |
| [r02-atmega328p-pinout-012.md](./r02-atmega328p-pinout-012.md) | 引脚映射 | atmega328p | USB/SWD/JTAG/ISP 调试接口 | ATmega328P 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Arduino Nano V3 · R02-012） |
| [r02-atmega328p-pinout-013.md](./r02-atmega328p-pinout-013.md) | 引脚映射 | atmega328p | Flash/PSRAM 占用引脚 | ATmega328P 引脚映射速查表：Flash/PSRAM 占用引脚（ATmega328P-PU（DIP-28） · R02-013） |
| [r02-atmega328p-pinout-014.md](./r02-atmega328p-pinout-014.md) | 引脚映射 | atmega328p | 外部中断引脚优先级与分组 | ATmega328P 引脚映射速查表：外部中断引脚优先级与分组（ATmega328P-AU（TQFP-32） · R02-014） |
| [r02-atmega328p-pinout-015.md](./r02-atmega328p-pinout-015.md) | 引脚映射 | atmega328p | 定时器输入捕获/编码器引脚 | ATmega328P 引脚映射速查表：定时器输入捕获/编码器引脚（Pro Mini 3.3V/5V · R02-015） |
| [r02-atmega328p-pinout-016.md](./r02-atmega328p-pinout-016.md) | 引脚映射 | atmega328p | 看门狗与低功耗定时引脚 | ATmega328P 引脚映射速查表：看门狗与低功耗定时引脚（Arduino Uno R3 · R02-016） |
| [r02-atmega328p-pinout-017.md](./r02-atmega328p-pinout-017.md) | 引脚映射 | atmega328p | 电机驱动/舵机 PWM 引脚 | ATmega328P 引脚映射速查表：电机驱动/舵机 PWM 引脚（Arduino Nano V3 · R02-017） |
| [r02-atmega328p-periph-001.md](./r02-atmega328p-periph-001.md) | 外设/寄存器 | atmega328p | TCCR/OCR PWM 通道寄存器 | ATmega328P 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（Arduino Uno R3 · R02-001） |
| [r02-atmega328p-periph-002.md](./r02-atmega328p-periph-002.md) | 外设/寄存器 | atmega328p | Timer 输出比较与安全停机 | ATmega328P 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino Nano V3 · R02-002） |
| [r02-atmega328p-periph-003.md](./r02-atmega328p-periph-003.md) | 外设/寄存器 | atmega328p | 低功耗模式与唤醒寄存器 | ATmega328P 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega328P-PU（DIP-28） · R02-003） |
| [r02-atmega328p-periph-004.md](./r02-atmega328p-periph-004.md) | 外设/寄存器 | atmega328p | WDTCSR 看门狗寄存器 | ATmega328P 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATmega328P-AU（TQFP-32） · R02-004） |
| [r02-atmega328p-periph-005.md](./r02-atmega328p-periph-005.md) | 外设/寄存器 | atmega328p | 外设时钟使能与复位 | ATmega328P 外设/寄存器速查表：外设时钟使能与复位（Pro Mini 3.3V/5V · R02-005） |
| [r02-atmega328p-periph-006.md](./r02-atmega328p-periph-006.md) | 外设/寄存器 | atmega328p | DDRx/PORTx 方向与上拉寄存器 | ATmega328P 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（Arduino Uno R3 · R02-006） |
| [r02-atmega328p-periph-007.md](./r02-atmega328p-periph-007.md) | 外设/寄存器 | atmega328p | ICP1 输入捕获与 Timer 编码 | ATmega328P 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino Nano V3 · R02-007） |
| [r02-atmega328p-periph-008.md](./r02-atmega328p-periph-008.md) | 外设/寄存器 | atmega328p | ADC/比较器触发与采样寄存器 | ATmega328P 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega328P-PU（DIP-28） · R02-008） |
| [r02-atmega328p-periph-009.md](./r02-atmega328p-periph-009.md) | 外设/寄存器 | atmega328p | Timer2 异步与睡眠定时 | ATmega328P 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega328P-AU（TQFP-32） · R02-009） |
| [r02-atmega328p-periph-010.md](./r02-atmega328p-periph-010.md) | 外设/寄存器 | atmega328p | Timer 比较匹配中断与外设联动 | ATmega328P 外设/寄存器速查表：Timer 比较匹配中断与外设联动（Pro Mini 3.3V/5V · R02-010） |
| [r02-atmega328p-periph-011.md](./r02-atmega328p-periph-011.md) | 外设/寄存器 | atmega328p | 中断优先级与向量表配置 | ATmega328P 外设/寄存器速查表：中断优先级与向量表配置（Arduino Uno R3 · R02-011） |
| [r02-atmega328p-periph-012.md](./r02-atmega328p-periph-012.md) | 外设/寄存器 | atmega328p | 复位源/启动配置/BOOT 寄存器 | ATmega328P 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Arduino Nano V3 · R02-012） |
| [r02-atmega328p-periph-013.md](./r02-atmega328p-periph-013.md) | 外设/寄存器 | atmega328p | 调试寄存器与断点观测 | ATmega328P 外设/寄存器速查表：调试寄存器与断点观测（ATmega328P-PU（DIP-28） · R02-013） |
| [r02-atmega328p-periph-014.md](./r02-atmega328p-periph-014.md) | 外设/寄存器 | atmega328p | GPIO 原子置位/翻转寄存器 | ATmega328P 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（ATmega328P-AU（TQFP-32） · R02-014） |
| [r02-atmega328p-wiring-001.md](./r02-atmega328p-wiring-001.md) | 模块接线 | atmega328p | 光敏/LDR 与 ADC 分压 | ATmega328P 模块接线速查表：光敏/LDR 与 ADC 分压（Arduino Uno R3 · R02-001） |
| [r02-atmega328p-wiring-002.md](./r02-atmega328p-wiring-002.md) | 模块接线 | atmega328p | 1-Wire DS18B20 温度传感器 | ATmega328P 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino Nano V3 · R02-002） |
| [r02-atmega328p-wiring-003.md](./r02-atmega328p-wiring-003.md) | 模块接线 | atmega328p | 电机驱动 A4988/TB6612 | ATmega328P 模块接线速查表：电机驱动 A4988/TB6612（ATmega328P-PU（DIP-28） · R02-003） |
| [r02-atmega328p-wiring-004.md](./r02-atmega328p-wiring-004.md) | 模块接线 | atmega328p | 旋转编码器 + 定时器正交解码 | ATmega328P 模块接线速查表：旋转编码器 + 定时器正交解码（ATmega328P-AU（TQFP-32） · R02-004） |
| [r02-atmega328p-wiring-005.md](./r02-atmega328p-wiring-005.md) | 模块接线 | atmega328p | 中断按键与低功耗唤醒 | ATmega328P 模块接线速查表：中断按键与低功耗唤醒（Pro Mini 3.3V/5V · R02-005） |
| [r02-atmega328p-wiring-006.md](./r02-atmega328p-wiring-006.md) | 模块接线 | atmega328p | 多模块共地与电源分配 | ATmega328P 模块接线速查表：多模块共地与电源分配（Arduino Uno R3 · R02-006） |
| [r02-atmega328p-wiring-007.md](./r02-atmega328p-wiring-007.md) | 模块接线 | atmega328p | 电平转换 3.3V/5V 模块 | ATmega328P 模块接线速查表：电平转换 3.3V/5V 模块（Arduino Nano V3 · R02-007） |
| [r02-atmega328p-wiring-008.md](./r02-atmega328p-wiring-008.md) | 模块接线 | atmega328p | 看门狗复位与外部复位电路 | ATmega328P 模块接线速查表：看门狗复位与外部复位电路（ATmega328P-PU（DIP-28） · R02-008） |
| [r02-atmega328p-toolchain-001.md](./r02-atmega328p-toolchain-001.md) | 工具链命令 | atmega328p | CMake/Kconfig 配置 | ATmega328P 工具链命令速查表：CMake/Kconfig 配置（Arduino Uno R3 · R02-001） |
| [r02-atmega328p-toolchain-002.md](./r02-atmega328p-toolchain-002.md) | 工具链命令 | atmega328p | OpenOCD/GDB 脚本 | ATmega328P 工具链命令速查表：OpenOCD/GDB 脚本（Arduino Nano V3 · R02-002） |
| [r02-atmega328p-toolchain-003.md](./r02-atmega328p-toolchain-003.md) | 工具链命令 | atmega328p | USB/串口设备权限排查 | ATmega328P 工具链命令速查表：USB/串口设备权限排查（ATmega328P-PU（DIP-28） · R02-003） |
| [r02-atmega328p-toolchain-004.md](./r02-atmega328p-toolchain-004.md) | 工具链命令 | atmega328p | 批量编译与复现构建 | ATmega328P 工具链命令速查表：批量编译与复现构建（ATmega328P-AU（TQFP-32） · R02-004） |
| [r02-atmega328p-toolchain-005.md](./r02-atmega328p-toolchain-005.md) | 工具链命令 | atmega328p | 迁移后的工具链切换 | ATmega328P 工具链命令速查表：迁移后的工具链切换（Pro Mini 3.3V/5V · R02-005） |
| [r02-atmega328p-toolchain-006.md](./r02-atmega328p-toolchain-006.md) | 工具链命令 | atmega328p | SDK 安装与版本检查 | ATmega328P 工具链命令速查表：SDK 安装与版本检查（Arduino Uno R3 · R02-006） |
| [r02-atmega328p-toolchain-007.md](./r02-atmega328p-toolchain-007.md) | 工具链命令 | atmega328p | 目标芯片/板级选择 | ATmega328P 工具链命令速查表：目标芯片/板级选择（Arduino Nano V3 · R02-007） |
| [r02-atmega328p-toolchain-008.md](./r02-atmega328p-toolchain-008.md) | 工具链命令 | atmega328p | 构建与编译命令 | ATmega328P 工具链命令速查表：构建与编译命令（ATmega328P-PU（DIP-28） · R02-008） |
| [r02-atmega328p-toolchain-009.md](./r02-atmega328p-toolchain-009.md) | 工具链命令 | atmega328p | 烧录与下载命令 | ATmega328P 工具链命令速查表：烧录与下载命令（ATmega328P-AU（TQFP-32） · R02-009） |
| [r02-atmega328p-toolchain-010.md](./r02-atmega328p-toolchain-010.md) | 工具链命令 | atmega328p | 调试器连接与 GDB | ATmega328P 工具链命令速查表：调试器连接与 GDB（Pro Mini 3.3V/5V · R02-010） |
| [r02-atmega328p-error-001.md](./r02-atmega328p-error-001.md) | 错误码 | atmega328p | 跑飞/复位与栈溢出 | ATmega328P 错误码速查表：跑飞/复位与栈溢出（Arduino Uno R3 · R02-001） |
| [r02-atmega328p-error-002.md](./r02-atmega328p-error-002.md) | 错误码 | atmega328p | GPIO 输出无效/引脚占用 | ATmega328P 错误码速查表：GPIO 输出无效/引脚占用（Arduino Nano V3 · R02-002） |
| [r02-atmega328p-error-003.md](./r02-atmega328p-error-003.md) | 错误码 | atmega328p | 中断不进与中断风暴 | ATmega328P 错误码速查表：中断不进与中断风暴（ATmega328P-PU（DIP-28） · R02-003） |
| [r02-atmega328p-error-004.md](./r02-atmega328p-error-004.md) | 错误码 | atmega328p | 定时器/PWM 无输出 | ATmega328P 错误码速查表：定时器/PWM 无输出（ATmega328P-AU（TQFP-32） · R02-004） |
| [r02-atmega328p-error-005.md](./r02-atmega328p-error-005.md) | 错误码 | atmega328p | 时钟/波特率偏差 | ATmega328P 错误码速查表：时钟/波特率偏差（Pro Mini 3.3V/5V · R02-005） |
| [r02-atmega328p-error-006.md](./r02-atmega328p-error-006.md) | 错误码 | atmega328p | 低功耗无法唤醒/电流偏高 | ATmega328P 错误码速查表：低功耗无法唤醒/电流偏高（Arduino Uno R3 · R02-006） |
| [r02-atmega328p-error-007.md](./r02-atmega328p-error-007.md) | 错误码 | atmega328p | 看门狗复位循环 | ATmega328P 错误码速查表：看门狗复位循环（Arduino Nano V3 · R02-007） |
| [r02-atmega328p-api-001.md](./r02-atmega328p-api-001.md) | API 对照 | atmega328p | 低功耗进入与唤醒 API | ATmega328P API 对照速查表：低功耗进入与唤醒 API（Arduino Uno R3 · R02-001） |
| [r02-atmega328p-api-002.md](./r02-atmega328p-api-002.md) | API 对照 | atmega328p | 看门狗 API | ATmega328P API 对照速查表：看门狗 API（Arduino Nano V3 · R02-002） |
| [r02-atmega328p-api-003.md](./r02-atmega328p-api-003.md) | API 对照 | atmega328p | RTC/低功耗定时 API | ATmega328P API 对照速查表：RTC/低功耗定时 API（ATmega328P-PU（DIP-28） · R02-003） |
| [r02-atmega328p-api-004.md](./r02-atmega328p-api-004.md) | API 对照 | atmega328p | 外设时钟配置 API | ATmega328P API 对照速查表：外设时钟配置 API（ATmega328P-AU（TQFP-32） · R02-004） |
| [r02-atmega328p-api-005.md](./r02-atmega328p-api-005.md) | API 对照 | atmega328p | GPIO 复用/引脚配置 API | ATmega328P API 对照速查表：GPIO 复用/引脚配置 API（Pro Mini 3.3V/5V · R02-005） |
| [r02-atmega328p-api-006.md](./r02-atmega328p-api-006.md) | API 对照 | atmega328p | 中断使能与向量 API | ATmega328P API 对照速查表：中断使能与向量 API（Arduino Uno R3 · R02-006） |
| [r02-atmega328p-api-007.md](./r02-atmega328p-api-007.md) | API 对照 | atmega328p | 延时/系统时基 API | ATmega328P API 对照速查表：延时/系统时基 API（Arduino Nano V3 · R02-007） |
| [r02-atmega328p-porting-001.md](./r02-atmega328p-porting-001.md) | 移植/验证 | atmega328p | 引脚复用与启动约束迁移 | ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——引脚复用与启动约束迁移（ESP32-S3 → ATmega328P · R02-001） |
| [r02-atmega328p-porting-002.md](./r02-atmega328p-porting-002.md) | 移植/验证 | atmega328p | RTOS/SDK 适配迁移 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——RTOS/SDK 适配迁移（ATmega2560 → ATmega328P · R02-002） |
| [r02-atmega328p-porting-003.md](./r02-atmega328p-porting-003.md) | 移植/验证 | atmega328p | 调试引脚与烧录接口迁移 | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——调试引脚与烧录接口迁移（ATtiny → ATmega328P · R02-003） |
| [r02-atmega328p-porting-004.md](./r02-atmega328p-porting-004.md) | 移植/验证 | atmega328p | RTC/低功耗定时迁移 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——RTC/低功耗定时迁移（ATmega2560 → ATmega328P · R02-004） |
| [r02-atmega328p-porting-005.md](./r02-atmega328p-porting-005.md) | 移植/验证 | atmega328p | ADC/比较器迁移 | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——ADC/比较器迁移（STM32F1 → ATmega328P · R02-005） |
| [r02-atmega328p-porting-006.md](./r02-atmega328p-porting-006.md) | 移植/验证 | atmega328p | DMA/缓存一致性迁移 | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——DMA/缓存一致性迁移（STM32F1 → ATmega328P · R02-006） |
| [r02-atmega328p-porting-007.md](./r02-atmega328p-porting-007.md) | 移植/验证 | atmega328p | 错误码/日志语义迁移 | ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——错误码/日志语义迁移（其他 AVR → ATmega328P · R02-007） |
| [r02-atmega32u4-pinout-001.md](./r02-atmega32u4-pinout-001.md) | 引脚映射 | atmega32u4 | GPIO 输入输出与上下拉 | ATmega32U4 引脚映射速查表：GPIO 输入输出与上下拉（Arduino Leonardo · R02-001） |
| [r02-atmega32u4-pinout-002.md](./r02-atmega32u4-pinout-002.md) | 引脚映射 | atmega32u4 | 中断引脚与边沿触发映射 | ATmega32U4 引脚映射速查表：中断引脚与边沿触发映射（Arduino Micro · R02-002） |
| [r02-atmega32u4-pinout-003.md](./r02-atmega32u4-pinout-003.md) | 引脚映射 | atmega32u4 | 定时器通道与 PWM 输出引脚 | ATmega32U4 引脚映射速查表：定时器通道与 PWM 输出引脚（Pro Micro 5V/16MHz · R02-003） |
| [r02-atmega32u4-pinout-004.md](./r02-atmega32u4-pinout-004.md) | 引脚映射 | atmega32u4 | AVR 引脚复用与 ISP 调试引脚 | ATmega32U4 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega32U4-AU（TQFP-44） · R02-004） |
| [r02-atmega32u4-pinout-005.md](./r02-atmega32u4-pinout-005.md) | 引脚映射 | atmega32u4 | 低功耗唤醒引脚 | ATmega32U4 引脚映射速查表：低功耗唤醒引脚（ATmega32U4-MU（QFN-44） · R02-005） |
| [r02-atmega32u4-pinout-006.md](./r02-atmega32u4-pinout-006.md) | 引脚映射 | atmega32u4 | 启动/Strapping 与复位引脚 | ATmega32U4 引脚映射速查表：启动/Strapping 与复位引脚（Arduino Leonardo · R02-006） |
| [r02-atmega32u4-pinout-007.md](./r02-atmega32u4-pinout-007.md) | 引脚映射 | atmega32u4 | ADC/模拟输入与参考电压 | ATmega32U4 引脚映射速查表：ADC/模拟输入与参考电压（Arduino Micro · R02-007） |
| [r02-atmega32u4-pinout-008.md](./r02-atmega32u4-pinout-008.md) | 引脚映射 | atmega32u4 | I2C/SPI/UART 复用引脚 | ATmega32U4 引脚映射速查表：I2C/SPI/UART 复用引脚（Pro Micro 5V/16MHz · R02-008） |
| [r02-atmega32u4-pinout-009.md](./r02-atmega32u4-pinout-009.md) | 引脚映射 | atmega32u4 | 板载 LED 与按键引脚 | ATmega32U4 引脚映射速查表：板载 LED 与按键引脚（ATmega32U4-AU（TQFP-44） · R02-009） |
| [r02-atmega32u4-periph-001.md](./r02-atmega32u4-periph-001.md) | 外设/寄存器 | atmega32u4 | TCCR/OCR PWM 通道寄存器 | ATmega32U4 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（Arduino Leonardo · R02-001） |
| [r02-atmega32u4-periph-002.md](./r02-atmega32u4-periph-002.md) | 外设/寄存器 | atmega32u4 | Timer 输出比较与安全停机 | ATmega32U4 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino Micro · R02-002） |
| [r02-atmega32u4-periph-003.md](./r02-atmega32u4-periph-003.md) | 外设/寄存器 | atmega32u4 | 低功耗模式与唤醒寄存器 | ATmega32U4 外设/寄存器速查表：低功耗模式与唤醒寄存器（Pro Micro 5V/16MHz · R02-003） |
| [r02-atmega32u4-periph-004.md](./r02-atmega32u4-periph-004.md) | 外设/寄存器 | atmega32u4 | WDTCSR 看门狗寄存器 | ATmega32U4 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATmega32U4-AU（TQFP-44） · R02-004） |
| [r02-atmega32u4-periph-005.md](./r02-atmega32u4-periph-005.md) | 外设/寄存器 | atmega32u4 | 外设时钟使能与复位 | ATmega32U4 外设/寄存器速查表：外设时钟使能与复位（ATmega32U4-MU（QFN-44） · R02-005） |
| [r02-atmega32u4-periph-006.md](./r02-atmega32u4-periph-006.md) | 外设/寄存器 | atmega32u4 | DDRx/PORTx 方向与上拉寄存器 | ATmega32U4 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（Arduino Leonardo · R02-006） |
| [r02-atmega32u4-periph-007.md](./r02-atmega32u4-periph-007.md) | 外设/寄存器 | atmega32u4 | ICP1 输入捕获与 Timer 编码 | ATmega32U4 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino Micro · R02-007） |
| [r02-atmega32u4-periph-008.md](./r02-atmega32u4-periph-008.md) | 外设/寄存器 | atmega32u4 | ADC/比较器触发与采样寄存器 | ATmega32U4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Pro Micro 5V/16MHz · R02-008） |
| [r02-atmega32u4-wiring-001.md](./r02-atmega32u4-wiring-001.md) | 模块接线 | atmega32u4 | 光敏/LDR 与 ADC 分压 | ATmega32U4 模块接线速查表：光敏/LDR 与 ADC 分压（Arduino Leonardo · R02-001） |
| [r02-atmega32u4-wiring-002.md](./r02-atmega32u4-wiring-002.md) | 模块接线 | atmega32u4 | 1-Wire DS18B20 温度传感器 | ATmega32U4 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino Micro · R02-002） |
| [r02-atmega32u4-wiring-003.md](./r02-atmega32u4-wiring-003.md) | 模块接线 | atmega32u4 | 电机驱动 A4988/TB6612 | ATmega32U4 模块接线速查表：电机驱动 A4988/TB6612（Pro Micro 5V/16MHz · R02-003） |
| [r02-atmega32u4-wiring-004.md](./r02-atmega32u4-wiring-004.md) | 模块接线 | atmega32u4 | 旋转编码器 + 定时器正交解码 | ATmega32U4 模块接线速查表：旋转编码器 + 定时器正交解码（ATmega32U4-AU（TQFP-44） · R02-004） |
| [r02-atmega32u4-wiring-005.md](./r02-atmega32u4-wiring-005.md) | 模块接线 | atmega32u4 | 中断按键与低功耗唤醒 | ATmega32U4 模块接线速查表：中断按键与低功耗唤醒（ATmega32U4-MU（QFN-44） · R02-005） |
| [r02-atmega32u4-toolchain-001.md](./r02-atmega32u4-toolchain-001.md) | 工具链命令 | atmega32u4 | CMake/Kconfig 配置 | ATmega32U4 工具链命令速查表：CMake/Kconfig 配置（Arduino Leonardo · R02-001） |
| [r02-atmega32u4-toolchain-002.md](./r02-atmega32u4-toolchain-002.md) | 工具链命令 | atmega32u4 | OpenOCD/GDB 脚本 | ATmega32U4 工具链命令速查表：OpenOCD/GDB 脚本（Arduino Micro · R02-002） |
| [r02-atmega32u4-toolchain-003.md](./r02-atmega32u4-toolchain-003.md) | 工具链命令 | atmega32u4 | USB/串口设备权限排查 | ATmega32U4 工具链命令速查表：USB/串口设备权限排查（Pro Micro 5V/16MHz · R02-003） |
| [r02-atmega32u4-toolchain-004.md](./r02-atmega32u4-toolchain-004.md) | 工具链命令 | atmega32u4 | 批量编译与复现构建 | ATmega32U4 工具链命令速查表：批量编译与复现构建（ATmega32U4-AU（TQFP-44） · R02-004） |
| [r02-atmega32u4-toolchain-005.md](./r02-atmega32u4-toolchain-005.md) | 工具链命令 | atmega32u4 | 迁移后的工具链切换 | ATmega32U4 工具链命令速查表：迁移后的工具链切换（ATmega32U4-MU（QFN-44） · R02-005） |
| [r02-atmega32u4-toolchain-006.md](./r02-atmega32u4-toolchain-006.md) | 工具链命令 | atmega32u4 | SDK 安装与版本检查 | ATmega32U4 工具链命令速查表：SDK 安装与版本检查（Arduino Leonardo · R02-006） |
| [r02-atmega32u4-error-001.md](./r02-atmega32u4-error-001.md) | 错误码 | atmega32u4 | 跑飞/复位与栈溢出 | ATmega32U4 错误码速查表：跑飞/复位与栈溢出（Arduino Leonardo · R02-001） |
| [r02-atmega32u4-error-002.md](./r02-atmega32u4-error-002.md) | 错误码 | atmega32u4 | GPIO 输出无效/引脚占用 | ATmega32U4 错误码速查表：GPIO 输出无效/引脚占用（Arduino Micro · R02-002） |
| [r02-atmega32u4-error-003.md](./r02-atmega32u4-error-003.md) | 错误码 | atmega32u4 | 中断不进与中断风暴 | ATmega32U4 错误码速查表：中断不进与中断风暴（Pro Micro 5V/16MHz · R02-003） |
| [r02-atmega32u4-error-004.md](./r02-atmega32u4-error-004.md) | 错误码 | atmega32u4 | 定时器/PWM 无输出 | ATmega32U4 错误码速查表：定时器/PWM 无输出（ATmega32U4-AU（TQFP-44） · R02-004） |
| [r02-atmega32u4-api-001.md](./r02-atmega32u4-api-001.md) | API 对照 | atmega32u4 | 低功耗进入与唤醒 API | ATmega32U4 API 对照速查表：低功耗进入与唤醒 API（Arduino Leonardo · R02-001） |
| [r02-atmega32u4-api-002.md](./r02-atmega32u4-api-002.md) | API 对照 | atmega32u4 | 看门狗 API | ATmega32U4 API 对照速查表：看门狗 API（Arduino Micro · R02-002） |
| [r02-atmega32u4-api-003.md](./r02-atmega32u4-api-003.md) | API 对照 | atmega32u4 | RTC/低功耗定时 API | ATmega32U4 API 对照速查表：RTC/低功耗定时 API（Pro Micro 5V/16MHz · R02-003） |
| [r02-atmega32u4-api-004.md](./r02-atmega32u4-api-004.md) | API 对照 | atmega32u4 | 外设时钟配置 API | ATmega32U4 API 对照速查表：外设时钟配置 API（ATmega32U4-AU（TQFP-44） · R02-004） |
| [r02-atmega32u4-porting-001.md](./r02-atmega32u4-porting-001.md) | 移植/验证 | atmega32u4 | 引脚复用与启动约束迁移 | ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——引脚复用与启动约束迁移（STM32F1 → ATmega32U4 · R02-001） |
| [r02-atmega32u4-porting-002.md](./r02-atmega32u4-porting-002.md) | 移植/验证 | atmega32u4 | RTOS/SDK 适配迁移 | ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——RTOS/SDK 适配迁移（STM32F1 → ATmega32U4 · R02-002） |
| [r02-atmega32u4-porting-003.md](./r02-atmega32u4-porting-003.md) | 移植/验证 | atmega32u4 | 调试引脚与烧录接口迁移 | ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——调试引脚与烧录接口迁移（ESP32-S3 → ATmega32U4 · R02-003） |
| [r02-atmega32u4-porting-004.md](./r02-atmega32u4-porting-004.md) | 移植/验证 | atmega32u4 | RTC/低功耗定时迁移 | ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——RTC/低功耗定时迁移（其他 AVR → ATmega32U4 · R02-004） |
| [r02-attiny-pinout-001.md](./r02-attiny-pinout-001.md) | 引脚映射 | attiny | GPIO 输入输出与上下拉 | ATtiny 引脚映射速查表：GPIO 输入输出与上下拉（ATtiny85-20PU · R02-001） |
| [r02-attiny-pinout-002.md](./r02-attiny-pinout-002.md) | 引脚映射 | attiny | 中断引脚与边沿触发映射 | ATtiny 引脚映射速查表：中断引脚与边沿触发映射（ATtiny84A · R02-002） |
| [r02-attiny-pinout-003.md](./r02-attiny-pinout-003.md) | 引脚映射 | attiny | 定时器通道与 PWM 输出引脚 | ATtiny 引脚映射速查表：定时器通道与 PWM 输出引脚（ATtiny25/45/85 · R02-003） |
| [r02-attiny-pinout-004.md](./r02-attiny-pinout-004.md) | 引脚映射 | attiny | AVR 引脚复用与 ISP 调试引脚 | ATtiny 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATtiny1616（tinyAVR 1-series） · R02-004） |
| [r02-attiny-pinout-005.md](./r02-attiny-pinout-005.md) | 引脚映射 | attiny | 低功耗唤醒引脚 | ATtiny 引脚映射速查表：低功耗唤醒引脚（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R02-005） |
| [r02-attiny-pinout-006.md](./r02-attiny-pinout-006.md) | 引脚映射 | attiny | 启动/Strapping 与复位引脚 | ATtiny 引脚映射速查表：启动/Strapping 与复位引脚（ATtiny85-20PU · R02-006） |
| [r02-attiny-pinout-007.md](./r02-attiny-pinout-007.md) | 引脚映射 | attiny | ADC/模拟输入与参考电压 | ATtiny 引脚映射速查表：ADC/模拟输入与参考电压（ATtiny84A · R02-007） |
| [r02-attiny-pinout-008.md](./r02-attiny-pinout-008.md) | 引脚映射 | attiny | I2C/SPI/UART 复用引脚 | ATtiny 引脚映射速查表：I2C/SPI/UART 复用引脚（ATtiny25/45/85 · R02-008） |
| [r02-attiny-pinout-009.md](./r02-attiny-pinout-009.md) | 引脚映射 | attiny | 板载 LED 与按键引脚 | ATtiny 引脚映射速查表：板载 LED 与按键引脚（ATtiny1616（tinyAVR 1-series） · R02-009） |
| [r02-attiny-pinout-010.md](./r02-attiny-pinout-010.md) | 引脚映射 | attiny | 电源、地与去耦引脚 | ATtiny 引脚映射速查表：电源、地与去耦引脚（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R02-010） |
| [r02-attiny-pinout-011.md](./r02-attiny-pinout-011.md) | 引脚映射 | attiny | 晶振与时钟引脚 | ATtiny 引脚映射速查表：晶振与时钟引脚（ATtiny85-20PU · R02-011） |
| [r02-attiny-periph-001.md](./r02-attiny-periph-001.md) | 外设/寄存器 | attiny | TCCR/OCR PWM 通道寄存器 | ATtiny 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（ATtiny85-20PU · R02-001） |
| [r02-attiny-periph-002.md](./r02-attiny-periph-002.md) | 外设/寄存器 | attiny | Timer 输出比较与安全停机 | ATtiny 外设/寄存器速查表：Timer 输出比较与安全停机（ATtiny84A · R02-002） |
| [r02-attiny-periph-003.md](./r02-attiny-periph-003.md) | 外设/寄存器 | attiny | 低功耗模式与唤醒寄存器 | ATtiny 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATtiny25/45/85 · R02-003） |
| [r02-attiny-periph-004.md](./r02-attiny-periph-004.md) | 外设/寄存器 | attiny | WDTCSR 看门狗寄存器 | ATtiny 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATtiny1616（tinyAVR 1-series） · R02-004） |
| [r02-attiny-periph-005.md](./r02-attiny-periph-005.md) | 外设/寄存器 | attiny | 外设时钟使能与复位 | ATtiny 外设/寄存器速查表：外设时钟使能与复位（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R02-005） |
| [r02-attiny-periph-006.md](./r02-attiny-periph-006.md) | 外设/寄存器 | attiny | DDRx/PORTx 方向与上拉寄存器 | ATtiny 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（ATtiny85-20PU · R02-006） |
| [r02-attiny-periph-007.md](./r02-attiny-periph-007.md) | 外设/寄存器 | attiny | ICP1 输入捕获与 Timer 编码 | ATtiny 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（ATtiny84A · R02-007） |
| [r02-attiny-periph-008.md](./r02-attiny-periph-008.md) | 外设/寄存器 | attiny | ADC/比较器触发与采样寄存器 | ATtiny 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATtiny25/45/85 · R02-008） |
| [r02-attiny-periph-009.md](./r02-attiny-periph-009.md) | 外设/寄存器 | attiny | Timer2 异步与睡眠定时 | ATtiny 外设/寄存器速查表：Timer2 异步与睡眠定时（ATtiny1616（tinyAVR 1-series） · R02-009） |
| [r02-attiny-wiring-001.md](./r02-attiny-wiring-001.md) | 模块接线 | attiny | 光敏/LDR 与 ADC 分压 | ATtiny 模块接线速查表：光敏/LDR 与 ADC 分压（ATtiny85-20PU · R02-001） |
| [r02-attiny-wiring-002.md](./r02-attiny-wiring-002.md) | 模块接线 | attiny | 1-Wire DS18B20 温度传感器 | ATtiny 模块接线速查表：1-Wire DS18B20 温度传感器（ATtiny84A · R02-002） |
| [r02-attiny-wiring-003.md](./r02-attiny-wiring-003.md) | 模块接线 | attiny | 电机驱动 A4988/TB6612 | ATtiny 模块接线速查表：电机驱动 A4988/TB6612（ATtiny25/45/85 · R02-003） |
| [r02-attiny-wiring-004.md](./r02-attiny-wiring-004.md) | 模块接线 | attiny | 旋转编码器 + 定时器正交解码 | ATtiny 模块接线速查表：旋转编码器 + 定时器正交解码（ATtiny1616（tinyAVR 1-series） · R02-004） |
| [r02-attiny-wiring-005.md](./r02-attiny-wiring-005.md) | 模块接线 | attiny | 中断按键与低功耗唤醒 | ATtiny 模块接线速查表：中断按键与低功耗唤醒（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R02-005） |
| [r02-attiny-toolchain-001.md](./r02-attiny-toolchain-001.md) | 工具链命令 | attiny | CMake/Kconfig 配置 | ATtiny 工具链命令速查表：CMake/Kconfig 配置（ATtiny85-20PU · R02-001） |
| [r02-attiny-toolchain-002.md](./r02-attiny-toolchain-002.md) | 工具链命令 | attiny | OpenOCD/GDB 脚本 | ATtiny 工具链命令速查表：OpenOCD/GDB 脚本（ATtiny84A · R02-002） |
| [r02-attiny-toolchain-003.md](./r02-attiny-toolchain-003.md) | 工具链命令 | attiny | USB/串口设备权限排查 | ATtiny 工具链命令速查表：USB/串口设备权限排查（ATtiny25/45/85 · R02-003） |
| [r02-attiny-toolchain-004.md](./r02-attiny-toolchain-004.md) | 工具链命令 | attiny | 批量编译与复现构建 | ATtiny 工具链命令速查表：批量编译与复现构建（ATtiny1616（tinyAVR 1-series） · R02-004） |
| [r02-attiny-toolchain-005.md](./r02-attiny-toolchain-005.md) | 工具链命令 | attiny | 迁移后的工具链切换 | ATtiny 工具链命令速查表：迁移后的工具链切换（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R02-005） |
| [r02-attiny-toolchain-006.md](./r02-attiny-toolchain-006.md) | 工具链命令 | attiny | SDK 安装与版本检查 | ATtiny 工具链命令速查表：SDK 安装与版本检查（ATtiny85-20PU · R02-006） |
| [r02-attiny-toolchain-007.md](./r02-attiny-toolchain-007.md) | 工具链命令 | attiny | 目标芯片/板级选择 | ATtiny 工具链命令速查表：目标芯片/板级选择（ATtiny84A · R02-007） |
| [r02-attiny-error-001.md](./r02-attiny-error-001.md) | 错误码 | attiny | 跑飞/复位与栈溢出 | ATtiny 错误码速查表：跑飞/复位与栈溢出（ATtiny85-20PU · R02-001） |
| [r02-attiny-error-002.md](./r02-attiny-error-002.md) | 错误码 | attiny | GPIO 输出无效/引脚占用 | ATtiny 错误码速查表：GPIO 输出无效/引脚占用（ATtiny84A · R02-002） |
| [r02-attiny-error-003.md](./r02-attiny-error-003.md) | 错误码 | attiny | 中断不进与中断风暴 | ATtiny 错误码速查表：中断不进与中断风暴（ATtiny25/45/85 · R02-003） |
| [r02-attiny-error-004.md](./r02-attiny-error-004.md) | 错误码 | attiny | 定时器/PWM 无输出 | ATtiny 错误码速查表：定时器/PWM 无输出（ATtiny1616（tinyAVR 1-series） · R02-004） |
| [r02-attiny-api-001.md](./r02-attiny-api-001.md) | API 对照 | attiny | 低功耗进入与唤醒 API | ATtiny API 对照速查表：低功耗进入与唤醒 API（ATtiny85-20PU · R02-001） |
| [r02-attiny-api-002.md](./r02-attiny-api-002.md) | API 对照 | attiny | 看门狗 API | ATtiny API 对照速查表：看门狗 API（ATtiny84A · R02-002） |
| [r02-attiny-api-003.md](./r02-attiny-api-003.md) | API 对照 | attiny | RTC/低功耗定时 API | ATtiny API 对照速查表：RTC/低功耗定时 API（ATtiny25/45/85 · R02-003） |
| [r02-attiny-api-004.md](./r02-attiny-api-004.md) | API 对照 | attiny | 外设时钟配置 API | ATtiny API 对照速查表：外设时钟配置 API（ATtiny1616（tinyAVR 1-series） · R02-004） |
| [r02-attiny-porting-001.md](./r02-attiny-porting-001.md) | 移植/验证 | attiny | 引脚复用与启动约束迁移 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——引脚复用与启动约束迁移（ATmega328P → ATtiny · R02-001） |
| [r02-attiny-porting-002.md](./r02-attiny-porting-002.md) | 移植/验证 | attiny | RTOS/SDK 适配迁移 | ATtiny 移植/验证速查表：从 ESP32-S3 迁到 ATtiny——RTOS/SDK 适配迁移（ESP32-S3 → ATtiny · R02-002） |
| [r02-attiny-porting-003.md](./r02-attiny-porting-003.md) | 移植/验证 | attiny | 调试引脚与烧录接口迁移 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——调试引脚与烧录接口迁移（ATmega328P → ATtiny · R02-003） |
| [r02-attiny-porting-004.md](./r02-attiny-porting-004.md) | 移植/验证 | attiny | RTC/低功耗定时迁移 | ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——RTC/低功耗定时迁移（STM32F1 → ATtiny · R02-004） |
| [r02-attiny-porting-005.md](./r02-attiny-porting-005.md) | 移植/验证 | attiny | ADC/比较器迁移 | ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——ADC/比较器迁移（STM32F1 → ATtiny · R02-005） |
| [r02-avr-other-pinout-001.md](./r02-avr-other-pinout-001.md) | 引脚映射 | avr-other | GPIO 输入输出与上下拉 | 其他 AVR 引脚映射速查表：GPIO 输入输出与上下拉（ATmega168PA · R02-001） |
| [r02-avr-other-pinout-002.md](./r02-avr-other-pinout-002.md) | 引脚映射 | avr-other | 中断引脚与边沿触发映射 | 其他 AVR 引脚映射速查表：中断引脚与边沿触发映射（ATmega1284P · R02-002） |
| [r02-avr-other-pinout-003.md](./r02-avr-other-pinout-003.md) | 引脚映射 | avr-other | 定时器通道与 PWM 输出引脚 | 其他 AVR 引脚映射速查表：定时器通道与 PWM 输出引脚（ATmega4809（megaAVR 0-series） · R02-003） |
| [r02-avr-other-pinout-004.md](./r02-avr-other-pinout-004.md) | 引脚映射 | avr-other | AVR 引脚复用与 ISP 调试引脚 | 其他 AVR 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（AT90USB1286 · R02-004） |
| [r02-avr-other-pinout-005.md](./r02-avr-other-pinout-005.md) | 引脚映射 | avr-other | 低功耗唤醒引脚 | 其他 AVR 引脚映射速查表：低功耗唤醒引脚（ATmega128A · R02-005） |
| [r02-avr-other-pinout-006.md](./r02-avr-other-pinout-006.md) | 引脚映射 | avr-other | 启动/Strapping 与复位引脚 | 其他 AVR 引脚映射速查表：启动/Strapping 与复位引脚（ATtiny412 · R02-006） |
| [r02-avr-other-pinout-007.md](./r02-avr-other-pinout-007.md) | 引脚映射 | avr-other | ADC/模拟输入与参考电压 | 其他 AVR 引脚映射速查表：ADC/模拟输入与参考电压（ATmega168PA · R02-007） |
| [r02-avr-other-pinout-008.md](./r02-avr-other-pinout-008.md) | 引脚映射 | avr-other | I2C/SPI/UART 复用引脚 | 其他 AVR 引脚映射速查表：I2C/SPI/UART 复用引脚（ATmega1284P · R02-008） |
| [r02-avr-other-pinout-009.md](./r02-avr-other-pinout-009.md) | 引脚映射 | avr-other | 板载 LED 与按键引脚 | 其他 AVR 引脚映射速查表：板载 LED 与按键引脚（ATmega4809（megaAVR 0-series） · R02-009） |
| [r02-avr-other-pinout-010.md](./r02-avr-other-pinout-010.md) | 引脚映射 | avr-other | 电源、地与去耦引脚 | 其他 AVR 引脚映射速查表：电源、地与去耦引脚（AT90USB1286 · R02-010） |
| [r02-avr-other-pinout-011.md](./r02-avr-other-pinout-011.md) | 引脚映射 | avr-other | 晶振与时钟引脚 | 其他 AVR 引脚映射速查表：晶振与时钟引脚（ATmega128A · R02-011） |
| [r02-avr-other-pinout-012.md](./r02-avr-other-pinout-012.md) | 引脚映射 | avr-other | USB/SWD/JTAG/ISP 调试接口 | 其他 AVR 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ATtiny412 · R02-012） |
| [r02-avr-other-pinout-013.md](./r02-avr-other-pinout-013.md) | 引脚映射 | avr-other | Flash/PSRAM 占用引脚 | 其他 AVR 引脚映射速查表：Flash/PSRAM 占用引脚（ATmega168PA · R02-013） |
| [r02-avr-other-pinout-014.md](./r02-avr-other-pinout-014.md) | 引脚映射 | avr-other | 外部中断引脚优先级与分组 | 其他 AVR 引脚映射速查表：外部中断引脚优先级与分组（ATmega1284P · R02-014） |
| [r02-avr-other-periph-001.md](./r02-avr-other-periph-001.md) | 外设/寄存器 | avr-other | TCCR/OCR PWM 通道寄存器 | 其他 AVR 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（ATmega168PA · R02-001） |
| [r02-avr-other-periph-002.md](./r02-avr-other-periph-002.md) | 外设/寄存器 | avr-other | Timer 输出比较与安全停机 | 其他 AVR 外设/寄存器速查表：Timer 输出比较与安全停机（ATmega1284P · R02-002） |
| [r02-avr-other-periph-003.md](./r02-avr-other-periph-003.md) | 外设/寄存器 | avr-other | 低功耗模式与唤醒寄存器 | 其他 AVR 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega4809（megaAVR 0-series） · R02-003） |
| [r02-avr-other-periph-004.md](./r02-avr-other-periph-004.md) | 外设/寄存器 | avr-other | WDTCSR 看门狗寄存器 | 其他 AVR 外设/寄存器速查表：WDTCSR 看门狗寄存器（AT90USB1286 · R02-004） |
| [r02-avr-other-periph-005.md](./r02-avr-other-periph-005.md) | 外设/寄存器 | avr-other | 外设时钟使能与复位 | 其他 AVR 外设/寄存器速查表：外设时钟使能与复位（ATmega128A · R02-005） |
| [r02-avr-other-periph-006.md](./r02-avr-other-periph-006.md) | 外设/寄存器 | avr-other | DDRx/PORTx 方向与上拉寄存器 | 其他 AVR 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（ATtiny412 · R02-006） |
| [r02-avr-other-periph-007.md](./r02-avr-other-periph-007.md) | 外设/寄存器 | avr-other | ICP1 输入捕获与 Timer 编码 | 其他 AVR 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（ATmega168PA · R02-007） |
| [r02-avr-other-periph-008.md](./r02-avr-other-periph-008.md) | 外设/寄存器 | avr-other | ADC/比较器触发与采样寄存器 | 其他 AVR 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega1284P · R02-008） |
| [r02-avr-other-periph-009.md](./r02-avr-other-periph-009.md) | 外设/寄存器 | avr-other | Timer2 异步与睡眠定时 | 其他 AVR 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega4809（megaAVR 0-series） · R02-009） |
| [r02-avr-other-periph-010.md](./r02-avr-other-periph-010.md) | 外设/寄存器 | avr-other | Timer 比较匹配中断与外设联动 | 其他 AVR 外设/寄存器速查表：Timer 比较匹配中断与外设联动（AT90USB1286 · R02-010） |
| [r02-avr-other-periph-011.md](./r02-avr-other-periph-011.md) | 外设/寄存器 | avr-other | 中断优先级与向量表配置 | 其他 AVR 外设/寄存器速查表：中断优先级与向量表配置（ATmega128A · R02-011） |
| [r02-avr-other-periph-012.md](./r02-avr-other-periph-012.md) | 外设/寄存器 | avr-other | 复位源/启动配置/BOOT 寄存器 | 其他 AVR 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ATtiny412 · R02-012） |
| [r02-avr-other-wiring-001.md](./r02-avr-other-wiring-001.md) | 模块接线 | avr-other | 光敏/LDR 与 ADC 分压 | 其他 AVR 模块接线速查表：光敏/LDR 与 ADC 分压（ATmega168PA · R02-001） |
| [r02-avr-other-wiring-002.md](./r02-avr-other-wiring-002.md) | 模块接线 | avr-other | 1-Wire DS18B20 温度传感器 | 其他 AVR 模块接线速查表：1-Wire DS18B20 温度传感器（ATmega1284P · R02-002） |
| [r02-avr-other-wiring-003.md](./r02-avr-other-wiring-003.md) | 模块接线 | avr-other | 电机驱动 A4988/TB6612 | 其他 AVR 模块接线速查表：电机驱动 A4988/TB6612（ATmega4809（megaAVR 0-series） · R02-003） |
| [r02-avr-other-wiring-004.md](./r02-avr-other-wiring-004.md) | 模块接线 | avr-other | 旋转编码器 + 定时器正交解码 | 其他 AVR 模块接线速查表：旋转编码器 + 定时器正交解码（AT90USB1286 · R02-004） |
| [r02-avr-other-wiring-005.md](./r02-avr-other-wiring-005.md) | 模块接线 | avr-other | 中断按键与低功耗唤醒 | 其他 AVR 模块接线速查表：中断按键与低功耗唤醒（ATmega128A · R02-005） |
| [r02-avr-other-wiring-006.md](./r02-avr-other-wiring-006.md) | 模块接线 | avr-other | 多模块共地与电源分配 | 其他 AVR 模块接线速查表：多模块共地与电源分配（ATtiny412 · R02-006） |
| [r02-avr-other-wiring-007.md](./r02-avr-other-wiring-007.md) | 模块接线 | avr-other | 电平转换 3.3V/5V 模块 | 其他 AVR 模块接线速查表：电平转换 3.3V/5V 模块（ATmega168PA · R02-007） |
| [r02-avr-other-toolchain-001.md](./r02-avr-other-toolchain-001.md) | 工具链命令 | avr-other | CMake/Kconfig 配置 | 其他 AVR 工具链命令速查表：CMake/Kconfig 配置（ATmega168PA · R02-001） |
| [r02-avr-other-toolchain-002.md](./r02-avr-other-toolchain-002.md) | 工具链命令 | avr-other | OpenOCD/GDB 脚本 | 其他 AVR 工具链命令速查表：OpenOCD/GDB 脚本（ATmega1284P · R02-002） |
| [r02-avr-other-toolchain-003.md](./r02-avr-other-toolchain-003.md) | 工具链命令 | avr-other | USB/串口设备权限排查 | 其他 AVR 工具链命令速查表：USB/串口设备权限排查（ATmega4809（megaAVR 0-series） · R02-003） |
| [r02-avr-other-toolchain-004.md](./r02-avr-other-toolchain-004.md) | 工具链命令 | avr-other | 批量编译与复现构建 | 其他 AVR 工具链命令速查表：批量编译与复现构建（AT90USB1286 · R02-004） |
| [r02-avr-other-toolchain-005.md](./r02-avr-other-toolchain-005.md) | 工具链命令 | avr-other | 迁移后的工具链切换 | 其他 AVR 工具链命令速查表：迁移后的工具链切换（ATmega128A · R02-005） |
| [r02-avr-other-toolchain-006.md](./r02-avr-other-toolchain-006.md) | 工具链命令 | avr-other | SDK 安装与版本检查 | 其他 AVR 工具链命令速查表：SDK 安装与版本检查（ATtiny412 · R02-006） |
| [r02-avr-other-toolchain-007.md](./r02-avr-other-toolchain-007.md) | 工具链命令 | avr-other | 目标芯片/板级选择 | 其他 AVR 工具链命令速查表：目标芯片/板级选择（ATmega168PA · R02-007） |
| [r02-avr-other-toolchain-008.md](./r02-avr-other-toolchain-008.md) | 工具链命令 | avr-other | 构建与编译命令 | 其他 AVR 工具链命令速查表：构建与编译命令（ATmega1284P · R02-008） |
| [r02-avr-other-toolchain-009.md](./r02-avr-other-toolchain-009.md) | 工具链命令 | avr-other | 烧录与下载命令 | 其他 AVR 工具链命令速查表：烧录与下载命令（ATmega4809（megaAVR 0-series） · R02-009） |
| [r02-avr-other-error-001.md](./r02-avr-other-error-001.md) | 错误码 | avr-other | 跑飞/复位与栈溢出 | 其他 AVR 错误码速查表：跑飞/复位与栈溢出（ATmega168PA · R02-001） |
| [r02-avr-other-error-002.md](./r02-avr-other-error-002.md) | 错误码 | avr-other | GPIO 输出无效/引脚占用 | 其他 AVR 错误码速查表：GPIO 输出无效/引脚占用（ATmega1284P · R02-002） |
| [r02-avr-other-error-003.md](./r02-avr-other-error-003.md) | 错误码 | avr-other | 中断不进与中断风暴 | 其他 AVR 错误码速查表：中断不进与中断风暴（ATmega4809（megaAVR 0-series） · R02-003） |
| [r02-avr-other-error-004.md](./r02-avr-other-error-004.md) | 错误码 | avr-other | 定时器/PWM 无输出 | 其他 AVR 错误码速查表：定时器/PWM 无输出（AT90USB1286 · R02-004） |
| [r02-avr-other-error-005.md](./r02-avr-other-error-005.md) | 错误码 | avr-other | 时钟/波特率偏差 | 其他 AVR 错误码速查表：时钟/波特率偏差（ATmega128A · R02-005） |
| [r02-avr-other-error-006.md](./r02-avr-other-error-006.md) | 错误码 | avr-other | 低功耗无法唤醒/电流偏高 | 其他 AVR 错误码速查表：低功耗无法唤醒/电流偏高（ATtiny412 · R02-006） |
| [r02-avr-other-api-001.md](./r02-avr-other-api-001.md) | API 对照 | avr-other | 低功耗进入与唤醒 API | 其他 AVR API 对照速查表：低功耗进入与唤醒 API（ATmega168PA · R02-001） |
| [r02-avr-other-api-002.md](./r02-avr-other-api-002.md) | API 对照 | avr-other | 看门狗 API | 其他 AVR API 对照速查表：看门狗 API（ATmega1284P · R02-002） |
| [r02-avr-other-api-003.md](./r02-avr-other-api-003.md) | API 对照 | avr-other | RTC/低功耗定时 API | 其他 AVR API 对照速查表：RTC/低功耗定时 API（ATmega4809（megaAVR 0-series） · R02-003） |
| [r02-avr-other-api-004.md](./r02-avr-other-api-004.md) | API 对照 | avr-other | 外设时钟配置 API | 其他 AVR API 对照速查表：外设时钟配置 API（AT90USB1286 · R02-004） |
| [r02-avr-other-api-005.md](./r02-avr-other-api-005.md) | API 对照 | avr-other | GPIO 复用/引脚配置 API | 其他 AVR API 对照速查表：GPIO 复用/引脚配置 API（ATmega128A · R02-005） |
| [r02-avr-other-api-006.md](./r02-avr-other-api-006.md) | API 对照 | avr-other | 中断使能与向量 API | 其他 AVR API 对照速查表：中断使能与向量 API（ATtiny412 · R02-006） |
| [r02-avr-other-porting-001.md](./r02-avr-other-porting-001.md) | 移植/验证 | avr-other | 引脚复用与启动约束迁移 | 其他 AVR 移植/验证速查表：从 STM32F1 迁到 其他 AVR——引脚复用与启动约束迁移（STM32F1 → 其他 AVR · R02-001） |
| [r02-avr-other-porting-002.md](./r02-avr-other-porting-002.md) | 移植/验证 | avr-other | RTOS/SDK 适配迁移 | 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——RTOS/SDK 适配迁移（ATmega2560 → 其他 AVR · R02-002） |
| [r02-avr-other-porting-003.md](./r02-avr-other-porting-003.md) | 移植/验证 | avr-other | 调试引脚与烧录接口迁移 | 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——调试引脚与烧录接口迁移（ATmega2560 → 其他 AVR · R02-003） |
| [r02-avr-other-porting-004.md](./r02-avr-other-porting-004.md) | 移植/验证 | avr-other | RTC/低功耗定时迁移 | 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——RTC/低功耗定时迁移（ESP32-S3 → 其他 AVR · R02-004） |
| [r02-avr-other-porting-005.md](./r02-avr-other-porting-005.md) | 移植/验证 | avr-other | ADC/比较器迁移 | 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——ADC/比较器迁移（ATtiny → 其他 AVR · R02-005） |
| [r02-avr-other-porting-006.md](./r02-avr-other-porting-006.md) | 移植/验证 | avr-other | DMA/缓存一致性迁移 | 其他 AVR 移植/验证速查表：从 STM32F1 迁到 其他 AVR——DMA/缓存一致性迁移（STM32F1 → 其他 AVR · R02-006） |
| [r02-avr-toolchain-pinout-001.md](./r02-avr-toolchain-pinout-001.md) | 引脚映射 | avr-toolchain | GPIO 输入输出与上下拉 | AVR 工具链/熔丝/ISP 引脚映射速查表：GPIO 输入输出与上下拉（avr-gcc 14.2 + avrdude 8.1 · R02-001） |
| [r02-avr-toolchain-pinout-002.md](./r02-avr-toolchain-pinout-002.md) | 引脚映射 | avr-toolchain | 中断引脚与边沿触发映射 | AVR 工具链/熔丝/ISP 引脚映射速查表：中断引脚与边沿触发映射（Arduino CLI 1.2.x · R02-002） |
| [r02-avr-toolchain-pinout-003.md](./r02-avr-toolchain-pinout-003.md) | 引脚映射 | avr-toolchain | 定时器通道与 PWM 输出引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：定时器通道与 PWM 输出引脚（PlatformIO 6.x · R02-003） |
| [r02-avr-toolchain-pinout-004.md](./r02-avr-toolchain-pinout-004.md) | 引脚映射 | avr-toolchain | AVR 引脚复用与 ISP 调试引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（USBasp / Arduino as ISP · R02-004） |
| [r02-avr-toolchain-pinout-005.md](./r02-avr-toolchain-pinout-005.md) | 引脚映射 | avr-toolchain | 低功耗唤醒引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：低功耗唤醒引脚（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R02-005） |
| [r02-avr-toolchain-pinout-006.md](./r02-avr-toolchain-pinout-006.md) | 引脚映射 | avr-toolchain | 启动/Strapping 与复位引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：启动/Strapping 与复位引脚（avr-gcc 14.2 + avrdude 8.1 · R02-006） |
| [r02-avr-toolchain-pinout-007.md](./r02-avr-toolchain-pinout-007.md) | 引脚映射 | avr-toolchain | ADC/模拟输入与参考电压 | AVR 工具链/熔丝/ISP 引脚映射速查表：ADC/模拟输入与参考电压（Arduino CLI 1.2.x · R02-007） |
| [r02-avr-toolchain-pinout-008.md](./r02-avr-toolchain-pinout-008.md) | 引脚映射 | avr-toolchain | I2C/SPI/UART 复用引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：I2C/SPI/UART 复用引脚（PlatformIO 6.x · R02-008） |
| [r02-avr-toolchain-pinout-009.md](./r02-avr-toolchain-pinout-009.md) | 引脚映射 | avr-toolchain | 板载 LED 与按键引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：板载 LED 与按键引脚（USBasp / Arduino as ISP · R02-009） |
| [r02-avr-toolchain-periph-001.md](./r02-avr-toolchain-periph-001.md) | 外设/寄存器 | avr-toolchain | TCCR/OCR PWM 通道寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（avr-gcc 14.2 + avrdude 8.1 · R02-001） |
| [r02-avr-toolchain-periph-002.md](./r02-avr-toolchain-periph-002.md) | 外设/寄存器 | avr-toolchain | Timer 输出比较与安全停机 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino CLI 1.2.x · R02-002） |
| [r02-avr-toolchain-periph-003.md](./r02-avr-toolchain-periph-003.md) | 外设/寄存器 | avr-toolchain | 低功耗模式与唤醒寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：低功耗模式与唤醒寄存器（PlatformIO 6.x · R02-003） |
| [r02-avr-toolchain-periph-004.md](./r02-avr-toolchain-periph-004.md) | 外设/寄存器 | avr-toolchain | WDTCSR 看门狗寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：WDTCSR 看门狗寄存器（USBasp / Arduino as ISP · R02-004） |
| [r02-avr-toolchain-periph-005.md](./r02-avr-toolchain-periph-005.md) | 外设/寄存器 | avr-toolchain | 外设时钟使能与复位 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外设时钟使能与复位（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R02-005） |
| [r02-avr-toolchain-periph-006.md](./r02-avr-toolchain-periph-006.md) | 外设/寄存器 | avr-toolchain | DDRx/PORTx 方向与上拉寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（avr-gcc 14.2 + avrdude 8.1 · R02-006） |
| [r02-avr-toolchain-periph-007.md](./r02-avr-toolchain-periph-007.md) | 外设/寄存器 | avr-toolchain | ICP1 输入捕获与 Timer 编码 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino CLI 1.2.x · R02-007） |
| [r02-avr-toolchain-periph-008.md](./r02-avr-toolchain-periph-008.md) | 外设/寄存器 | avr-toolchain | ADC/比较器触发与采样寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：ADC/比较器触发与采样寄存器（PlatformIO 6.x · R02-008） |
| [r02-avr-toolchain-wiring-001.md](./r02-avr-toolchain-wiring-001.md) | 模块接线 | avr-toolchain | 光敏/LDR 与 ADC 分压 | AVR 工具链/熔丝/ISP 模块接线速查表：光敏/LDR 与 ADC 分压（avr-gcc 14.2 + avrdude 8.1 · R02-001） |
| [r02-avr-toolchain-wiring-002.md](./r02-avr-toolchain-wiring-002.md) | 模块接线 | avr-toolchain | 1-Wire DS18B20 温度传感器 | AVR 工具链/熔丝/ISP 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino CLI 1.2.x · R02-002） |
| [r02-avr-toolchain-wiring-003.md](./r02-avr-toolchain-wiring-003.md) | 模块接线 | avr-toolchain | 电机驱动 A4988/TB6612 | AVR 工具链/熔丝/ISP 模块接线速查表：电机驱动 A4988/TB6612（PlatformIO 6.x · R02-003） |
| [r02-avr-toolchain-wiring-004.md](./r02-avr-toolchain-wiring-004.md) | 模块接线 | avr-toolchain | 旋转编码器 + 定时器正交解码 | AVR 工具链/熔丝/ISP 模块接线速查表：旋转编码器 + 定时器正交解码（USBasp / Arduino as ISP · R02-004） |
| [r02-avr-toolchain-wiring-005.md](./r02-avr-toolchain-wiring-005.md) | 模块接线 | avr-toolchain | 中断按键与低功耗唤醒 | AVR 工具链/熔丝/ISP 模块接线速查表：中断按键与低功耗唤醒（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R02-005） |
| [r02-avr-toolchain-toolchain-001.md](./r02-avr-toolchain-toolchain-001.md) | 工具链命令 | avr-toolchain | CMake/Kconfig 配置 | AVR 工具链/熔丝/ISP 工具链命令速查表：CMake/Kconfig 配置（avr-gcc 14.2 + avrdude 8.1 · R02-001） |
| [r02-avr-toolchain-toolchain-002.md](./r02-avr-toolchain-toolchain-002.md) | 工具链命令 | avr-toolchain | OpenOCD/GDB 脚本 | AVR 工具链/熔丝/ISP 工具链命令速查表：OpenOCD/GDB 脚本（Arduino CLI 1.2.x · R02-002） |
| [r02-avr-toolchain-toolchain-003.md](./r02-avr-toolchain-toolchain-003.md) | 工具链命令 | avr-toolchain | USB/串口设备权限排查 | AVR 工具链/熔丝/ISP 工具链命令速查表：USB/串口设备权限排查（PlatformIO 6.x · R02-003） |
| [r02-avr-toolchain-toolchain-004.md](./r02-avr-toolchain-toolchain-004.md) | 工具链命令 | avr-toolchain | 批量编译与复现构建 | AVR 工具链/熔丝/ISP 工具链命令速查表：批量编译与复现构建（USBasp / Arduino as ISP · R02-004） |
| [r02-avr-toolchain-toolchain-005.md](./r02-avr-toolchain-toolchain-005.md) | 工具链命令 | avr-toolchain | 迁移后的工具链切换 | AVR 工具链/熔丝/ISP 工具链命令速查表：迁移后的工具链切换（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R02-005） |
| [r02-avr-toolchain-toolchain-006.md](./r02-avr-toolchain-toolchain-006.md) | 工具链命令 | avr-toolchain | SDK 安装与版本检查 | AVR 工具链/熔丝/ISP 工具链命令速查表：SDK 安装与版本检查（avr-gcc 14.2 + avrdude 8.1 · R02-006） |
| [r02-avr-toolchain-error-001.md](./r02-avr-toolchain-error-001.md) | 错误码 | avr-toolchain | 跑飞/复位与栈溢出 | AVR 工具链/熔丝/ISP 错误码速查表：跑飞/复位与栈溢出（avr-gcc 14.2 + avrdude 8.1 · R02-001） |
| [r02-avr-toolchain-error-002.md](./r02-avr-toolchain-error-002.md) | 错误码 | avr-toolchain | GPIO 输出无效/引脚占用 | AVR 工具链/熔丝/ISP 错误码速查表：GPIO 输出无效/引脚占用（Arduino CLI 1.2.x · R02-002） |
| [r02-avr-toolchain-error-003.md](./r02-avr-toolchain-error-003.md) | 错误码 | avr-toolchain | 中断不进与中断风暴 | AVR 工具链/熔丝/ISP 错误码速查表：中断不进与中断风暴（PlatformIO 6.x · R02-003） |
| [r02-avr-toolchain-error-004.md](./r02-avr-toolchain-error-004.md) | 错误码 | avr-toolchain | 定时器/PWM 无输出 | AVR 工具链/熔丝/ISP 错误码速查表：定时器/PWM 无输出（USBasp / Arduino as ISP · R02-004） |
| [r02-avr-toolchain-api-001.md](./r02-avr-toolchain-api-001.md) | API 对照 | avr-toolchain | 低功耗进入与唤醒 API | AVR 工具链/熔丝/ISP API 对照速查表：低功耗进入与唤醒 API（avr-gcc 14.2 + avrdude 8.1 · R02-001） |
| [r02-avr-toolchain-api-002.md](./r02-avr-toolchain-api-002.md) | API 对照 | avr-toolchain | 看门狗 API | AVR 工具链/熔丝/ISP API 对照速查表：看门狗 API（Arduino CLI 1.2.x · R02-002） |
| [r02-avr-toolchain-api-003.md](./r02-avr-toolchain-api-003.md) | API 对照 | avr-toolchain | RTC/低功耗定时 API | AVR 工具链/熔丝/ISP API 对照速查表：RTC/低功耗定时 API（PlatformIO 6.x · R02-003） |
| [r02-avr-toolchain-api-004.md](./r02-avr-toolchain-api-004.md) | API 对照 | avr-toolchain | 外设时钟配置 API | AVR 工具链/熔丝/ISP API 对照速查表：外设时钟配置 API（USBasp / Arduino as ISP · R02-004） |
| [r02-avr-toolchain-porting-001.md](./r02-avr-toolchain-porting-001.md) | 移植/验证 | avr-toolchain | 引脚复用与启动约束迁移 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——引脚复用与启动约束迁移（ATtiny → AVR 工具链/熔丝/ISP · R02-001） |
| [r02-avr-toolchain-porting-002.md](./r02-avr-toolchain-porting-002.md) | 移植/验证 | avr-toolchain | RTOS/SDK 适配迁移 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——RTOS/SDK 适配迁移（其他 AVR → AVR 工具链/熔丝/ISP · R02-002） |
| [r02-avr-toolchain-porting-003.md](./r02-avr-toolchain-porting-003.md) | 移植/验证 | avr-toolchain | 调试引脚与烧录接口迁移 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——调试引脚与烧录接口迁移（STM32F1 → AVR 工具链/熔丝/ISP · R02-003） |
| [r02-avr-toolchain-porting-004.md](./r02-avr-toolchain-porting-004.md) | 移植/验证 | avr-toolchain | RTC/低功耗定时迁移 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——RTC/低功耗定时迁移（STM32F1 → AVR 工具链/熔丝/ISP · R02-004） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 300 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 6 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| atmega328p | 70 | 引脚映射 17、外设/寄存器 14、模块接线 8、工具链命令 10、错误码 7、API 对照 7、移植/验证 7 |
| atmega2560 | 45 | 引脚映射 10、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 5、API 对照 5、移植/验证 4 |
| atmega32u4 | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |
| attiny | 45 | 引脚映射 11、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 4、API 对照 4、移植/验证 5 |
| avr-other | 60 | 引脚映射 14、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 6、API 对照 6、移植/验证 6 |
| avr-toolchain | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-atmega2560-pinout-001.md](./r03-atmega2560-pinout-001.md) | 引脚映射 | atmega2560 | CAN：CAN 位定时与采样点时钟源引脚 | ATmega2560 引脚映射速查表：CAN 位定时与采样点时钟源引脚（Arduino Mega 2560 R3 · R03-001） |
| [r03-atmega2560-pinout-002.md](./r03-atmega2560-pinout-002.md) | 引脚映射 | atmega2560 | CAN：CAN 过滤器与接收引脚复用 | ATmega2560 引脚映射速查表：CAN 过滤器与接收引脚复用（Arduino Mega 2560 Pro · R03-002） |
| [r03-atmega2560-pinout-003.md](./r03-atmega2560-pinout-003.md) | 引脚映射 | atmega2560 | CAN：CAN 低功耗唤醒与待机控制引脚 | ATmega2560 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ATmega2560-16AU（TQFP-100） · R03-003） |
| [r03-atmega2560-pinout-004.md](./r03-atmega2560-pinout-004.md) | 引脚映射 | atmega2560 | CAN：CAN 总线拓扑、分支长度与终端测量 | ATmega2560 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ATmega2560-16CU · R03-004） |
| [r03-atmega2560-pinout-005.md](./r03-atmega2560-pinout-005.md) | 引脚映射 | atmega2560 | CAN：CAN 错误帧与总线故障引脚排查 | ATmega2560 引脚映射速查表：CAN 错误帧与总线故障引脚排查（RAMPS 1.4 控制板 · R03-005） |
| [r03-atmega2560-pinout-006.md](./r03-atmega2560-pinout-006.md) | 引脚映射 | atmega2560 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | ATmega2560 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（Arduino Mega 2560 R3 · R03-006） |
| [r03-atmega2560-pinout-007.md](./r03-atmega2560-pinout-007.md) | 引脚映射 | atmega2560 | I2C：I2C 多实例引脚复用与重映射 | ATmega2560 引脚映射速查表：I2C 多实例引脚复用与重映射（Arduino Mega 2560 Pro · R03-007） |
| [r03-atmega2560-pinout-008.md](./r03-atmega2560-pinout-008.md) | 引脚映射 | atmega2560 | I2C：I2C 开漏输出与 5V 电平转换引脚 | ATmega2560 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ATmega2560-16AU（TQFP-100） · R03-008） |
| [r03-atmega2560-pinout-009.md](./r03-atmega2560-pinout-009.md) | 引脚映射 | atmega2560 | I2C：I2C 时钟拉伸与总线恢复引脚 | ATmega2560 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ATmega2560-16CU · R03-009） |
| [r03-atmega2560-pinout-010.md](./r03-atmega2560-pinout-010.md) | 引脚映射 | atmega2560 | I2C：I2C 地址扫描与冲突排查引脚 | ATmega2560 引脚映射速查表：I2C 地址扫描与冲突排查引脚（RAMPS 1.4 控制板 · R03-010） |
| [r03-atmega2560-periph-001.md](./r03-atmega2560-periph-001.md) | 外设/寄存器 | atmega2560 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | ATmega2560 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（Arduino Mega 2560 R3 · R03-001） |
| [r03-atmega2560-periph-002.md](./r03-atmega2560-periph-002.md) | 外设/寄存器 | atmega2560 | I2C：I2C 中断使能、标志清除与服务函数 | ATmega2560 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（Arduino Mega 2560 Pro · R03-002） |
| [r03-atmega2560-periph-003.md](./r03-atmega2560-periph-003.md) | 外设/寄存器 | atmega2560 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | ATmega2560 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ATmega2560-16AU（TQFP-100） · R03-003） |
| [r03-atmega2560-periph-004.md](./r03-atmega2560-periph-004.md) | 外设/寄存器 | atmega2560 | I2C：I2C 时钟拉伸与超时恢复寄存器 | ATmega2560 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（ATmega2560-16CU · R03-004） |
| [r03-atmega2560-periph-005.md](./r03-atmega2560-periph-005.md) | 外设/寄存器 | atmega2560 | I2C：I2C 从机地址过滤与双地址配置 | ATmega2560 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（RAMPS 1.4 控制板 · R03-005） |
| [r03-atmega2560-periph-006.md](./r03-atmega2560-periph-006.md) | 外设/寄存器 | atmega2560 | SPI：SPI 控制寄存器 CR1/CR2 配置 | ATmega2560 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（Arduino Mega 2560 R3 · R03-006） |
| [r03-atmega2560-periph-007.md](./r03-atmega2560-periph-007.md) | 外设/寄存器 | atmega2560 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | ATmega2560 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（Arduino Mega 2560 Pro · R03-007） |
| [r03-atmega2560-periph-008.md](./r03-atmega2560-periph-008.md) | 外设/寄存器 | atmega2560 | SPI：SPI 波特率预分频与时钟模式 | ATmega2560 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ATmega2560-16AU（TQFP-100） · R03-008） |
| [r03-atmega2560-periph-009.md](./r03-atmega2560-periph-009.md) | 外设/寄存器 | atmega2560 | SPI：SPI 数据寄存器与 8/16 位帧 | ATmega2560 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（ATmega2560-16CU · R03-009） |
| [r03-atmega2560-wiring-001.md](./r03-atmega2560-wiring-001.md) | 模块接线 | atmega2560 | SPI：SPI 电平转换与串联电阻接线 | ATmega2560 模块接线速查表：SPI 电平转换与串联电阻接线（Arduino Mega 2560 R3 · R03-001） |
| [r03-atmega2560-wiring-002.md](./r03-atmega2560-wiring-002.md) | 模块接线 | atmega2560 | SPI：SPI 逻辑分析仪与示波器接线 | ATmega2560 模块接线速查表：SPI 逻辑分析仪与示波器接线（Arduino Mega 2560 Pro · R03-002） |
| [r03-atmega2560-wiring-003.md](./r03-atmega2560-wiring-003.md) | 模块接线 | atmega2560 | SPI：SPI 长线/背板与时钟完整性 | ATmega2560 模块接线速查表：SPI 长线/背板与时钟完整性（ATmega2560-16AU（TQFP-100） · R03-003） |
| [r03-atmega2560-wiring-004.md](./r03-atmega2560-wiring-004.md) | 模块接线 | atmega2560 | SPI：SPI 移位寄存器/数码管扩展接线 | ATmega2560 模块接线速查表：SPI 移位寄存器/数码管扩展接线（ATmega2560-16CU · R03-004） |
| [r03-atmega2560-wiring-005.md](./r03-atmega2560-wiring-005.md) | 模块接线 | atmega2560 | SPI：SPI SD 卡模块接线与电平 | ATmega2560 模块接线速查表：SPI SD 卡模块接线与电平（RAMPS 1.4 控制板 · R03-005） |
| [r03-atmega2560-toolchain-001.md](./r03-atmega2560-toolchain-001.md) | 工具链命令 | atmega2560 | UART：UART RS485 方向切换测试命令 | ATmega2560 工具链命令速查表：UART RS485 方向切换测试命令（Arduino Mega 2560 R3 · R03-001） |
| [r03-atmega2560-toolchain-002.md](./r03-atmega2560-toolchain-002.md) | 工具链命令 | atmega2560 | UART：UART DMA/中断吞吐测试命令 | ATmega2560 工具链命令速查表：UART DMA/中断吞吐测试命令（Arduino Mega 2560 Pro · R03-002） |
| [r03-atmega2560-toolchain-003.md](./r03-atmega2560-toolchain-003.md) | 工具链命令 | atmega2560 | UART：UART 固件烧录与自动下载命令 | ATmega2560 工具链命令速查表：UART 固件烧录与自动下载命令（ATmega2560-16AU（TQFP-100） · R03-003） |
| [r03-atmega2560-toolchain-004.md](./r03-atmega2560-toolchain-004.md) | 工具链命令 | atmega2560 | UART：UART 线序/电平测量命令 | ATmega2560 工具链命令速查表：UART 线序/电平测量命令（ATmega2560-16CU · R03-004） |
| [r03-atmega2560-toolchain-005.md](./r03-atmega2560-toolchain-005.md) | 工具链命令 | atmega2560 | UART：UART 协议解析与校验脚本命令 | ATmega2560 工具链命令速查表：UART 协议解析与校验脚本命令（RAMPS 1.4 控制板 · R03-005） |
| [r03-atmega2560-toolchain-006.md](./r03-atmega2560-toolchain-006.md) | 工具链命令 | atmega2560 | CAN：CAN 接口配置与 bitrate 设置命令 | ATmega2560 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（Arduino Mega 2560 R3 · R03-006） |
| [r03-atmega2560-toolchain-007.md](./r03-atmega2560-toolchain-007.md) | 工具链命令 | atmega2560 | CAN：CAN 报文收发 candump/cansend 命令 | ATmega2560 工具链命令速查表：CAN 报文收发 candump/cansend 命令（Arduino Mega 2560 Pro · R03-007） |
| [r03-atmega2560-error-001.md](./r03-atmega2560-error-001.md) | 错误码 | atmega2560 | CAN：CAN 波特率不匹配与错误被动 | ATmega2560 错误码速查表：CAN 波特率不匹配与错误被动（Arduino Mega 2560 R3 · R03-001） |
| [r03-atmega2560-error-002.md](./r03-atmega2560-error-002.md) | 错误码 | atmega2560 | CAN：CAN 过滤器/FIFO 溢出丢帧 | ATmega2560 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（Arduino Mega 2560 Pro · R03-002） |
| [r03-atmega2560-error-003.md](./r03-atmega2560-error-003.md) | 错误码 | atmega2560 | CAN：CAN 仲裁丢失与优先级反转 | ATmega2560 错误码速查表：CAN 仲裁丢失与优先级反转（ATmega2560-16AU（TQFP-100） · R03-003） |
| [r03-atmega2560-error-004.md](./r03-atmega2560-error-004.md) | 错误码 | atmega2560 | CAN：CAN 收发器待机/电平错误 | ATmega2560 错误码速查表：CAN 收发器待机/电平错误（ATmega2560-16CU · R03-004） |
| [r03-atmega2560-error-005.md](./r03-atmega2560-error-005.md) | 错误码 | atmega2560 | CAN：CAN 隔离器/共模干扰错误 | ATmega2560 错误码速查表：CAN 隔离器/共模干扰错误（RAMPS 1.4 控制板 · R03-005） |
| [r03-atmega2560-api-001.md](./r03-atmega2560-api-001.md) | API 对照 | atmega2560 | I2C：I2C 中断/回调与异步传输 API | ATmega2560 API 对照速查表：I2C 中断/回调与异步传输 API（Arduino Mega 2560 R3 · R03-001） |
| [r03-atmega2560-api-002.md](./r03-atmega2560-api-002.md) | API 对照 | atmega2560 | I2C：I2C DMA 传输与超时 API | ATmega2560 API 对照速查表：I2C DMA 传输与超时 API（Arduino Mega 2560 Pro · R03-002） |
| [r03-atmega2560-api-003.md](./r03-atmega2560-api-003.md) | API 对照 | atmega2560 | I2C：I2C 从机模式与回调 API | ATmega2560 API 对照速查表：I2C 从机模式与回调 API（ATmega2560-16AU（TQFP-100） · R03-003） |
| [r03-atmega2560-api-004.md](./r03-atmega2560-api-004.md) | API 对照 | atmega2560 | I2C：I2C 总线复位/错误恢复 API | ATmega2560 API 对照速查表：I2C 总线复位/错误恢复 API（ATmega2560-16CU · R03-004） |
| [r03-atmega2560-api-005.md](./r03-atmega2560-api-005.md) | API 对照 | atmega2560 | I2C：I2C 不同 SDK 版本 API 差异 | ATmega2560 API 对照速查表：I2C 不同 SDK 版本 API 差异（RAMPS 1.4 控制板 · R03-005） |
| [r03-atmega2560-porting-001.md](./r03-atmega2560-porting-001.md) | 移植/验证 | atmega2560 | SPI：SPI DMA/中断迁移 | ATmega2560 移植/验证速查表：从 ATmega328P 迁到 ATmega2560——SPI DMA/中断迁移（ATmega328P → ATmega2560 · R03-001） |
| [r03-atmega2560-porting-002.md](./r03-atmega2560-porting-002.md) | 移植/验证 | atmega2560 | SPI：SPI 多从机/设备模型迁移 | ATmega2560 移植/验证速查表：从 其他 AVR 迁到 ATmega2560——SPI 多从机/设备模型迁移（其他 AVR → ATmega2560 · R03-002） |
| [r03-atmega2560-porting-003.md](./r03-atmega2560-porting-003.md) | 移植/验证 | atmega2560 | SPI：SPI Flash/屏驱动迁移 | ATmega2560 移植/验证速查表：从 其他 AVR 迁到 ATmega2560——SPI Flash/屏驱动迁移（其他 AVR → ATmega2560 · R03-003） |
| [r03-atmega2560-porting-004.md](./r03-atmega2560-porting-004.md) | 移植/验证 | atmega2560 | SPI：SPI 错误处理与重试迁移 | ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——SPI 错误处理与重试迁移（ATmega32U4 → ATmega2560 · R03-004） |
| [r03-atmega328p-pinout-001.md](./r03-atmega328p-pinout-001.md) | 引脚映射 | atmega328p | I2C：I2C 400kHz/1MHz 模式引脚电气 | ATmega328P 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（Arduino Uno R3 · R03-001） |
| [r03-atmega328p-pinout-002.md](./r03-atmega328p-pinout-002.md) | 引脚映射 | atmega328p | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | ATmega328P 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（Arduino Nano V3 · R03-002） |
| [r03-atmega328p-pinout-003.md](./r03-atmega328p-pinout-003.md) | 引脚映射 | atmega328p | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | ATmega328P 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ATmega328P-PU（DIP-28） · R03-003） |
| [r03-atmega328p-pinout-004.md](./r03-atmega328p-pinout-004.md) | 引脚映射 | atmega328p | SPI：SPI 多从机 CS 引脚与片选扩展 | ATmega328P 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（ATmega328P-AU（TQFP-32） · R03-004） |
| [r03-atmega328p-pinout-005.md](./r03-atmega328p-pinout-005.md) | 引脚映射 | atmega328p | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | ATmega328P 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Pro Mini 3.3V/5V · R03-005） |
| [r03-atmega328p-pinout-006.md](./r03-atmega328p-pinout-006.md) | 引脚映射 | atmega328p | SPI：SPI DMA 通道与引脚复用 | ATmega328P 引脚映射速查表：SPI DMA 通道与引脚复用（Arduino Uno R3 · R03-006） |
| [r03-atmega328p-pinout-007.md](./r03-atmega328p-pinout-007.md) | 引脚映射 | atmega328p | SPI：SPI Flash/存储启动占用引脚避让 | ATmega328P 引脚映射速查表：SPI Flash/存储启动占用引脚避让（Arduino Nano V3 · R03-007） |
| [r03-atmega328p-pinout-008.md](./r03-atmega328p-pinout-008.md) | 引脚映射 | atmega328p | SPI：SPI 串联电阻与电平转换引脚 | ATmega328P 引脚映射速查表：SPI 串联电阻与电平转换引脚（ATmega328P-PU（DIP-28） · R03-008） |
| [r03-atmega328p-pinout-009.md](./r03-atmega328p-pinout-009.md) | 引脚映射 | atmega328p | SPI：SPI 菊花链与移位寄存器接线引脚 | ATmega328P 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（ATmega328P-AU（TQFP-32） · R03-009） |
| [r03-atmega328p-pinout-010.md](./r03-atmega328p-pinout-010.md) | 引脚映射 | atmega328p | UART：UART TX/RX 交叉与调试串口引脚 | ATmega328P 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（Pro Mini 3.3V/5V · R03-010） |
| [r03-atmega328p-pinout-011.md](./r03-atmega328p-pinout-011.md) | 引脚映射 | atmega328p | UART：UART RTS/CTS 硬件流控引脚 | ATmega328P 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Arduino Uno R3 · R03-011） |
| [r03-atmega328p-pinout-012.md](./r03-atmega328p-pinout-012.md) | 引脚映射 | atmega328p | UART：UART RS232/RS485 收发器与方向引脚 | ATmega328P 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Arduino Nano V3 · R03-012） |
| [r03-atmega328p-pinout-013.md](./r03-atmega328p-pinout-013.md) | 引脚映射 | atmega328p | UART：UART 自动下载与 BOOT 控制引脚 | ATmega328P 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（ATmega328P-PU（DIP-28） · R03-013） |
| [r03-atmega328p-pinout-014.md](./r03-atmega328p-pinout-014.md) | 引脚映射 | atmega328p | UART：LPUART/低功耗串口引脚与唤醒 | ATmega328P 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（ATmega328P-AU（TQFP-32） · R03-014） |
| [r03-atmega328p-pinout-015.md](./r03-atmega328p-pinout-015.md) | 引脚映射 | atmega328p | UART：UART 多实例复用与引脚重映射 | ATmega328P 引脚映射速查表：UART 多实例复用与引脚重映射（Pro Mini 3.3V/5V · R03-015） |
| [r03-atmega328p-pinout-016.md](./r03-atmega328p-pinout-016.md) | 引脚映射 | atmega328p | UART：UART 隔离/浪涌保护与共地引脚 | ATmega328P 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（Arduino Uno R3 · R03-016） |
| [r03-atmega328p-pinout-017.md](./r03-atmega328p-pinout-017.md) | 引脚映射 | atmega328p | UART：UART 波特率误差与晶振时钟引脚 | ATmega328P 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Arduino Nano V3 · R03-017） |
| [r03-atmega328p-periph-001.md](./r03-atmega328p-periph-001.md) | 外设/寄存器 | atmega328p | SPI：SPI 四线 QSPI 控制与地址模式 | ATmega328P 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（Arduino Uno R3 · R03-001） |
| [r03-atmega328p-periph-002.md](./r03-atmega328p-periph-002.md) | 外设/寄存器 | atmega328p | UART：UART 控制寄存器与使能位配置 | ATmega328P 外设/寄存器速查表：UART 控制寄存器与使能位配置（Arduino Nano V3 · R03-002） |
| [r03-atmega328p-periph-003.md](./r03-atmega328p-periph-003.md) | 外设/寄存器 | atmega328p | UART：UART 波特率寄存器与误差计算 | ATmega328P 外设/寄存器速查表：UART 波特率寄存器与误差计算（ATmega328P-PU（DIP-28） · R03-003） |
| [r03-atmega328p-periph-004.md](./r03-atmega328p-periph-004.md) | 外设/寄存器 | atmega328p | UART：UART 状态寄存器与 ORE/FE/PE 标志 | ATmega328P 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（ATmega328P-AU（TQFP-32） · R03-004） |
| [r03-atmega328p-periph-005.md](./r03-atmega328p-periph-005.md) | 外设/寄存器 | atmega328p | UART：UART 中断使能与接收/发送中断 | ATmega328P 外设/寄存器速查表：UART 中断使能与接收/发送中断（Pro Mini 3.3V/5V · R03-005） |
| [r03-atmega328p-periph-006.md](./r03-atmega328p-periph-006.md) | 外设/寄存器 | atmega328p | UART：UART DMA 与 IDLE 断帧寄存器 | ATmega328P 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Arduino Uno R3 · R03-006） |
| [r03-atmega328p-periph-007.md](./r03-atmega328p-periph-007.md) | 外设/寄存器 | atmega328p | UART：UART 硬件流控 RTS/CTS 寄存器 | ATmega328P 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（Arduino Nano V3 · R03-007） |
| [r03-atmega328p-periph-008.md](./r03-atmega328p-periph-008.md) | 外设/寄存器 | atmega328p | UART：UART RS485 方向控制寄存器 | ATmega328P 外设/寄存器速查表：UART RS485 方向控制寄存器（ATmega328P-PU（DIP-28） · R03-008） |
| [r03-atmega328p-periph-009.md](./r03-atmega328p-periph-009.md) | 外设/寄存器 | atmega328p | UART：LPUART 低功耗时钟与唤醒寄存器 | ATmega328P 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（ATmega328P-AU（TQFP-32） · R03-009） |
| [r03-atmega328p-periph-010.md](./r03-atmega328p-periph-010.md) | 外设/寄存器 | atmega328p | CAN：CAN 模式寄存器与初始化/正常模式 | ATmega328P 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Pro Mini 3.3V/5V · R03-010） |
| [r03-atmega328p-periph-011.md](./r03-atmega328p-periph-011.md) | 外设/寄存器 | atmega328p | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | ATmega328P 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Arduino Uno R3 · R03-011） |
| [r03-atmega328p-periph-012.md](./r03-atmega328p-periph-012.md) | 外设/寄存器 | atmega328p | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | ATmega328P 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（Arduino Nano V3 · R03-012） |
| [r03-atmega328p-periph-013.md](./r03-atmega328p-periph-013.md) | 外设/寄存器 | atmega328p | CAN：CAN 接收过滤器与 FIFO 寄存器 | ATmega328P 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ATmega328P-PU（DIP-28） · R03-013） |
| [r03-atmega328p-periph-014.md](./r03-atmega328p-periph-014.md) | 外设/寄存器 | atmega328p | CAN：CAN 中断使能与错误状态寄存器 | ATmega328P 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（ATmega328P-AU（TQFP-32） · R03-014） |
| [r03-atmega328p-wiring-001.md](./r03-atmega328p-wiring-001.md) | 模块接线 | atmega328p | UART：UART 多机通信与地址接线 | ATmega328P 模块接线速查表：UART 多机通信与地址接线（Arduino Uno R3 · R03-001） |
| [r03-atmega328p-wiring-002.md](./r03-atmega328p-wiring-002.md) | 模块接线 | atmega328p | CAN：CAN 收发器模块与 120Ω 终端 | ATmega328P 模块接线速查表：CAN 收发器模块与 120Ω 终端（Arduino Nano V3 · R03-002） |
| [r03-atmega328p-wiring-003.md](./r03-atmega328p-wiring-003.md) | 模块接线 | atmega328p | CAN：CAN 2.0B 收发器与分裂终端接线 | ATmega328P 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ATmega328P-PU（DIP-28） · R03-003） |
| [r03-atmega328p-wiring-004.md](./r03-atmega328p-wiring-004.md) | 模块接线 | atmega328p | CAN：CAN 隔离收发器与隔离电源接线 | ATmega328P 模块接线速查表：CAN 隔离收发器与隔离电源接线（ATmega328P-AU（TQFP-32） · R03-004） |
| [r03-atmega328p-wiring-005.md](./r03-atmega328p-wiring-005.md) | 模块接线 | atmega328p | CAN：CAN 逻辑分析仪/分析仪抓包接线 | ATmega328P 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（Pro Mini 3.3V/5V · R03-005） |
| [r03-atmega328p-wiring-006.md](./r03-atmega328p-wiring-006.md) | 模块接线 | atmega328p | CAN：CAN 分支拓扑与终端电阻测量 | ATmega328P 模块接线速查表：CAN 分支拓扑与终端电阻测量（Arduino Uno R3 · R03-006） |
| [r03-atmega328p-wiring-007.md](./r03-atmega328p-wiring-007.md) | 模块接线 | atmega328p | CAN：CAN 与 MCU 共地/浪涌保护 | ATmega328P 模块接线速查表：CAN 与 MCU 共地/浪涌保护（Arduino Nano V3 · R03-007） |
| [r03-atmega328p-wiring-008.md](./r03-atmega328p-wiring-008.md) | 模块接线 | atmega328p | CAN：CAN USB 适配器与上位机接线 | ATmega328P 模块接线速查表：CAN USB 适配器与上位机接线（ATmega328P-PU（DIP-28） · R03-008） |
| [r03-atmega328p-toolchain-001.md](./r03-atmega328p-toolchain-001.md) | 工具链命令 | atmega328p | CAN：CAN 固件烧录与回环测试命令 | ATmega328P 工具链命令速查表：CAN 固件烧录与回环测试命令（Arduino Uno R3 · R03-001） |
| [r03-atmega328p-toolchain-002.md](./r03-atmega328p-toolchain-002.md) | 工具链命令 | atmega328p | I2C：I2C 扫描与寄存器读写命令 | ATmega328P 工具链命令速查表：I2C 扫描与寄存器读写命令（Arduino Nano V3 · R03-002） |
| [r03-atmega328p-toolchain-003.md](./r03-atmega328p-toolchain-003.md) | 工具链命令 | atmega328p | I2C：I2C SDK 初始化与设备探测命令 | ATmega328P 工具链命令速查表：I2C SDK 初始化与设备探测命令（ATmega328P-PU（DIP-28） · R03-003） |
| [r03-atmega328p-toolchain-004.md](./r03-atmega328p-toolchain-004.md) | 工具链命令 | atmega328p | I2C：I2C 时钟/上拉测量与波形捕获 | ATmega328P 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（ATmega328P-AU（TQFP-32） · R03-004） |
| [r03-atmega328p-toolchain-005.md](./r03-atmega328p-toolchain-005.md) | 工具链命令 | atmega328p | I2C：I2C 总线恢复 9 时钟命令与脚本 | ATmega328P 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Pro Mini 3.3V/5V · R03-005） |
| [r03-atmega328p-toolchain-006.md](./r03-atmega328p-toolchain-006.md) | 工具链命令 | atmega328p | I2C：I2C 逻辑分析仪解码与导出 | ATmega328P 工具链命令速查表：I2C 逻辑分析仪解码与导出（Arduino Uno R3 · R03-006） |
| [r03-atmega328p-toolchain-007.md](./r03-atmega328p-toolchain-007.md) | 工具链命令 | atmega328p | I2C：I2C 驱动编译与日志过滤命令 | ATmega328P 工具链命令速查表：I2C 驱动编译与日志过滤命令（Arduino Nano V3 · R03-007） |
| [r03-atmega328p-toolchain-008.md](./r03-atmega328p-toolchain-008.md) | 工具链命令 | atmega328p | I2C：I2C 从机地址扫描批量脚本 | ATmega328P 工具链命令速查表：I2C 从机地址扫描批量脚本（ATmega328P-PU（DIP-28） · R03-008） |
| [r03-atmega328p-toolchain-009.md](./r03-atmega328p-toolchain-009.md) | 工具链命令 | atmega328p | I2C：I2C 超时/错误码回归测试命令 | ATmega328P 工具链命令速查表：I2C 超时/错误码回归测试命令（ATmega328P-AU（TQFP-32） · R03-009） |
| [r03-atmega328p-toolchain-010.md](./r03-atmega328p-toolchain-010.md) | 工具链命令 | atmega328p | SPI：SPI 回环/读写测试命令 | ATmega328P 工具链命令速查表：SPI 回环/读写测试命令（Pro Mini 3.3V/5V · R03-010） |
| [r03-atmega328p-error-001.md](./r03-atmega328p-error-001.md) | 错误码 | atmega328p | I2C：I2C 电平/ESD 导致的随机错误 | ATmega328P 错误码速查表：I2C 电平/ESD 导致的随机错误（Arduino Uno R3 · R03-001） |
| [r03-atmega328p-error-002.md](./r03-atmega328p-error-002.md) | 错误码 | atmega328p | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | ATmega328P 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（Arduino Nano V3 · R03-002） |
| [r03-atmega328p-error-003.md](./r03-atmega328p-error-003.md) | 错误码 | atmega328p | SPI：SPI 片选 CS 错误与 MODF | ATmega328P 错误码速查表：SPI 片选 CS 错误与 MODF（ATmega328P-PU（DIP-28） · R03-003） |
| [r03-atmega328p-error-004.md](./r03-atmega328p-error-004.md) | 错误码 | atmega328p | SPI：SPI 时钟过高/走线导致的误码 | ATmega328P 错误码速查表：SPI 时钟过高/走线导致的误码（ATmega328P-AU（TQFP-32） · R03-004） |
| [r03-atmega328p-error-005.md](./r03-atmega328p-error-005.md) | 错误码 | atmega328p | SPI：SPI 接收溢出 OVR 与数据丢失 | ATmega328P 错误码速查表：SPI 接收溢出 OVR 与数据丢失（Pro Mini 3.3V/5V · R03-005） |
| [r03-atmega328p-error-006.md](./r03-atmega328p-error-006.md) | 错误码 | atmega328p | SPI：SPI DMA 缓冲/缓存一致性错误 | ATmega328P 错误码速查表：SPI DMA 缓冲/缓存一致性错误（Arduino Uno R3 · R03-006） |
| [r03-atmega328p-error-007.md](./r03-atmega328p-error-007.md) | 错误码 | atmega328p | SPI：SPI 多从机冲突与 MISO 争用 | ATmega328P 错误码速查表：SPI 多从机冲突与 MISO 争用（Arduino Nano V3 · R03-007） |
| [r03-atmega328p-api-001.md](./r03-atmega328p-api-001.md) | API 对照 | atmega328p | SPI：SPI 不同 SDK 版本 API 差异 | ATmega328P API 对照速查表：SPI 不同 SDK 版本 API 差异（Arduino Uno R3 · R03-001） |
| [r03-atmega328p-api-002.md](./r03-atmega328p-api-002.md) | API 对照 | atmega328p | UART：UART 初始化与引脚配置 API | ATmega328P API 对照速查表：UART 初始化与引脚配置 API（Arduino Nano V3 · R03-002） |
| [r03-atmega328p-api-003.md](./r03-atmega328p-api-003.md) | API 对照 | atmega328p | UART：UART 轮询/中断收发 API | ATmega328P API 对照速查表：UART 轮询/中断收发 API（ATmega328P-PU（DIP-28） · R03-003） |
| [r03-atmega328p-api-004.md](./r03-atmega328p-api-004.md) | API 对照 | atmega328p | UART：UART DMA 收发与空闲检测 API | ATmega328P API 对照速查表：UART DMA 收发与空闲检测 API（ATmega328P-AU（TQFP-32） · R03-004） |
| [r03-atmega328p-api-005.md](./r03-atmega328p-api-005.md) | API 对照 | atmega328p | UART：UART 流控/RS485 方向 API | ATmega328P API 对照速查表：UART 流控/RS485 方向 API（Pro Mini 3.3V/5V · R03-005） |
| [r03-atmega328p-api-006.md](./r03-atmega328p-api-006.md) | API 对照 | atmega328p | UART：UART 错误回调与标志清除 API | ATmega328P API 对照速查表：UART 错误回调与标志清除 API（Arduino Uno R3 · R03-006） |
| [r03-atmega328p-api-007.md](./r03-atmega328p-api-007.md) | API 对照 | atmega328p | UART：UART 环形缓冲/非阻塞 API | ATmega328P API 对照速查表：UART 环形缓冲/非阻塞 API（Arduino Nano V3 · R03-007） |
| [r03-atmega328p-porting-001.md](./r03-atmega328p-porting-001.md) | 移植/验证 | atmega328p | UART：UART 低功耗/LPUART 迁移 | ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——UART 低功耗/LPUART 迁移（ESP32-S3 → ATmega328P · R03-001） |
| [r03-atmega328p-porting-002.md](./r03-atmega328p-porting-002.md) | 移植/验证 | atmega328p | CAN：CAN 控制器/BTR 位定时迁移 | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——CAN 控制器/BTR 位定时迁移（ATtiny → ATmega328P · R03-002） |
| [r03-atmega328p-porting-003.md](./r03-atmega328p-porting-003.md) | 移植/验证 | atmega328p | CAN：CAN 过滤器/邮箱/FIFO 迁移 | ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——CAN 过滤器/邮箱/FIFO 迁移（ESP32-S3 → ATmega328P · R03-003） |
| [r03-atmega328p-porting-004.md](./r03-atmega328p-porting-004.md) | 移植/验证 | atmega328p | CAN：CAN 收发器/终端/隔离迁移 | ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——CAN 收发器/终端/隔离迁移（ESP32-S3 → ATmega328P · R03-004） |
| [r03-atmega328p-porting-005.md](./r03-atmega328p-porting-005.md) | 移植/验证 | atmega328p | CAN：CAN 中断/错误状态迁移 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——CAN 中断/错误状态迁移（ATmega2560 → ATmega328P · R03-005） |
| [r03-atmega328p-porting-006.md](./r03-atmega328p-porting-006.md) | 移植/验证 | atmega328p | CAN：CAN 2.0B 升级迁移 | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——CAN 2.0B 升级迁移（STM32F1 → ATmega328P · R03-006） |
| [r03-atmega328p-porting-007.md](./r03-atmega328p-porting-007.md) | 移植/验证 | atmega328p | CAN：CAN 协议栈/CANopen/UDS 迁移 | ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——CAN 协议栈/CANopen/UDS 迁移（ESP32-S3 → ATmega328P · R03-007） |
| [r03-atmega32u4-pinout-001.md](./r03-atmega32u4-pinout-001.md) | 引脚映射 | atmega32u4 | UART：UART 波特率误差与晶振时钟引脚 | ATmega32U4 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Arduino Leonardo · R03-001） |
| [r03-atmega32u4-pinout-002.md](./r03-atmega32u4-pinout-002.md) | 引脚映射 | atmega32u4 | CAN：CAN TX/RX 收发器引脚与终端电阻 | ATmega32U4 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（Arduino Micro · R03-002） |
| [r03-atmega32u4-pinout-003.md](./r03-atmega32u4-pinout-003.md) | 引脚映射 | atmega32u4 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | ATmega32U4 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（Pro Micro 5V/16MHz · R03-003） |
| [r03-atmega32u4-pinout-004.md](./r03-atmega32u4-pinout-004.md) | 引脚映射 | atmega32u4 | CAN：CAN 隔离收发器与共模电感引脚 | ATmega32U4 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ATmega32U4-AU（TQFP-44） · R03-004） |
| [r03-atmega32u4-pinout-005.md](./r03-atmega32u4-pinout-005.md) | 引脚映射 | atmega32u4 | CAN：CAN 位定时与采样点时钟源引脚 | ATmega32U4 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ATmega32U4-MU（QFN-44） · R03-005） |
| [r03-atmega32u4-pinout-006.md](./r03-atmega32u4-pinout-006.md) | 引脚映射 | atmega32u4 | CAN：CAN 过滤器与接收引脚复用 | ATmega32U4 引脚映射速查表：CAN 过滤器与接收引脚复用（Arduino Leonardo · R03-006） |
| [r03-atmega32u4-pinout-007.md](./r03-atmega32u4-pinout-007.md) | 引脚映射 | atmega32u4 | CAN：CAN 低功耗唤醒与待机控制引脚 | ATmega32U4 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Arduino Micro · R03-007） |
| [r03-atmega32u4-pinout-008.md](./r03-atmega32u4-pinout-008.md) | 引脚映射 | atmega32u4 | CAN：CAN 总线拓扑、分支长度与终端测量 | ATmega32U4 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（Pro Micro 5V/16MHz · R03-008） |
| [r03-atmega32u4-pinout-009.md](./r03-atmega32u4-pinout-009.md) | 引脚映射 | atmega32u4 | CAN：CAN 错误帧与总线故障引脚排查 | ATmega32U4 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ATmega32U4-AU（TQFP-44） · R03-009） |
| [r03-atmega32u4-periph-001.md](./r03-atmega32u4-periph-001.md) | 外设/寄存器 | atmega32u4 | CAN：CAN 收发器待机/使能与唤醒寄存器 | ATmega32U4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（Arduino Leonardo · R03-001） |
| [r03-atmega32u4-periph-002.md](./r03-atmega32u4-periph-002.md) | 外设/寄存器 | atmega32u4 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | ATmega32U4 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（Arduino Micro · R03-002） |
| [r03-atmega32u4-periph-003.md](./r03-atmega32u4-periph-003.md) | 外设/寄存器 | atmega32u4 | I2C：I2C 地址寄存器与读写位配置 | ATmega32U4 外设/寄存器速查表：I2C 地址寄存器与读写位配置（Pro Micro 5V/16MHz · R03-003） |
| [r03-atmega32u4-periph-004.md](./r03-atmega32u4-periph-004.md) | 外设/寄存器 | atmega32u4 | I2C：I2C 时钟分频/时序寄存器计算 | ATmega32U4 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ATmega32U4-AU（TQFP-44） · R03-004） |
| [r03-atmega32u4-periph-005.md](./r03-atmega32u4-periph-005.md) | 外设/寄存器 | atmega32u4 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | ATmega32U4 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ATmega32U4-MU（QFN-44） · R03-005） |
| [r03-atmega32u4-periph-006.md](./r03-atmega32u4-periph-006.md) | 外设/寄存器 | atmega32u4 | I2C：I2C 中断使能、标志清除与服务函数 | ATmega32U4 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（Arduino Leonardo · R03-006） |
| [r03-atmega32u4-periph-007.md](./r03-atmega32u4-periph-007.md) | 外设/寄存器 | atmega32u4 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | ATmega32U4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（Arduino Micro · R03-007） |
| [r03-atmega32u4-periph-008.md](./r03-atmega32u4-periph-008.md) | 外设/寄存器 | atmega32u4 | I2C：I2C 时钟拉伸与超时恢复寄存器 | ATmega32U4 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（Pro Micro 5V/16MHz · R03-008） |
| [r03-atmega32u4-wiring-001.md](./r03-atmega32u4-wiring-001.md) | 模块接线 | atmega32u4 | I2C：I2C 逻辑分析仪抓包接线 | ATmega32U4 模块接线速查表：I2C 逻辑分析仪抓包接线（Arduino Leonardo · R03-001） |
| [r03-atmega32u4-wiring-002.md](./r03-atmega32u4-wiring-002.md) | 模块接线 | atmega32u4 | SPI：SPI TFT/OLED 屏模块接线 | ATmega32U4 模块接线速查表：SPI TFT/OLED 屏模块接线（Arduino Micro · R03-002） |
| [r03-atmega32u4-wiring-003.md](./r03-atmega32u4-wiring-003.md) | 模块接线 | atmega32u4 | SPI：SPI Flash/EEPROM 模块接线 | ATmega32U4 模块接线速查表：SPI Flash/EEPROM 模块接线（Pro Micro 5V/16MHz · R03-003） |
| [r03-atmega32u4-wiring-004.md](./r03-atmega32u4-wiring-004.md) | 模块接线 | atmega32u4 | SPI：SPI 多从机片选与共用总线 | ATmega32U4 模块接线速查表：SPI 多从机片选与共用总线（ATmega32U4-AU（TQFP-44） · R03-004） |
| [r03-atmega32u4-wiring-005.md](./r03-atmega32u4-wiring-005.md) | 模块接线 | atmega32u4 | SPI：SPI 电平转换与串联电阻接线 | ATmega32U4 模块接线速查表：SPI 电平转换与串联电阻接线（ATmega32U4-MU（QFN-44） · R03-005） |
| [r03-atmega32u4-toolchain-001.md](./r03-atmega32u4-toolchain-001.md) | 工具链命令 | atmega32u4 | SPI：SPI 错误日志与寄存器 dump 命令 | ATmega32U4 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（Arduino Leonardo · R03-001） |
| [r03-atmega32u4-toolchain-002.md](./r03-atmega32u4-toolchain-002.md) | 工具链命令 | atmega32u4 | UART：UART 串口工具与波特率测试命令 | ATmega32U4 工具链命令速查表：UART 串口工具与波特率测试命令（Arduino Micro · R03-002） |
| [r03-atmega32u4-toolchain-003.md](./r03-atmega32u4-toolchain-003.md) | 工具链命令 | atmega32u4 | UART：UART 日志捕获与时间戳命令 | ATmega32U4 工具链命令速查表：UART 日志捕获与时间戳命令（Pro Micro 5V/16MHz · R03-003） |
| [r03-atmega32u4-toolchain-004.md](./r03-atmega32u4-toolchain-004.md) | 工具链命令 | atmega32u4 | UART：UART 回环/收发压力测试命令 | ATmega32U4 工具链命令速查表：UART 回环/收发压力测试命令（ATmega32U4-AU（TQFP-44） · R03-004） |
| [r03-atmega32u4-toolchain-005.md](./r03-atmega32u4-toolchain-005.md) | 工具链命令 | atmega32u4 | UART：UART RS485 方向切换测试命令 | ATmega32U4 工具链命令速查表：UART RS485 方向切换测试命令（ATmega32U4-MU（QFN-44） · R03-005） |
| [r03-atmega32u4-toolchain-006.md](./r03-atmega32u4-toolchain-006.md) | 工具链命令 | atmega32u4 | UART：UART DMA/中断吞吐测试命令 | ATmega32U4 工具链命令速查表：UART DMA/中断吞吐测试命令（Arduino Leonardo · R03-006） |
| [r03-atmega32u4-error-001.md](./r03-atmega32u4-error-001.md) | 错误码 | atmega32u4 | UART：UART RS485 方向切换丢包错误 | ATmega32U4 错误码速查表：UART RS485 方向切换丢包错误（Arduino Leonardo · R03-001） |
| [r03-atmega32u4-error-002.md](./r03-atmega32u4-error-002.md) | 错误码 | atmega32u4 | CAN：CAN 无 ACK/错误帧与总线关闭 | ATmega32U4 错误码速查表：CAN 无 ACK/错误帧与总线关闭（Arduino Micro · R03-002） |
| [r03-atmega32u4-error-003.md](./r03-atmega32u4-error-003.md) | 错误码 | atmega32u4 | CAN：CAN 终端缺失与反射错误 | ATmega32U4 错误码速查表：CAN 终端缺失与反射错误（Pro Micro 5V/16MHz · R03-003） |
| [r03-atmega32u4-error-004.md](./r03-atmega32u4-error-004.md) | 错误码 | atmega32u4 | CAN：CAN 位定时/采样点不匹配错误 | ATmega32U4 错误码速查表：CAN 位定时/采样点不匹配错误（ATmega32U4-AU（TQFP-44） · R03-004） |
| [r03-atmega32u4-api-001.md](./r03-atmega32u4-api-001.md) | API 对照 | atmega32u4 | CAN：CAN 不同 SDK/协议栈 API 差异 | ATmega32U4 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（Arduino Leonardo · R03-001） |
| [r03-atmega32u4-api-002.md](./r03-atmega32u4-api-002.md) | API 对照 | atmega32u4 | I2C：I2C 主机初始化与写寄存器 API | ATmega32U4 API 对照速查表：I2C 主机初始化与写寄存器 API（Arduino Micro · R03-002） |
| [r03-atmega32u4-api-003.md](./r03-atmega32u4-api-003.md) | API 对照 | atmega32u4 | I2C：I2C 读寄存器/批量读写 API | ATmega32U4 API 对照速查表：I2C 读寄存器/批量读写 API（Pro Micro 5V/16MHz · R03-003） |
| [r03-atmega32u4-api-004.md](./r03-atmega32u4-api-004.md) | API 对照 | atmega32u4 | I2C：I2C 设备探测/地址扫描 API | ATmega32U4 API 对照速查表：I2C 设备探测/地址扫描 API（ATmega32U4-AU（TQFP-44） · R03-004） |
| [r03-atmega32u4-porting-001.md](./r03-atmega32u4-porting-001.md) | 移植/验证 | atmega32u4 | I2C：I2C 多从机/总线拓扑迁移 | ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——I2C 多从机/总线拓扑迁移（STM32F1 → ATmega32U4 · R03-001） |
| [r03-atmega32u4-porting-002.md](./r03-atmega32u4-porting-002.md) | 移植/验证 | atmega32u4 | SPI：SPI 主机/模式配置迁移 | ATmega32U4 移植/验证速查表：从 ATtiny 迁到 ATmega32U4——SPI 主机/模式配置迁移（ATtiny → ATmega32U4 · R03-002） |
| [r03-atmega32u4-porting-003.md](./r03-atmega32u4-porting-003.md) | 移植/验证 | atmega32u4 | SPI：SPI 引脚/CS/电平迁移 | ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——SPI 引脚/CS/电平迁移（ESP32-S3 → ATmega32U4 · R03-003） |
| [r03-atmega32u4-porting-004.md](./r03-atmega32u4-porting-004.md) | 移植/验证 | atmega32u4 | SPI：SPI 时钟/CPOL/CPHA 迁移 | ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——SPI 时钟/CPOL/CPHA 迁移（其他 AVR → ATmega32U4 · R03-004） |
| [r03-attiny-pinout-001.md](./r03-attiny-pinout-001.md) | 引脚映射 | attiny | CAN：CAN 隔离收发器与共模电感引脚 | ATtiny 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ATtiny85-20PU · R03-001） |
| [r03-attiny-pinout-002.md](./r03-attiny-pinout-002.md) | 引脚映射 | attiny | CAN：CAN 位定时与采样点时钟源引脚 | ATtiny 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ATtiny84A · R03-002） |
| [r03-attiny-pinout-003.md](./r03-attiny-pinout-003.md) | 引脚映射 | attiny | CAN：CAN 过滤器与接收引脚复用 | ATtiny 引脚映射速查表：CAN 过滤器与接收引脚复用（ATtiny25/45/85 · R03-003） |
| [r03-attiny-pinout-004.md](./r03-attiny-pinout-004.md) | 引脚映射 | attiny | CAN：CAN 低功耗唤醒与待机控制引脚 | ATtiny 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ATtiny1616（tinyAVR 1-series） · R03-004） |
| [r03-attiny-pinout-005.md](./r03-attiny-pinout-005.md) | 引脚映射 | attiny | CAN：CAN 总线拓扑、分支长度与终端测量 | ATtiny 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R03-005） |
| [r03-attiny-pinout-006.md](./r03-attiny-pinout-006.md) | 引脚映射 | attiny | CAN：CAN 错误帧与总线故障引脚排查 | ATtiny 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ATtiny85-20PU · R03-006） |
| [r03-attiny-pinout-007.md](./r03-attiny-pinout-007.md) | 引脚映射 | attiny | I2C：I2C SDA/SCL 引脚映射与上拉位置 | ATtiny 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（ATtiny84A · R03-007） |
| [r03-attiny-pinout-008.md](./r03-attiny-pinout-008.md) | 引脚映射 | attiny | I2C：I2C 多实例引脚复用与重映射 | ATtiny 引脚映射速查表：I2C 多实例引脚复用与重映射（ATtiny25/45/85 · R03-008） |
| [r03-attiny-pinout-009.md](./r03-attiny-pinout-009.md) | 引脚映射 | attiny | I2C：I2C 开漏输出与 5V 电平转换引脚 | ATtiny 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ATtiny1616（tinyAVR 1-series） · R03-009） |
| [r03-attiny-pinout-010.md](./r03-attiny-pinout-010.md) | 引脚映射 | attiny | I2C：I2C 时钟拉伸与总线恢复引脚 | ATtiny 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R03-010） |
| [r03-attiny-pinout-011.md](./r03-attiny-pinout-011.md) | 引脚映射 | attiny | I2C：I2C 地址扫描与冲突排查引脚 | ATtiny 引脚映射速查表：I2C 地址扫描与冲突排查引脚（ATtiny85-20PU · R03-011） |
| [r03-attiny-periph-001.md](./r03-attiny-periph-001.md) | 外设/寄存器 | attiny | I2C：I2C 时钟分频/时序寄存器计算 | ATtiny 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ATtiny85-20PU · R03-001） |
| [r03-attiny-periph-002.md](./r03-attiny-periph-002.md) | 外设/寄存器 | attiny | I2C：I2C 状态寄存器与 NACK/仲裁标志 | ATtiny 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ATtiny84A · R03-002） |
| [r03-attiny-periph-003.md](./r03-attiny-periph-003.md) | 外设/寄存器 | attiny | I2C：I2C 中断使能、标志清除与服务函数 | ATtiny 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ATtiny25/45/85 · R03-003） |
| [r03-attiny-periph-004.md](./r03-attiny-periph-004.md) | 外设/寄存器 | attiny | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | ATtiny 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ATtiny1616（tinyAVR 1-series） · R03-004） |
| [r03-attiny-periph-005.md](./r03-attiny-periph-005.md) | 外设/寄存器 | attiny | I2C：I2C 时钟拉伸与超时恢复寄存器 | ATtiny 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R03-005） |
| [r03-attiny-periph-006.md](./r03-attiny-periph-006.md) | 外设/寄存器 | attiny | I2C：I2C 从机地址过滤与双地址配置 | ATtiny 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ATtiny85-20PU · R03-006） |
| [r03-attiny-periph-007.md](./r03-attiny-periph-007.md) | 外设/寄存器 | attiny | SPI：SPI 控制寄存器 CR1/CR2 配置 | ATtiny 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ATtiny84A · R03-007） |
| [r03-attiny-periph-008.md](./r03-attiny-periph-008.md) | 外设/寄存器 | attiny | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | ATtiny 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ATtiny25/45/85 · R03-008） |
| [r03-attiny-periph-009.md](./r03-attiny-periph-009.md) | 外设/寄存器 | attiny | SPI：SPI 波特率预分频与时钟模式 | ATtiny 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ATtiny1616（tinyAVR 1-series） · R03-009） |
| [r03-attiny-wiring-001.md](./r03-attiny-wiring-001.md) | 模块接线 | attiny | SPI：SPI 多从机片选与共用总线 | ATtiny 模块接线速查表：SPI 多从机片选与共用总线（ATtiny85-20PU · R03-001） |
| [r03-attiny-wiring-002.md](./r03-attiny-wiring-002.md) | 模块接线 | attiny | SPI：SPI 电平转换与串联电阻接线 | ATtiny 模块接线速查表：SPI 电平转换与串联电阻接线（ATtiny84A · R03-002） |
| [r03-attiny-wiring-003.md](./r03-attiny-wiring-003.md) | 模块接线 | attiny | SPI：SPI 逻辑分析仪与示波器接线 | ATtiny 模块接线速查表：SPI 逻辑分析仪与示波器接线（ATtiny25/45/85 · R03-003） |
| [r03-attiny-wiring-004.md](./r03-attiny-wiring-004.md) | 模块接线 | attiny | SPI：SPI 长线/背板与时钟完整性 | ATtiny 模块接线速查表：SPI 长线/背板与时钟完整性（ATtiny1616（tinyAVR 1-series） · R03-004） |
| [r03-attiny-wiring-005.md](./r03-attiny-wiring-005.md) | 模块接线 | attiny | SPI：SPI 移位寄存器/数码管扩展接线 | ATtiny 模块接线速查表：SPI 移位寄存器/数码管扩展接线（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R03-005） |
| [r03-attiny-toolchain-001.md](./r03-attiny-toolchain-001.md) | 工具链命令 | attiny | UART：UART 回环/收发压力测试命令 | ATtiny 工具链命令速查表：UART 回环/收发压力测试命令（ATtiny85-20PU · R03-001） |
| [r03-attiny-toolchain-002.md](./r03-attiny-toolchain-002.md) | 工具链命令 | attiny | UART：UART RS485 方向切换测试命令 | ATtiny 工具链命令速查表：UART RS485 方向切换测试命令（ATtiny84A · R03-002） |
| [r03-attiny-toolchain-003.md](./r03-attiny-toolchain-003.md) | 工具链命令 | attiny | UART：UART DMA/中断吞吐测试命令 | ATtiny 工具链命令速查表：UART DMA/中断吞吐测试命令（ATtiny25/45/85 · R03-003） |
| [r03-attiny-toolchain-004.md](./r03-attiny-toolchain-004.md) | 工具链命令 | attiny | UART：UART 固件烧录与自动下载命令 | ATtiny 工具链命令速查表：UART 固件烧录与自动下载命令（ATtiny1616（tinyAVR 1-series） · R03-004） |
| [r03-attiny-toolchain-005.md](./r03-attiny-toolchain-005.md) | 工具链命令 | attiny | UART：UART 线序/电平测量命令 | ATtiny 工具链命令速查表：UART 线序/电平测量命令（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R03-005） |
| [r03-attiny-toolchain-006.md](./r03-attiny-toolchain-006.md) | 工具链命令 | attiny | UART：UART 协议解析与校验脚本命令 | ATtiny 工具链命令速查表：UART 协议解析与校验脚本命令（ATtiny85-20PU · R03-006） |
| [r03-attiny-toolchain-007.md](./r03-attiny-toolchain-007.md) | 工具链命令 | attiny | CAN：CAN 接口配置与 bitrate 设置命令 | ATtiny 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（ATtiny84A · R03-007） |
| [r03-attiny-error-001.md](./r03-attiny-error-001.md) | 错误码 | attiny | CAN：CAN 位定时/采样点不匹配错误 | ATtiny 错误码速查表：CAN 位定时/采样点不匹配错误（ATtiny85-20PU · R03-001） |
| [r03-attiny-error-002.md](./r03-attiny-error-002.md) | 错误码 | attiny | CAN：CAN 波特率不匹配与错误被动 | ATtiny 错误码速查表：CAN 波特率不匹配与错误被动（ATtiny84A · R03-002） |
| [r03-attiny-error-003.md](./r03-attiny-error-003.md) | 错误码 | attiny | CAN：CAN 过滤器/FIFO 溢出丢帧 | ATtiny 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（ATtiny25/45/85 · R03-003） |
| [r03-attiny-error-004.md](./r03-attiny-error-004.md) | 错误码 | attiny | CAN：CAN 仲裁丢失与优先级反转 | ATtiny 错误码速查表：CAN 仲裁丢失与优先级反转（ATtiny1616（tinyAVR 1-series） · R03-004） |
| [r03-attiny-api-001.md](./r03-attiny-api-001.md) | API 对照 | attiny | I2C：I2C 设备探测/地址扫描 API | ATtiny API 对照速查表：I2C 设备探测/地址扫描 API（ATtiny85-20PU · R03-001） |
| [r03-attiny-api-002.md](./r03-attiny-api-002.md) | API 对照 | attiny | I2C：I2C 中断/回调与异步传输 API | ATtiny API 对照速查表：I2C 中断/回调与异步传输 API（ATtiny84A · R03-002） |
| [r03-attiny-api-003.md](./r03-attiny-api-003.md) | API 对照 | attiny | I2C：I2C DMA 传输与超时 API | ATtiny API 对照速查表：I2C DMA 传输与超时 API（ATtiny25/45/85 · R03-003） |
| [r03-attiny-api-004.md](./r03-attiny-api-004.md) | API 对照 | attiny | I2C：I2C 从机模式与回调 API | ATtiny API 对照速查表：I2C 从机模式与回调 API（ATtiny1616（tinyAVR 1-series） · R03-004） |
| [r03-attiny-porting-001.md](./r03-attiny-porting-001.md) | 移植/验证 | attiny | SPI：SPI 时钟/CPOL/CPHA 迁移 | ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI 时钟/CPOL/CPHA 迁移（STM32F1 → ATtiny · R03-001） |
| [r03-attiny-porting-002.md](./r03-attiny-porting-002.md) | 移植/验证 | attiny | SPI：SPI DMA/中断迁移 | ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——SPI DMA/中断迁移（ATmega32U4 → ATtiny · R03-002） |
| [r03-attiny-porting-003.md](./r03-attiny-porting-003.md) | 移植/验证 | attiny | SPI：SPI 多从机/设备模型迁移 | ATtiny 移植/验证速查表：从 其他 AVR 迁到 ATtiny——SPI 多从机/设备模型迁移（其他 AVR → ATtiny · R03-003） |
| [r03-attiny-porting-004.md](./r03-attiny-porting-004.md) | 移植/验证 | attiny | SPI：SPI Flash/屏驱动迁移 | ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI Flash/屏驱动迁移（STM32F1 → ATtiny · R03-004） |
| [r03-attiny-porting-005.md](./r03-attiny-porting-005.md) | 移植/验证 | attiny | SPI：SPI 错误处理与重试迁移 | ATtiny 移植/验证速查表：从 其他 AVR 迁到 ATtiny——SPI 错误处理与重试迁移（其他 AVR → ATtiny · R03-005） |
| [r03-avr-other-pinout-001.md](./r03-avr-other-pinout-001.md) | 引脚映射 | avr-other | CAN：CAN 位定时与采样点时钟源引脚 | 其他 AVR 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ATmega168PA · R03-001） |
| [r03-avr-other-pinout-002.md](./r03-avr-other-pinout-002.md) | 引脚映射 | avr-other | CAN：CAN 过滤器与接收引脚复用 | 其他 AVR 引脚映射速查表：CAN 过滤器与接收引脚复用（ATmega1284P · R03-002） |
| [r03-avr-other-pinout-003.md](./r03-avr-other-pinout-003.md) | 引脚映射 | avr-other | CAN：CAN 低功耗唤醒与待机控制引脚 | 其他 AVR 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ATmega4809（megaAVR 0-series） · R03-003） |
| [r03-avr-other-pinout-004.md](./r03-avr-other-pinout-004.md) | 引脚映射 | avr-other | CAN：CAN 总线拓扑、分支长度与终端测量 | 其他 AVR 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（AT90USB1286 · R03-004） |
| [r03-avr-other-pinout-005.md](./r03-avr-other-pinout-005.md) | 引脚映射 | avr-other | CAN：CAN 错误帧与总线故障引脚排查 | 其他 AVR 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ATmega128A · R03-005） |
| [r03-avr-other-pinout-006.md](./r03-avr-other-pinout-006.md) | 引脚映射 | avr-other | I2C：I2C SDA/SCL 引脚映射与上拉位置 | 其他 AVR 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（ATtiny412 · R03-006） |
| [r03-avr-other-pinout-007.md](./r03-avr-other-pinout-007.md) | 引脚映射 | avr-other | I2C：I2C 多实例引脚复用与重映射 | 其他 AVR 引脚映射速查表：I2C 多实例引脚复用与重映射（ATmega168PA · R03-007） |
| [r03-avr-other-pinout-008.md](./r03-avr-other-pinout-008.md) | 引脚映射 | avr-other | I2C：I2C 开漏输出与 5V 电平转换引脚 | 其他 AVR 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ATmega1284P · R03-008） |
| [r03-avr-other-pinout-009.md](./r03-avr-other-pinout-009.md) | 引脚映射 | avr-other | I2C：I2C 时钟拉伸与总线恢复引脚 | 其他 AVR 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ATmega4809（megaAVR 0-series） · R03-009） |
| [r03-avr-other-pinout-010.md](./r03-avr-other-pinout-010.md) | 引脚映射 | avr-other | I2C：I2C 地址扫描与冲突排查引脚 | 其他 AVR 引脚映射速查表：I2C 地址扫描与冲突排查引脚（AT90USB1286 · R03-010） |
| [r03-avr-other-pinout-011.md](./r03-avr-other-pinout-011.md) | 引脚映射 | avr-other | I2C：I2C 主机/从机引脚角色与地址脚 | 其他 AVR 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（ATmega128A · R03-011） |
| [r03-avr-other-pinout-012.md](./r03-avr-other-pinout-012.md) | 引脚映射 | avr-other | I2C：I2C 总线电容与上拉电阻核算 | 其他 AVR 引脚映射速查表：I2C 总线电容与上拉电阻核算（ATtiny412 · R03-012） |
| [r03-avr-other-pinout-013.md](./r03-avr-other-pinout-013.md) | 引脚映射 | avr-other | I2C：I2C 400kHz/1MHz 模式引脚电气 | 其他 AVR 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（ATmega168PA · R03-013） |
| [r03-avr-other-pinout-014.md](./r03-avr-other-pinout-014.md) | 引脚映射 | avr-other | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | 其他 AVR 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ATmega1284P · R03-014） |
| [r03-avr-other-periph-001.md](./r03-avr-other-periph-001.md) | 外设/寄存器 | avr-other | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 其他 AVR 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ATmega168PA · R03-001） |
| [r03-avr-other-periph-002.md](./r03-avr-other-periph-002.md) | 外设/寄存器 | avr-other | I2C：I2C 中断使能、标志清除与服务函数 | 其他 AVR 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ATmega1284P · R03-002） |
| [r03-avr-other-periph-003.md](./r03-avr-other-periph-003.md) | 外设/寄存器 | avr-other | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | 其他 AVR 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ATmega4809（megaAVR 0-series） · R03-003） |
| [r03-avr-other-periph-004.md](./r03-avr-other-periph-004.md) | 外设/寄存器 | avr-other | I2C：I2C 时钟拉伸与超时恢复寄存器 | 其他 AVR 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（AT90USB1286 · R03-004） |
| [r03-avr-other-periph-005.md](./r03-avr-other-periph-005.md) | 外设/寄存器 | avr-other | I2C：I2C 从机地址过滤与双地址配置 | 其他 AVR 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ATmega128A · R03-005） |
| [r03-avr-other-periph-006.md](./r03-avr-other-periph-006.md) | 外设/寄存器 | avr-other | SPI：SPI 控制寄存器 CR1/CR2 配置 | 其他 AVR 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ATtiny412 · R03-006） |
| [r03-avr-other-periph-007.md](./r03-avr-other-periph-007.md) | 外设/寄存器 | avr-other | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 其他 AVR 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ATmega168PA · R03-007） |
| [r03-avr-other-periph-008.md](./r03-avr-other-periph-008.md) | 外设/寄存器 | avr-other | SPI：SPI 波特率预分频与时钟模式 | 其他 AVR 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ATmega1284P · R03-008） |
| [r03-avr-other-periph-009.md](./r03-avr-other-periph-009.md) | 外设/寄存器 | avr-other | SPI：SPI 数据寄存器与 8/16 位帧 | 其他 AVR 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（ATmega4809（megaAVR 0-series） · R03-009） |
| [r03-avr-other-periph-010.md](./r03-avr-other-periph-010.md) | 外设/寄存器 | avr-other | SPI：SPI DMA 发送/接收与中断标志 | 其他 AVR 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（AT90USB1286 · R03-010） |
| [r03-avr-other-periph-011.md](./r03-avr-other-periph-011.md) | 外设/寄存器 | avr-other | SPI：SPI 片选软件/硬件管理与 MODF | 其他 AVR 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（ATmega128A · R03-011） |
| [r03-avr-other-periph-012.md](./r03-avr-other-periph-012.md) | 外设/寄存器 | avr-other | SPI：SPI CRC/校验与错误标志寄存器 | 其他 AVR 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（ATtiny412 · R03-012） |
| [r03-avr-other-wiring-001.md](./r03-avr-other-wiring-001.md) | 模块接线 | avr-other | SPI：SPI 电平转换与串联电阻接线 | 其他 AVR 模块接线速查表：SPI 电平转换与串联电阻接线（ATmega168PA · R03-001） |
| [r03-avr-other-wiring-002.md](./r03-avr-other-wiring-002.md) | 模块接线 | avr-other | SPI：SPI 逻辑分析仪与示波器接线 | 其他 AVR 模块接线速查表：SPI 逻辑分析仪与示波器接线（ATmega1284P · R03-002） |
| [r03-avr-other-wiring-003.md](./r03-avr-other-wiring-003.md) | 模块接线 | avr-other | SPI：SPI 长线/背板与时钟完整性 | 其他 AVR 模块接线速查表：SPI 长线/背板与时钟完整性（ATmega4809（megaAVR 0-series） · R03-003） |
| [r03-avr-other-wiring-004.md](./r03-avr-other-wiring-004.md) | 模块接线 | avr-other | SPI：SPI 移位寄存器/数码管扩展接线 | 其他 AVR 模块接线速查表：SPI 移位寄存器/数码管扩展接线（AT90USB1286 · R03-004） |
| [r03-avr-other-wiring-005.md](./r03-avr-other-wiring-005.md) | 模块接线 | avr-other | SPI：SPI SD 卡模块接线与电平 | 其他 AVR 模块接线速查表：SPI SD 卡模块接线与电平（ATmega128A · R03-005） |
| [r03-avr-other-wiring-006.md](./r03-avr-other-wiring-006.md) | 模块接线 | avr-other | UART：USB-TTL 串口模块接线与共地 | 其他 AVR 模块接线速查表：USB-TTL 串口模块接线与共地（ATtiny412 · R03-006） |
| [r03-avr-other-wiring-007.md](./r03-avr-other-wiring-007.md) | 模块接线 | avr-other | UART：UART GPS/蓝牙模块接线 | 其他 AVR 模块接线速查表：UART GPS/蓝牙模块接线（ATmega168PA · R03-007） |
| [r03-avr-other-toolchain-001.md](./r03-avr-other-toolchain-001.md) | 工具链命令 | avr-other | UART：UART RS485 方向切换测试命令 | 其他 AVR 工具链命令速查表：UART RS485 方向切换测试命令（ATmega168PA · R03-001） |
| [r03-avr-other-toolchain-002.md](./r03-avr-other-toolchain-002.md) | 工具链命令 | avr-other | UART：UART DMA/中断吞吐测试命令 | 其他 AVR 工具链命令速查表：UART DMA/中断吞吐测试命令（ATmega1284P · R03-002） |
| [r03-avr-other-toolchain-003.md](./r03-avr-other-toolchain-003.md) | 工具链命令 | avr-other | UART：UART 固件烧录与自动下载命令 | 其他 AVR 工具链命令速查表：UART 固件烧录与自动下载命令（ATmega4809（megaAVR 0-series） · R03-003） |
| [r03-avr-other-toolchain-004.md](./r03-avr-other-toolchain-004.md) | 工具链命令 | avr-other | UART：UART 线序/电平测量命令 | 其他 AVR 工具链命令速查表：UART 线序/电平测量命令（AT90USB1286 · R03-004） |
| [r03-avr-other-toolchain-005.md](./r03-avr-other-toolchain-005.md) | 工具链命令 | avr-other | UART：UART 协议解析与校验脚本命令 | 其他 AVR 工具链命令速查表：UART 协议解析与校验脚本命令（ATmega128A · R03-005） |
| [r03-avr-other-toolchain-006.md](./r03-avr-other-toolchain-006.md) | 工具链命令 | avr-other | CAN：CAN 接口配置与 bitrate 设置命令 | 其他 AVR 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（ATtiny412 · R03-006） |
| [r03-avr-other-toolchain-007.md](./r03-avr-other-toolchain-007.md) | 工具链命令 | avr-other | CAN：CAN 报文收发 candump/cansend 命令 | 其他 AVR 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ATmega168PA · R03-007） |
| [r03-avr-other-toolchain-008.md](./r03-avr-other-toolchain-008.md) | 工具链命令 | avr-other | CAN：CAN 错误计数与状态查询命令 | 其他 AVR 工具链命令速查表：CAN 错误计数与状态查询命令（ATmega1284P · R03-008） |
| [r03-avr-other-toolchain-009.md](./r03-avr-other-toolchain-009.md) | 工具链命令 | avr-other | CAN：CAN 2.0B 配置与 mtu 设置命令 | 其他 AVR 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（ATmega4809（megaAVR 0-series） · R03-009） |
| [r03-avr-other-error-001.md](./r03-avr-other-error-001.md) | 错误码 | avr-other | CAN：CAN 波特率不匹配与错误被动 | 其他 AVR 错误码速查表：CAN 波特率不匹配与错误被动（ATmega168PA · R03-001） |
| [r03-avr-other-error-002.md](./r03-avr-other-error-002.md) | 错误码 | avr-other | CAN：CAN 过滤器/FIFO 溢出丢帧 | 其他 AVR 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（ATmega1284P · R03-002） |
| [r03-avr-other-error-003.md](./r03-avr-other-error-003.md) | 错误码 | avr-other | CAN：CAN 仲裁丢失与优先级反转 | 其他 AVR 错误码速查表：CAN 仲裁丢失与优先级反转（ATmega4809（megaAVR 0-series） · R03-003） |
| [r03-avr-other-error-004.md](./r03-avr-other-error-004.md) | 错误码 | avr-other | CAN：CAN 收发器待机/电平错误 | 其他 AVR 错误码速查表：CAN 收发器待机/电平错误（AT90USB1286 · R03-004） |
| [r03-avr-other-error-005.md](./r03-avr-other-error-005.md) | 错误码 | avr-other | CAN：CAN 隔离器/共模干扰错误 | 其他 AVR 错误码速查表：CAN 隔离器/共模干扰错误（ATmega128A · R03-005） |
| [r03-avr-other-error-006.md](./r03-avr-other-error-006.md) | 错误码 | avr-other | I2C：I2C NACK/地址无应答错误 | 其他 AVR 错误码速查表：I2C NACK/地址无应答错误（ATtiny412 · R03-006） |
| [r03-avr-other-api-001.md](./r03-avr-other-api-001.md) | API 对照 | avr-other | I2C：I2C 中断/回调与异步传输 API | 其他 AVR API 对照速查表：I2C 中断/回调与异步传输 API（ATmega168PA · R03-001） |
| [r03-avr-other-api-002.md](./r03-avr-other-api-002.md) | API 对照 | avr-other | I2C：I2C DMA 传输与超时 API | 其他 AVR API 对照速查表：I2C DMA 传输与超时 API（ATmega1284P · R03-002） |
| [r03-avr-other-api-003.md](./r03-avr-other-api-003.md) | API 对照 | avr-other | I2C：I2C 从机模式与回调 API | 其他 AVR API 对照速查表：I2C 从机模式与回调 API（ATmega4809（megaAVR 0-series） · R03-003） |
| [r03-avr-other-api-004.md](./r03-avr-other-api-004.md) | API 对照 | avr-other | I2C：I2C 总线复位/错误恢复 API | 其他 AVR API 对照速查表：I2C 总线复位/错误恢复 API（AT90USB1286 · R03-004） |
| [r03-avr-other-api-005.md](./r03-avr-other-api-005.md) | API 对照 | avr-other | I2C：I2C 不同 SDK 版本 API 差异 | 其他 AVR API 对照速查表：I2C 不同 SDK 版本 API 差异（ATmega128A · R03-005） |
| [r03-avr-other-api-006.md](./r03-avr-other-api-006.md) | API 对照 | avr-other | SPI：SPI 主机初始化与模式 API | 其他 AVR API 对照速查表：SPI 主机初始化与模式 API（ATtiny412 · R03-006） |
| [r03-avr-other-porting-001.md](./r03-avr-other-porting-001.md) | 移植/验证 | avr-other | SPI：SPI DMA/中断迁移 | 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——SPI DMA/中断迁移（ATmega2560 → 其他 AVR · R03-001） |
| [r03-avr-other-porting-002.md](./r03-avr-other-porting-002.md) | 移植/验证 | avr-other | SPI：SPI 多从机/设备模型迁移 | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——SPI 多从机/设备模型迁移（ATmega328P → 其他 AVR · R03-002） |
| [r03-avr-other-porting-003.md](./r03-avr-other-porting-003.md) | 移植/验证 | avr-other | SPI：SPI Flash/屏驱动迁移 | 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——SPI Flash/屏驱动迁移（ATtiny → 其他 AVR · R03-003） |
| [r03-avr-other-porting-004.md](./r03-avr-other-porting-004.md) | 移植/验证 | avr-other | SPI：SPI 错误处理与重试迁移 | 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——SPI 错误处理与重试迁移（ESP32-S3 → 其他 AVR · R03-004） |
| [r03-avr-other-porting-005.md](./r03-avr-other-porting-005.md) | 移植/验证 | avr-other | SPI：SPI 四线 QSPI 迁移 | 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——SPI 四线 QSPI 迁移（ATmega32U4 → 其他 AVR · R03-005） |
| [r03-avr-other-porting-006.md](./r03-avr-other-porting-006.md) | 移植/验证 | avr-other | UART：UART 初始化/波特率迁移 | 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——UART 初始化/波特率迁移（ATmega2560 → 其他 AVR · R03-006） |
| [r03-avr-toolchain-pinout-001.md](./r03-avr-toolchain-pinout-001.md) | 引脚映射 | avr-toolchain | SPI：SPI 菊花链与移位寄存器接线引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（avr-gcc 14.2 + avrdude 8.1 · R03-001） |
| [r03-avr-toolchain-pinout-002.md](./r03-avr-toolchain-pinout-002.md) | 引脚映射 | avr-toolchain | UART：UART TX/RX 交叉与调试串口引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（Arduino CLI 1.2.x · R03-002） |
| [r03-avr-toolchain-pinout-003.md](./r03-avr-toolchain-pinout-003.md) | 引脚映射 | avr-toolchain | UART：UART RTS/CTS 硬件流控引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：UART RTS/CTS 硬件流控引脚（PlatformIO 6.x · R03-003） |
| [r03-avr-toolchain-pinout-004.md](./r03-avr-toolchain-pinout-004.md) | 引脚映射 | avr-toolchain | UART：UART RS232/RS485 收发器与方向引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（USBasp / Arduino as ISP · R03-004） |
| [r03-avr-toolchain-pinout-005.md](./r03-avr-toolchain-pinout-005.md) | 引脚映射 | avr-toolchain | UART：UART 自动下载与 BOOT 控制引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005） |
| [r03-avr-toolchain-pinout-006.md](./r03-avr-toolchain-pinout-006.md) | 引脚映射 | avr-toolchain | UART：LPUART/低功耗串口引脚与唤醒 | AVR 工具链/熔丝/ISP 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（avr-gcc 14.2 + avrdude 8.1 · R03-006） |
| [r03-avr-toolchain-pinout-007.md](./r03-avr-toolchain-pinout-007.md) | 引脚映射 | avr-toolchain | UART：UART 多实例复用与引脚重映射 | AVR 工具链/熔丝/ISP 引脚映射速查表：UART 多实例复用与引脚重映射（Arduino CLI 1.2.x · R03-007） |
| [r03-avr-toolchain-pinout-008.md](./r03-avr-toolchain-pinout-008.md) | 引脚映射 | avr-toolchain | UART：UART 隔离/浪涌保护与共地引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（PlatformIO 6.x · R03-008） |
| [r03-avr-toolchain-pinout-009.md](./r03-avr-toolchain-pinout-009.md) | 引脚映射 | avr-toolchain | UART：UART 波特率误差与晶振时钟引脚 | AVR 工具链/熔丝/ISP 引脚映射速查表：UART 波特率误差与晶振时钟引脚（USBasp / Arduino as ISP · R03-009） |
| [r03-avr-toolchain-periph-001.md](./r03-avr-toolchain-periph-001.md) | 外设/寄存器 | avr-toolchain | UART：LPUART 低功耗时钟与唤醒寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（avr-gcc 14.2 + avrdude 8.1 · R03-001） |
| [r03-avr-toolchain-periph-002.md](./r03-avr-toolchain-periph-002.md) | 外设/寄存器 | avr-toolchain | CAN：CAN 模式寄存器与初始化/正常模式 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Arduino CLI 1.2.x · R03-002） |
| [r03-avr-toolchain-periph-003.md](./r03-avr-toolchain-periph-003.md) | 外设/寄存器 | avr-toolchain | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（PlatformIO 6.x · R03-003） |
| [r03-avr-toolchain-periph-004.md](./r03-avr-toolchain-periph-004.md) | 外设/寄存器 | avr-toolchain | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（USBasp / Arduino as ISP · R03-004） |
| [r03-avr-toolchain-periph-005.md](./r03-avr-toolchain-periph-005.md) | 外设/寄存器 | avr-toolchain | CAN：CAN 接收过滤器与 FIFO 寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005） |
| [r03-avr-toolchain-periph-006.md](./r03-avr-toolchain-periph-006.md) | 外设/寄存器 | avr-toolchain | CAN：CAN 中断使能与错误状态寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（avr-gcc 14.2 + avrdude 8.1 · R03-006） |
| [r03-avr-toolchain-periph-007.md](./r03-avr-toolchain-periph-007.md) | 外设/寄存器 | avr-toolchain | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（Arduino CLI 1.2.x · R03-007） |
| [r03-avr-toolchain-periph-008.md](./r03-avr-toolchain-periph-008.md) | 外设/寄存器 | avr-toolchain | CAN：CAN 2.0B 位定时与帧格式 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（PlatformIO 6.x · R03-008） |
| [r03-avr-toolchain-wiring-001.md](./r03-avr-toolchain-wiring-001.md) | 模块接线 | avr-toolchain | CAN：CAN 唤醒/待机控制脚接线 | AVR 工具链/熔丝/ISP 模块接线速查表：CAN 唤醒/待机控制脚接线（avr-gcc 14.2 + avrdude 8.1 · R03-001） |
| [r03-avr-toolchain-wiring-002.md](./r03-avr-toolchain-wiring-002.md) | 模块接线 | avr-toolchain | I2C：I2C OLED/传感器模块接线与上拉 | AVR 工具链/熔丝/ISP 模块接线速查表：I2C OLED/传感器模块接线与上拉（Arduino CLI 1.2.x · R03-002） |
| [r03-avr-toolchain-wiring-003.md](./r03-avr-toolchain-wiring-003.md) | 模块接线 | avr-toolchain | I2C：I2C 多从机并联与地址冲突 | AVR 工具链/熔丝/ISP 模块接线速查表：I2C 多从机并联与地址冲突（PlatformIO 6.x · R03-003） |
| [r03-avr-toolchain-wiring-004.md](./r03-avr-toolchain-wiring-004.md) | 模块接线 | avr-toolchain | I2C：I2C 电平转换模块 3.3V/5V 接线 | AVR 工具链/熔丝/ISP 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（USBasp / Arduino as ISP · R03-004） |
| [r03-avr-toolchain-wiring-005.md](./r03-avr-toolchain-wiring-005.md) | 模块接线 | avr-toolchain | I2C：I2C 长线延长器/缓冲器接线 | AVR 工具链/熔丝/ISP 模块接线速查表：I2C 长线延长器/缓冲器接线（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005） |
| [r03-avr-toolchain-toolchain-001.md](./r03-avr-toolchain-toolchain-001.md) | 工具链命令 | avr-toolchain | I2C：I2C 超时/错误码回归测试命令 | AVR 工具链/熔丝/ISP 工具链命令速查表：I2C 超时/错误码回归测试命令（avr-gcc 14.2 + avrdude 8.1 · R03-001） |
| [r03-avr-toolchain-toolchain-002.md](./r03-avr-toolchain-toolchain-002.md) | 工具链命令 | avr-toolchain | SPI：SPI 回环/读写测试命令 | AVR 工具链/熔丝/ISP 工具链命令速查表：SPI 回环/读写测试命令（Arduino CLI 1.2.x · R03-002） |
| [r03-avr-toolchain-toolchain-003.md](./r03-avr-toolchain-toolchain-003.md) | 工具链命令 | avr-toolchain | SPI：SPI SDK 主机初始化与传输命令 | AVR 工具链/熔丝/ISP 工具链命令速查表：SPI SDK 主机初始化与传输命令（PlatformIO 6.x · R03-003） |
| [r03-avr-toolchain-toolchain-004.md](./r03-avr-toolchain-toolchain-004.md) | 工具链命令 | avr-toolchain | SPI：SPI 逻辑分析仪模式解码命令 | AVR 工具链/熔丝/ISP 工具链命令速查表：SPI 逻辑分析仪模式解码命令（USBasp / Arduino as ISP · R03-004） |
| [r03-avr-toolchain-toolchain-005.md](./r03-avr-toolchain-toolchain-005.md) | 工具链命令 | avr-toolchain | SPI：SPI Flash ID/读写擦除命令 | AVR 工具链/熔丝/ISP 工具链命令速查表：SPI Flash ID/读写擦除命令（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005） |
| [r03-avr-toolchain-toolchain-006.md](./r03-avr-toolchain-toolchain-006.md) | 工具链命令 | avr-toolchain | SPI：SPI 时钟/CS 波形与示波器测量 | AVR 工具链/熔丝/ISP 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（avr-gcc 14.2 + avrdude 8.1 · R03-006） |
| [r03-avr-toolchain-error-001.md](./r03-avr-toolchain-error-001.md) | 错误码 | avr-toolchain | SPI：SPI 电平转换/供电导致读回 0xFF | AVR 工具链/熔丝/ISP 错误码速查表：SPI 电平转换/供电导致读回 0xFF（avr-gcc 14.2 + avrdude 8.1 · R03-001） |
| [r03-avr-toolchain-error-002.md](./r03-avr-toolchain-error-002.md) | 错误码 | avr-toolchain | UART：UART 帧错误 FE/噪声 NE 错误 | AVR 工具链/熔丝/ISP 错误码速查表：UART 帧错误 FE/噪声 NE 错误（Arduino CLI 1.2.x · R03-002） |
| [r03-avr-toolchain-error-003.md](./r03-avr-toolchain-error-003.md) | 错误码 | avr-toolchain | UART：UART 溢出 ORE/接收丢失 | AVR 工具链/熔丝/ISP 错误码速查表：UART 溢出 ORE/接收丢失（PlatformIO 6.x · R03-003） |
| [r03-avr-toolchain-error-004.md](./r03-avr-toolchain-error-004.md) | 错误码 | avr-toolchain | UART：UART 校验错误 PE 与配置不匹配 | AVR 工具链/熔丝/ISP 错误码速查表：UART 校验错误 PE 与配置不匹配（USBasp / Arduino as ISP · R03-004） |
| [r03-avr-toolchain-api-001.md](./r03-avr-toolchain-api-001.md) | API 对照 | avr-toolchain | UART：UART 不同 SDK 版本 API 差异 | AVR 工具链/熔丝/ISP API 对照速查表：UART 不同 SDK 版本 API 差异（avr-gcc 14.2 + avrdude 8.1 · R03-001） |
| [r03-avr-toolchain-api-002.md](./r03-avr-toolchain-api-002.md) | API 对照 | avr-toolchain | CAN：CAN 控制器初始化与位定时 API | AVR 工具链/熔丝/ISP API 对照速查表：CAN 控制器初始化与位定时 API（Arduino CLI 1.2.x · R03-002） |
| [r03-avr-toolchain-api-003.md](./r03-avr-toolchain-api-003.md) | API 对照 | avr-toolchain | CAN：CAN 报文发送 API | AVR 工具链/熔丝/ISP API 对照速查表：CAN 报文发送 API（PlatformIO 6.x · R03-003） |
| [r03-avr-toolchain-api-004.md](./r03-avr-toolchain-api-004.md) | API 对照 | avr-toolchain | CAN：CAN 报文接收与过滤器 API | AVR 工具链/熔丝/ISP API 对照速查表：CAN 报文接收与过滤器 API（USBasp / Arduino as ISP · R03-004） |
| [r03-avr-toolchain-porting-001.md](./r03-avr-toolchain-porting-001.md) | 移植/验证 | avr-toolchain | CAN：CAN 错误恢复/总线关闭迁移 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ESP32-S3 迁到 AVR 工具链/熔丝/ISP——CAN 错误恢复/总线关闭迁移（ESP32-S3 → AVR 工具链/熔丝/ISP · R03-001） |
| [r03-avr-toolchain-porting-002.md](./r03-avr-toolchain-porting-002.md) | 移植/验证 | avr-toolchain | I2C：I2C 主机 API/寄存器迁移 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——I2C 主机 API/寄存器迁移（STM32F1 → AVR 工具链/熔丝/ISP · R03-002） |
| [r03-avr-toolchain-porting-003.md](./r03-avr-toolchain-porting-003.md) | 移植/验证 | avr-toolchain | I2C：I2C 引脚/上拉/电平迁移 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——I2C 引脚/上拉/电平迁移（其他 AVR → AVR 工具链/熔丝/ISP · R03-003） |
| [r03-avr-toolchain-porting-004.md](./r03-avr-toolchain-porting-004.md) | 移植/验证 | avr-toolchain | I2C：I2C 时钟/时序与地址迁移 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——I2C 时钟/时序与地址迁移（ATmega328P → AVR 工具链/熔丝/ISP · R03-004） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 300 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 6 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 55 |
| PWM/定时输出 | 56 |
| 电源/低功耗 | 75 |
| 电机/执行器 | 54 |
| 电池/充电管理 | 60 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| atmega328p | 70 | 引脚映射 17、外设/寄存器 14、模块接线 8、工具链命令 10、错误码 7、API 对照 7、移植/验证 7 |
| atmega2560 | 45 | 引脚映射 10、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 5、API 对照 5、移植/验证 4 |
| atmega32u4 | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |
| attiny | 45 | 引脚映射 11、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 4、API 对照 4、移植/验证 5 |
| avr-other | 60 | 引脚映射 14、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 6、API 对照 6、移植/验证 6 |
| avr-toolchain | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-atmega2560-pinout-001.md](./r04-atmega2560-pinout-001.md) | 引脚映射 | atmega2560 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | ATmega2560 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（Arduino Mega 2560 R3 · R04-001） |
| [r04-atmega2560-pinout-002.md](./r04-atmega2560-pinout-002.md) | 引脚映射 | atmega2560 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | ATmega2560 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（Arduino Mega 2560 Pro · R04-002） |
| [r04-atmega2560-pinout-003.md](./r04-atmega2560-pinout-003.md) | 引脚映射 | atmega2560 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | ATmega2560 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ATmega2560-16AU（TQFP-100） · R04-003） |
| [r04-atmega2560-pinout-004.md](./r04-atmega2560-pinout-004.md) | 引脚映射 | atmega2560 | 电源/低功耗：主电源输入与稳压（引脚与电气） | ATmega2560 引脚映射速查表：主电源输入与稳压（引脚与电气）（ATmega2560-16CU · R04-004） |
| [r04-atmega2560-pinout-005.md](./r04-atmega2560-pinout-005.md) | 引脚映射 | atmega2560 | 电源/低功耗：电源去耦与地回流（引脚与电气） | ATmega2560 引脚映射速查表：电源去耦与地回流（引脚与电气）（RAMPS 1.4 控制板 · R04-005） |
| [r04-atmega2560-pinout-006.md](./r04-atmega2560-pinout-006.md) | 引脚映射 | atmega2560 | 电源/低功耗：复位与上电时序（引脚与电气） | ATmega2560 引脚映射速查表：复位与上电时序（引脚与电气）（Arduino Mega 2560 R3 · R04-006） |
| [r04-atmega2560-pinout-007.md](./r04-atmega2560-pinout-007.md) | 引脚映射 | atmega2560 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | ATmega2560 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Arduino Mega 2560 Pro · R04-007） |
| [r04-atmega2560-pinout-008.md](./r04-atmega2560-pinout-008.md) | 引脚映射 | atmega2560 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | ATmega2560 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ATmega2560-16AU（TQFP-100） · R04-008） |
| [r04-atmega2560-pinout-009.md](./r04-atmega2560-pinout-009.md) | 引脚映射 | atmega2560 | 电源/低功耗：核心电压与电源域（引脚与电气） | ATmega2560 引脚映射速查表：核心电压与电源域（引脚与电气）（ATmega2560-16CU · R04-009） |
| [r04-atmega2560-pinout-010.md](./r04-atmega2560-pinout-010.md) | 引脚映射 | atmega2560 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | ATmega2560 引脚映射速查表：电流采样与功耗测量（引脚与电气）（RAMPS 1.4 控制板 · R04-010） |
| [r04-atmega2560-periph-001.md](./r04-atmega2560-periph-001.md) | 外设/寄存器 | atmega2560 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | ATmega2560 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（Arduino Mega 2560 R3 · R04-001） |
| [r04-atmega2560-periph-002.md](./r04-atmega2560-periph-002.md) | 外设/寄存器 | atmega2560 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | ATmega2560 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Arduino Mega 2560 Pro · R04-002） |
| [r04-atmega2560-periph-003.md](./r04-atmega2560-periph-003.md) | 外设/寄存器 | atmega2560 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | ATmega2560 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ATmega2560-16AU（TQFP-100） · R04-003） |
| [r04-atmega2560-periph-004.md](./r04-atmega2560-periph-004.md) | 外设/寄存器 | atmega2560 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | ATmega2560 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ATmega2560-16CU · R04-004） |
| [r04-atmega2560-periph-005.md](./r04-atmega2560-periph-005.md) | 外设/寄存器 | atmega2560 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | ATmega2560 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（RAMPS 1.4 控制板 · R04-005） |
| [r04-atmega2560-periph-006.md](./r04-atmega2560-periph-006.md) | 外设/寄存器 | atmega2560 | 电源/低功耗：复位与上电时序（寄存器与配置） | ATmega2560 外设/寄存器速查表：复位与上电时序（寄存器与配置）（Arduino Mega 2560 R3 · R04-006） |
| [r04-atmega2560-periph-007.md](./r04-atmega2560-periph-007.md) | 外设/寄存器 | atmega2560 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | ATmega2560 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（Arduino Mega 2560 Pro · R04-007） |
| [r04-atmega2560-periph-008.md](./r04-atmega2560-periph-008.md) | 外设/寄存器 | atmega2560 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | ATmega2560 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ATmega2560-16AU（TQFP-100） · R04-008） |
| [r04-atmega2560-periph-009.md](./r04-atmega2560-periph-009.md) | 外设/寄存器 | atmega2560 | 电源/低功耗：核心电压与电源域（寄存器与配置） | ATmega2560 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ATmega2560-16CU · R04-009） |
| [r04-atmega2560-wiring-001.md](./r04-atmega2560-wiring-001.md) | 模块接线 | atmega2560 | PWM/定时输出：PWM 互补输出与死区（接线与保护） | ATmega2560 模块接线速查表：PWM 互补输出与死区（接线与保护）（Arduino Mega 2560 R3 · R04-001） |
| [r04-atmega2560-wiring-002.md](./r04-atmega2560-wiring-002.md) | 模块接线 | atmega2560 | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | ATmega2560 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（Arduino Mega 2560 Pro · R04-002） |
| [r04-atmega2560-wiring-003.md](./r04-atmega2560-wiring-003.md) | 模块接线 | atmega2560 | PWM/定时输出：PWM 调光与限流（接线与保护） | ATmega2560 模块接线速查表：PWM 调光与限流（接线与保护）（ATmega2560-16AU（TQFP-100） · R04-003） |
| [r04-atmega2560-wiring-004.md](./r04-atmega2560-wiring-004.md) | 模块接线 | atmega2560 | PWM/定时输出：PWM 输入捕获与编码器（接线与保护） | ATmega2560 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（ATmega2560-16CU · R04-004） |
| [r04-atmega2560-wiring-005.md](./r04-atmega2560-wiring-005.md) | 模块接线 | atmega2560 | PWM/定时输出：PWM 刹车与急停保护（接线与保护） | ATmega2560 模块接线速查表：PWM 刹车与急停保护（接线与保护）（RAMPS 1.4 控制板 · R04-005） |
| [r04-atmega2560-toolchain-001.md](./r04-atmega2560-toolchain-001.md) | 工具链命令 | atmega2560 | ADC/模拟采样：ADC 噪声滤波与平均值（命令与验证） | ATmega2560 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（Arduino Mega 2560 R3 · R04-001） |
| [r04-atmega2560-toolchain-002.md](./r04-atmega2560-toolchain-002.md) | 工具链命令 | atmega2560 | ADC/模拟采样：ADC 过压保护与误差预算（命令与验证） | ATmega2560 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（Arduino Mega 2560 Pro · R04-002） |
| [r04-atmega2560-toolchain-003.md](./r04-atmega2560-toolchain-003.md) | 工具链命令 | atmega2560 | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | ATmega2560 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（ATmega2560-16AU（TQFP-100） · R04-003） |
| [r04-atmega2560-toolchain-004.md](./r04-atmega2560-toolchain-004.md) | 工具链命令 | atmega2560 | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | ATmega2560 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（ATmega2560-16CU · R04-004） |
| [r04-atmega2560-toolchain-005.md](./r04-atmega2560-toolchain-005.md) | 工具链命令 | atmega2560 | PWM/定时输出：PWM 互补输出与死区（命令与验证） | ATmega2560 工具链命令速查表：PWM 互补输出与死区（命令与验证）（RAMPS 1.4 控制板 · R04-005） |
| [r04-atmega2560-toolchain-006.md](./r04-atmega2560-toolchain-006.md) | 工具链命令 | atmega2560 | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | ATmega2560 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Arduino Mega 2560 R3 · R04-006） |
| [r04-atmega2560-toolchain-007.md](./r04-atmega2560-toolchain-007.md) | 工具链命令 | atmega2560 | PWM/定时输出：PWM 调光与限流（命令与验证） | ATmega2560 工具链命令速查表：PWM 调光与限流（命令与验证）（Arduino Mega 2560 Pro · R04-007） |
| [r04-atmega2560-error-001.md](./r04-atmega2560-error-001.md) | 错误码 | atmega2560 | 电源/低功耗：电源去耦与地回流（定位与恢复） | ATmega2560 错误码速查表：电源去耦与地回流（定位与恢复）（Arduino Mega 2560 R3 · R04-001） |
| [r04-atmega2560-error-002.md](./r04-atmega2560-error-002.md) | 错误码 | atmega2560 | 电源/低功耗：复位与上电时序（定位与恢复） | ATmega2560 错误码速查表：复位与上电时序（定位与恢复）（Arduino Mega 2560 Pro · R04-002） |
| [r04-atmega2560-error-003.md](./r04-atmega2560-error-003.md) | 错误码 | atmega2560 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | ATmega2560 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（ATmega2560-16AU（TQFP-100） · R04-003） |
| [r04-atmega2560-error-004.md](./r04-atmega2560-error-004.md) | 错误码 | atmega2560 | 电源/低功耗：低功耗模式与唤醒（定位与恢复） | ATmega2560 错误码速查表：低功耗模式与唤醒（定位与恢复）（ATmega2560-16CU · R04-004） |
| [r04-atmega2560-error-005.md](./r04-atmega2560-error-005.md) | 错误码 | atmega2560 | 电源/低功耗：核心电压与电源域（定位与恢复） | ATmega2560 错误码速查表：核心电压与电源域（定位与恢复）（RAMPS 1.4 控制板 · R04-005） |
| [r04-atmega2560-api-001.md](./r04-atmega2560-api-001.md) | API 对照 | atmega2560 | ADC/模拟采样：ADC 校准与线性化（API 与寄存器） | ATmega2560 API 对照速查表：ADC 校准与线性化（API 与寄存器）（Arduino Mega 2560 R3 · R04-001） |
| [r04-atmega2560-api-002.md](./r04-atmega2560-api-002.md) | API 对照 | atmega2560 | ADC/模拟采样：ADC 噪声滤波与平均值（API 与寄存器） | ATmega2560 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）（Arduino Mega 2560 Pro · R04-002） |
| [r04-atmega2560-api-003.md](./r04-atmega2560-api-003.md) | API 对照 | atmega2560 | ADC/模拟采样：ADC 过压保护与误差预算（API 与寄存器） | ATmega2560 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）（ATmega2560-16AU（TQFP-100） · R04-003） |
| [r04-atmega2560-api-004.md](./r04-atmega2560-api-004.md) | API 对照 | atmega2560 | PWM/定时输出：PWM 定时器与输出通道（API 与寄存器） | ATmega2560 API 对照速查表：PWM 定时器与输出通道（API 与寄存器）（ATmega2560-16CU · R04-004） |
| [r04-atmega2560-api-005.md](./r04-atmega2560-api-005.md) | API 对照 | atmega2560 | PWM/定时输出：PWM 频率与占空比计算（API 与寄存器） | ATmega2560 API 对照速查表：PWM 频率与占空比计算（API 与寄存器）（RAMPS 1.4 控制板 · R04-005） |
| [r04-atmega2560-porting-001.md](./r04-atmega2560-porting-001.md) | 移植/验证 | atmega2560 | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | ATmega2560 移植/验证速查表：从 其他 AVR 迁到 ATmega2560——ADC 采样时间与输入阻抗（迁移与回归）（其他 AVR → ATmega2560 · R04-001） |
| [r04-atmega2560-porting-002.md](./r04-atmega2560-porting-002.md) | 移植/验证 | atmega2560 | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——ADC 分压采样与量程换算（迁移与回归）（ATmega32U4 → ATmega2560 · R04-002） |
| [r04-atmega2560-porting-003.md](./r04-atmega2560-porting-003.md) | 移植/验证 | atmega2560 | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——ADC 多通道扫描与 DMA（迁移与回归）（ATtiny → ATmega2560 · R04-003） |
| [r04-atmega2560-porting-004.md](./r04-atmega2560-porting-004.md) | 移植/验证 | atmega2560 | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——ADC 校准与线性化（迁移与回归）（ATmega32U4 → ATmega2560 · R04-004） |
| [r04-atmega328p-pinout-001.md](./r04-atmega328p-pinout-001.md) | 引脚映射 | atmega328p | 电源/低功耗：复位与上电时序（引脚与电气） | ATmega328P 引脚映射速查表：复位与上电时序（引脚与电气）（Arduino Uno R3 · R04-001） |
| [r04-atmega328p-pinout-002.md](./r04-atmega328p-pinout-002.md) | 引脚映射 | atmega328p | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | ATmega328P 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Arduino Nano V3 · R04-002） |
| [r04-atmega328p-pinout-003.md](./r04-atmega328p-pinout-003.md) | 引脚映射 | atmega328p | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | ATmega328P 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ATmega328P-PU（DIP-28） · R04-003） |
| [r04-atmega328p-pinout-004.md](./r04-atmega328p-pinout-004.md) | 引脚映射 | atmega328p | 电源/低功耗：核心电压与电源域（引脚与电气） | ATmega328P 引脚映射速查表：核心电压与电源域（引脚与电气）（ATmega328P-AU（TQFP-32） · R04-004） |
| [r04-atmega328p-pinout-005.md](./r04-atmega328p-pinout-005.md) | 引脚映射 | atmega328p | 电源/低功耗：电流采样与功耗测量（引脚与电气） | ATmega328P 引脚映射速查表：电流采样与功耗测量（引脚与电气）（Pro Mini 3.3V/5V · R04-005） |
| [r04-atmega328p-pinout-006.md](./r04-atmega328p-pinout-006.md) | 引脚映射 | atmega328p | 电源/低功耗：保险丝与反接保护（引脚与电气） | ATmega328P 引脚映射速查表：保险丝与反接保护（引脚与电气）（Arduino Uno R3 · R04-006） |
| [r04-atmega328p-pinout-007.md](./r04-atmega328p-pinout-007.md) | 引脚映射 | atmega328p | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | ATmega328P 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Arduino Nano V3 · R04-007） |
| [r04-atmega328p-pinout-008.md](./r04-atmega328p-pinout-008.md) | 引脚映射 | atmega328p | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | ATmega328P 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（ATmega328P-PU（DIP-28） · R04-008） |
| [r04-atmega328p-pinout-009.md](./r04-atmega328p-pinout-009.md) | 引脚映射 | atmega328p | 电机/执行器：步进电机脉冲与方向（引脚与电气） | ATmega328P 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（ATmega328P-AU（TQFP-32） · R04-009） |
| [r04-atmega328p-pinout-010.md](./r04-atmega328p-pinout-010.md) | 引脚映射 | atmega328p | 电机/执行器：编码器 A/B 相输入（引脚与电气） | ATmega328P 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（Pro Mini 3.3V/5V · R04-010） |
| [r04-atmega328p-pinout-011.md](./r04-atmega328p-pinout-011.md) | 引脚映射 | atmega328p | 电机/执行器：电机电流采样（引脚与电气） | ATmega328P 引脚映射速查表：电机电流采样（引脚与电气）（Arduino Uno R3 · R04-011） |
| [r04-atmega328p-pinout-012.md](./r04-atmega328p-pinout-012.md) | 引脚映射 | atmega328p | 电机/执行器：限位开关与急停输入（引脚与电气） | ATmega328P 引脚映射速查表：限位开关与急停输入（引脚与电气）（Arduino Nano V3 · R04-012） |
| [r04-atmega328p-pinout-013.md](./r04-atmega328p-pinout-013.md) | 引脚映射 | atmega328p | 电机/执行器：舵机供电与 PWM（引脚与电气） | ATmega328P 引脚映射速查表：舵机供电与 PWM（引脚与电气）（ATmega328P-PU（DIP-28） · R04-013） |
| [r04-atmega328p-pinout-014.md](./r04-atmega328p-pinout-014.md) | 引脚映射 | atmega328p | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | ATmega328P 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（ATmega328P-AU（TQFP-32） · R04-014） |
| [r04-atmega328p-pinout-015.md](./r04-atmega328p-pinout-015.md) | 引脚映射 | atmega328p | 电池/充电管理：电池电压采样与分压（引脚与电气） | ATmega328P 引脚映射速查表：电池电压采样与分压（引脚与电气）（Pro Mini 3.3V/5V · R04-015） |
| [r04-atmega328p-pinout-016.md](./r04-atmega328p-pinout-016.md) | 引脚映射 | atmega328p | 电池/充电管理：充电芯片使能与状态（引脚与电气） | ATmega328P 引脚映射速查表：充电芯片使能与状态（引脚与电气）（Arduino Uno R3 · R04-016） |
| [r04-atmega328p-pinout-017.md](./r04-atmega328p-pinout-017.md) | 引脚映射 | atmega328p | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | ATmega328P 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Arduino Nano V3 · R04-017） |
| [r04-atmega328p-periph-001.md](./r04-atmega328p-periph-001.md) | 外设/寄存器 | atmega328p | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | ATmega328P 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Arduino Uno R3 · R04-001） |
| [r04-atmega328p-periph-002.md](./r04-atmega328p-periph-002.md) | 外设/寄存器 | atmega328p | 电池/充电管理：NTC 温度采样（寄存器与配置） | ATmega328P 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（Arduino Nano V3 · R04-002） |
| [r04-atmega328p-periph-003.md](./r04-atmega328p-periph-003.md) | 外设/寄存器 | atmega328p | 电池/充电管理：欠压与过流保护（寄存器与配置） | ATmega328P 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（ATmega328P-PU（DIP-28） · R04-003） |
| [r04-atmega328p-periph-004.md](./r04-atmega328p-periph-004.md) | 外设/寄存器 | atmega328p | 电池/充电管理：电池保护板与均衡（寄存器与配置） | ATmega328P 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ATmega328P-AU（TQFP-32） · R04-004） |
| [r04-atmega328p-periph-005.md](./r04-atmega328p-periph-005.md) | 外设/寄存器 | atmega328p | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | ATmega328P 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（Pro Mini 3.3V/5V · R04-005） |
| [r04-atmega328p-periph-006.md](./r04-atmega328p-periph-006.md) | 外设/寄存器 | atmega328p | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | ATmega328P 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（Arduino Uno R3 · R04-006） |
| [r04-atmega328p-periph-007.md](./r04-atmega328p-periph-007.md) | 外设/寄存器 | atmega328p | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | ATmega328P 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（Arduino Nano V3 · R04-007） |
| [r04-atmega328p-periph-008.md](./r04-atmega328p-periph-008.md) | 外设/寄存器 | atmega328p | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | ATmega328P 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（ATmega328P-PU（DIP-28） · R04-008） |
| [r04-atmega328p-periph-009.md](./r04-atmega328p-periph-009.md) | 外设/寄存器 | atmega328p | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | ATmega328P 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（ATmega328P-AU（TQFP-32） · R04-009） |
| [r04-atmega328p-periph-010.md](./r04-atmega328p-periph-010.md) | 外设/寄存器 | atmega328p | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | ATmega328P 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（Pro Mini 3.3V/5V · R04-010） |
| [r04-atmega328p-periph-011.md](./r04-atmega328p-periph-011.md) | 外设/寄存器 | atmega328p | ADC/模拟采样：ADC 多通道扫描与 DMA（寄存器与配置） | ATmega328P 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（Arduino Uno R3 · R04-011） |
| [r04-atmega328p-periph-012.md](./r04-atmega328p-periph-012.md) | 外设/寄存器 | atmega328p | ADC/模拟采样：ADC 校准与线性化（寄存器与配置） | ATmega328P 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（Arduino Nano V3 · R04-012） |
| [r04-atmega328p-periph-013.md](./r04-atmega328p-periph-013.md) | 外设/寄存器 | atmega328p | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | ATmega328P 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（ATmega328P-PU（DIP-28） · R04-013） |
| [r04-atmega328p-periph-014.md](./r04-atmega328p-periph-014.md) | 外设/寄存器 | atmega328p | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | ATmega328P 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ATmega328P-AU（TQFP-32） · R04-014） |
| [r04-atmega328p-wiring-001.md](./r04-atmega328p-wiring-001.md) | 模块接线 | atmega328p | PWM/定时输出：PWM 调光与限流（接线与保护） | ATmega328P 模块接线速查表：PWM 调光与限流（接线与保护）（Arduino Uno R3 · R04-001） |
| [r04-atmega328p-wiring-002.md](./r04-atmega328p-wiring-002.md) | 模块接线 | atmega328p | PWM/定时输出：PWM 输入捕获与编码器（接线与保护） | ATmega328P 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（Arduino Nano V3 · R04-002） |
| [r04-atmega328p-wiring-003.md](./r04-atmega328p-wiring-003.md) | 模块接线 | atmega328p | PWM/定时输出：PWM 刹车与急停保护（接线与保护） | ATmega328P 模块接线速查表：PWM 刹车与急停保护（接线与保护）（ATmega328P-PU（DIP-28） · R04-003） |
| [r04-atmega328p-wiring-004.md](./r04-atmega328p-wiring-004.md) | 模块接线 | atmega328p | PWM/定时输出：PWM 高频驱动与走线（接线与保护） | ATmega328P 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ATmega328P-AU（TQFP-32） · R04-004） |
| [r04-atmega328p-wiring-005.md](./r04-atmega328p-wiring-005.md) | 模块接线 | atmega328p | 电源/低功耗：主电源输入与稳压（接线与保护） | ATmega328P 模块接线速查表：主电源输入与稳压（接线与保护）（Pro Mini 3.3V/5V · R04-005） |
| [r04-atmega328p-wiring-006.md](./r04-atmega328p-wiring-006.md) | 模块接线 | atmega328p | 电源/低功耗：电源去耦与地回流（接线与保护） | ATmega328P 模块接线速查表：电源去耦与地回流（接线与保护）（Arduino Uno R3 · R04-006） |
| [r04-atmega328p-wiring-007.md](./r04-atmega328p-wiring-007.md) | 模块接线 | atmega328p | 电源/低功耗：复位与上电时序（接线与保护） | ATmega328P 模块接线速查表：复位与上电时序（接线与保护）（Arduino Nano V3 · R04-007） |
| [r04-atmega328p-wiring-008.md](./r04-atmega328p-wiring-008.md) | 模块接线 | atmega328p | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | ATmega328P 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ATmega328P-PU（DIP-28） · R04-008） |
| [r04-atmega328p-toolchain-001.md](./r04-atmega328p-toolchain-001.md) | 工具链命令 | atmega328p | 电源/低功耗：电源去耦与地回流（命令与验证） | ATmega328P 工具链命令速查表：电源去耦与地回流（命令与验证）（Arduino Uno R3 · R04-001） |
| [r04-atmega328p-toolchain-002.md](./r04-atmega328p-toolchain-002.md) | 工具链命令 | atmega328p | 电源/低功耗：复位与上电时序（命令与验证） | ATmega328P 工具链命令速查表：复位与上电时序（命令与验证）（Arduino Nano V3 · R04-002） |
| [r04-atmega328p-toolchain-003.md](./r04-atmega328p-toolchain-003.md) | 工具链命令 | atmega328p | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | ATmega328P 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（ATmega328P-PU（DIP-28） · R04-003） |
| [r04-atmega328p-toolchain-004.md](./r04-atmega328p-toolchain-004.md) | 工具链命令 | atmega328p | 电源/低功耗：低功耗模式与唤醒（命令与验证） | ATmega328P 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ATmega328P-AU（TQFP-32） · R04-004） |
| [r04-atmega328p-toolchain-005.md](./r04-atmega328p-toolchain-005.md) | 工具链命令 | atmega328p | 电源/低功耗：核心电压与电源域（命令与验证） | ATmega328P 工具链命令速查表：核心电压与电源域（命令与验证）（Pro Mini 3.3V/5V · R04-005） |
| [r04-atmega328p-toolchain-006.md](./r04-atmega328p-toolchain-006.md) | 工具链命令 | atmega328p | 电源/低功耗：电流采样与功耗测量（命令与验证） | ATmega328P 工具链命令速查表：电流采样与功耗测量（命令与验证）（Arduino Uno R3 · R04-006） |
| [r04-atmega328p-toolchain-007.md](./r04-atmega328p-toolchain-007.md) | 工具链命令 | atmega328p | 电源/低功耗：保险丝与反接保护（命令与验证） | ATmega328P 工具链命令速查表：保险丝与反接保护（命令与验证）（Arduino Nano V3 · R04-007） |
| [r04-atmega328p-toolchain-008.md](./r04-atmega328p-toolchain-008.md) | 工具链命令 | atmega328p | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | ATmega328P 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（ATmega328P-PU（DIP-28） · R04-008） |
| [r04-atmega328p-toolchain-009.md](./r04-atmega328p-toolchain-009.md) | 工具链命令 | atmega328p | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | ATmega328P 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（ATmega328P-AU（TQFP-32） · R04-009） |
| [r04-atmega328p-toolchain-010.md](./r04-atmega328p-toolchain-010.md) | 工具链命令 | atmega328p | 电机/执行器：步进电机脉冲与方向（命令与验证） | ATmega328P 工具链命令速查表：步进电机脉冲与方向（命令与验证）（Pro Mini 3.3V/5V · R04-010） |
| [r04-atmega328p-error-001.md](./r04-atmega328p-error-001.md) | 错误码 | atmega328p | 电机/执行器：舵机供电与 PWM（定位与恢复） | ATmega328P 错误码速查表：舵机供电与 PWM（定位与恢复）（Arduino Uno R3 · R04-001） |
| [r04-atmega328p-error-002.md](./r04-atmega328p-error-002.md) | 错误码 | atmega328p | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | ATmega328P 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（Arduino Nano V3 · R04-002） |
| [r04-atmega328p-error-003.md](./r04-atmega328p-error-003.md) | 错误码 | atmega328p | 电池/充电管理：电池电压采样与分压（定位与恢复） | ATmega328P 错误码速查表：电池电压采样与分压（定位与恢复）（ATmega328P-PU（DIP-28） · R04-003） |
| [r04-atmega328p-error-004.md](./r04-atmega328p-error-004.md) | 错误码 | atmega328p | 电池/充电管理：充电芯片使能与状态（定位与恢复） | ATmega328P 错误码速查表：充电芯片使能与状态（定位与恢复）（ATmega328P-AU（TQFP-32） · R04-004） |
| [r04-atmega328p-error-005.md](./r04-atmega328p-error-005.md) | 错误码 | atmega328p | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | ATmega328P 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（Pro Mini 3.3V/5V · R04-005） |
| [r04-atmega328p-error-006.md](./r04-atmega328p-error-006.md) | 错误码 | atmega328p | 电池/充电管理：NTC 温度采样（定位与恢复） | ATmega328P 错误码速查表：NTC 温度采样（定位与恢复）（Arduino Uno R3 · R04-006） |
| [r04-atmega328p-error-007.md](./r04-atmega328p-error-007.md) | 错误码 | atmega328p | 电池/充电管理：欠压与过流保护（定位与恢复） | ATmega328P 错误码速查表：欠压与过流保护（定位与恢复）（Arduino Nano V3 · R04-007） |
| [r04-atmega328p-api-001.md](./r04-atmega328p-api-001.md) | API 对照 | atmega328p | 电机/执行器：舵机供电与 PWM（API 与寄存器） | ATmega328P API 对照速查表：舵机供电与 PWM（API 与寄存器）（Arduino Uno R3 · R04-001） |
| [r04-atmega328p-api-002.md](./r04-atmega328p-api-002.md) | API 对照 | atmega328p | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | ATmega328P API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（Arduino Nano V3 · R04-002） |
| [r04-atmega328p-api-003.md](./r04-atmega328p-api-003.md) | API 对照 | atmega328p | 电池/充电管理：电池电压采样与分压（API 与寄存器） | ATmega328P API 对照速查表：电池电压采样与分压（API 与寄存器）（ATmega328P-PU（DIP-28） · R04-003） |
| [r04-atmega328p-api-004.md](./r04-atmega328p-api-004.md) | API 对照 | atmega328p | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | ATmega328P API 对照速查表：充电芯片使能与状态（API 与寄存器）（ATmega328P-AU（TQFP-32） · R04-004） |
| [r04-atmega328p-api-005.md](./r04-atmega328p-api-005.md) | API 对照 | atmega328p | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | ATmega328P API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（Pro Mini 3.3V/5V · R04-005） |
| [r04-atmega328p-api-006.md](./r04-atmega328p-api-006.md) | API 对照 | atmega328p | 电池/充电管理：NTC 温度采样（API 与寄存器） | ATmega328P API 对照速查表：NTC 温度采样（API 与寄存器）（Arduino Uno R3 · R04-006） |
| [r04-atmega328p-api-007.md](./r04-atmega328p-api-007.md) | API 对照 | atmega328p | 电池/充电管理：欠压与过流保护（API 与寄存器） | ATmega328P API 对照速查表：欠压与过流保护（API 与寄存器）（Arduino Nano V3 · R04-007） |
| [r04-atmega328p-porting-001.md](./r04-atmega328p-porting-001.md) | 移植/验证 | atmega328p | 电源/低功耗：复位与上电时序（迁移与回归） | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——复位与上电时序（迁移与回归）（STM32F1 → ATmega328P · R04-001） |
| [r04-atmega328p-porting-002.md](./r04-atmega328p-porting-002.md) | 移植/验证 | atmega328p | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——模拟电源 AVCC/VDDA 与参考（迁移与回归）（ESP32-S3 → ATmega328P · R04-002） |
| [r04-atmega328p-porting-003.md](./r04-atmega328p-porting-003.md) | 移植/验证 | atmega328p | 电源/低功耗：低功耗模式与唤醒（迁移与回归） | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——低功耗模式与唤醒（迁移与回归）（ATtiny → ATmega328P · R04-003） |
| [r04-atmega328p-porting-004.md](./r04-atmega328p-porting-004.md) | 移植/验证 | atmega328p | 电源/低功耗：核心电压与电源域（迁移与回归） | ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——核心电压与电源域（迁移与回归）（其他 AVR → ATmega328P · R04-004） |
| [r04-atmega328p-porting-005.md](./r04-atmega328p-porting-005.md) | 移植/验证 | atmega328p | 电源/低功耗：电流采样与功耗测量（迁移与回归） | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——电流采样与功耗测量（迁移与回归）（ATtiny → ATmega328P · R04-005） |
| [r04-atmega328p-porting-006.md](./r04-atmega328p-porting-006.md) | 移植/验证 | atmega328p | 电源/低功耗：保险丝与反接保护（迁移与回归） | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——保险丝与反接保护（迁移与回归）（ATtiny → ATmega328P · R04-006） |
| [r04-atmega328p-porting-007.md](./r04-atmega328p-porting-007.md) | 移植/验证 | atmega328p | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——直流电机 PWM/DIR 驱动（迁移与回归）（ATmega2560 → ATmega328P · R04-007） |
| [r04-atmega32u4-pinout-001.md](./r04-atmega32u4-pinout-001.md) | 引脚映射 | atmega32u4 | 电源/低功耗：电源去耦与地回流（引脚与电气） | ATmega32U4 引脚映射速查表：电源去耦与地回流（引脚与电气）（Arduino Leonardo · R04-001） |
| [r04-atmega32u4-pinout-002.md](./r04-atmega32u4-pinout-002.md) | 引脚映射 | atmega32u4 | 电源/低功耗：复位与上电时序（引脚与电气） | ATmega32U4 引脚映射速查表：复位与上电时序（引脚与电气）（Arduino Micro · R04-002） |
| [r04-atmega32u4-pinout-003.md](./r04-atmega32u4-pinout-003.md) | 引脚映射 | atmega32u4 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | ATmega32U4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Pro Micro 5V/16MHz · R04-003） |
| [r04-atmega32u4-pinout-004.md](./r04-atmega32u4-pinout-004.md) | 引脚映射 | atmega32u4 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | ATmega32U4 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ATmega32U4-AU（TQFP-44） · R04-004） |
| [r04-atmega32u4-pinout-005.md](./r04-atmega32u4-pinout-005.md) | 引脚映射 | atmega32u4 | 电源/低功耗：核心电压与电源域（引脚与电气） | ATmega32U4 引脚映射速查表：核心电压与电源域（引脚与电气）（ATmega32U4-MU（QFN-44） · R04-005） |
| [r04-atmega32u4-pinout-006.md](./r04-atmega32u4-pinout-006.md) | 引脚映射 | atmega32u4 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | ATmega32U4 引脚映射速查表：电流采样与功耗测量（引脚与电气）（Arduino Leonardo · R04-006） |
| [r04-atmega32u4-pinout-007.md](./r04-atmega32u4-pinout-007.md) | 引脚映射 | atmega32u4 | 电源/低功耗：保险丝与反接保护（引脚与电气） | ATmega32U4 引脚映射速查表：保险丝与反接保护（引脚与电气）（Arduino Micro · R04-007） |
| [r04-atmega32u4-pinout-008.md](./r04-atmega32u4-pinout-008.md) | 引脚映射 | atmega32u4 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | ATmega32U4 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Pro Micro 5V/16MHz · R04-008） |
| [r04-atmega32u4-pinout-009.md](./r04-atmega32u4-pinout-009.md) | 引脚映射 | atmega32u4 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | ATmega32U4 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（ATmega32U4-AU（TQFP-44） · R04-009） |
| [r04-atmega32u4-periph-001.md](./r04-atmega32u4-periph-001.md) | 外设/寄存器 | atmega32u4 | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | ATmega32U4 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（Arduino Leonardo · R04-001） |
| [r04-atmega32u4-periph-002.md](./r04-atmega32u4-periph-002.md) | 外设/寄存器 | atmega32u4 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | ATmega32U4 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（Arduino Micro · R04-002） |
| [r04-atmega32u4-periph-003.md](./r04-atmega32u4-periph-003.md) | 外设/寄存器 | atmega32u4 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | ATmega32U4 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（Pro Micro 5V/16MHz · R04-003） |
| [r04-atmega32u4-periph-004.md](./r04-atmega32u4-periph-004.md) | 外设/寄存器 | atmega32u4 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | ATmega32U4 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ATmega32U4-AU（TQFP-44） · R04-004） |
| [r04-atmega32u4-periph-005.md](./r04-atmega32u4-periph-005.md) | 外设/寄存器 | atmega32u4 | 电池/充电管理：NTC 温度采样（寄存器与配置） | ATmega32U4 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（ATmega32U4-MU（QFN-44） · R04-005） |
| [r04-atmega32u4-periph-006.md](./r04-atmega32u4-periph-006.md) | 外设/寄存器 | atmega32u4 | 电池/充电管理：欠压与过流保护（寄存器与配置） | ATmega32U4 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（Arduino Leonardo · R04-006） |
| [r04-atmega32u4-periph-007.md](./r04-atmega32u4-periph-007.md) | 外设/寄存器 | atmega32u4 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | ATmega32U4 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Arduino Micro · R04-007） |
| [r04-atmega32u4-periph-008.md](./r04-atmega32u4-periph-008.md) | 外设/寄存器 | atmega32u4 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | ATmega32U4 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（Pro Micro 5V/16MHz · R04-008） |
| [r04-atmega32u4-wiring-001.md](./r04-atmega32u4-wiring-001.md) | 模块接线 | atmega32u4 | 电机/执行器：舵机供电与 PWM（接线与保护） | ATmega32U4 模块接线速查表：舵机供电与 PWM（接线与保护）（Arduino Leonardo · R04-001） |
| [r04-atmega32u4-wiring-002.md](./r04-atmega32u4-wiring-002.md) | 模块接线 | atmega32u4 | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | ATmega32U4 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（Arduino Micro · R04-002） |
| [r04-atmega32u4-wiring-003.md](./r04-atmega32u4-wiring-003.md) | 模块接线 | atmega32u4 | 电池/充电管理：电池电压采样与分压（接线与保护） | ATmega32U4 模块接线速查表：电池电压采样与分压（接线与保护）（Pro Micro 5V/16MHz · R04-003） |
| [r04-atmega32u4-wiring-004.md](./r04-atmega32u4-wiring-004.md) | 模块接线 | atmega32u4 | 电池/充电管理：充电芯片使能与状态（接线与保护） | ATmega32U4 模块接线速查表：充电芯片使能与状态（接线与保护）（ATmega32U4-AU（TQFP-44） · R04-004） |
| [r04-atmega32u4-wiring-005.md](./r04-atmega32u4-wiring-005.md) | 模块接线 | atmega32u4 | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | ATmega32U4 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ATmega32U4-MU（QFN-44） · R04-005） |
| [r04-atmega32u4-toolchain-001.md](./r04-atmega32u4-toolchain-001.md) | 工具链命令 | atmega32u4 | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | ATmega32U4 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（Arduino Leonardo · R04-001） |
| [r04-atmega32u4-toolchain-002.md](./r04-atmega32u4-toolchain-002.md) | 工具链命令 | atmega32u4 | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | ATmega32U4 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（Arduino Micro · R04-002） |
| [r04-atmega32u4-toolchain-003.md](./r04-atmega32u4-toolchain-003.md) | 工具链命令 | atmega32u4 | ADC/模拟采样：ADC 采样时间与输入阻抗（命令与验证） | ATmega32U4 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（Pro Micro 5V/16MHz · R04-003） |
| [r04-atmega32u4-toolchain-004.md](./r04-atmega32u4-toolchain-004.md) | 工具链命令 | atmega32u4 | ADC/模拟采样：ADC 分压采样与量程换算（命令与验证） | ATmega32U4 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（ATmega32U4-AU（TQFP-44） · R04-004） |
| [r04-atmega32u4-toolchain-005.md](./r04-atmega32u4-toolchain-005.md) | 工具链命令 | atmega32u4 | ADC/模拟采样：ADC 多通道扫描与 DMA（命令与验证） | ATmega32U4 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（ATmega32U4-MU（QFN-44） · R04-005） |
| [r04-atmega32u4-toolchain-006.md](./r04-atmega32u4-toolchain-006.md) | 工具链命令 | atmega32u4 | ADC/模拟采样：ADC 校准与线性化（命令与验证） | ATmega32U4 工具链命令速查表：ADC 校准与线性化（命令与验证）（Arduino Leonardo · R04-006） |
| [r04-atmega32u4-error-001.md](./r04-atmega32u4-error-001.md) | 错误码 | atmega32u4 | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | ATmega32U4 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（Arduino Leonardo · R04-001） |
| [r04-atmega32u4-error-002.md](./r04-atmega32u4-error-002.md) | 错误码 | atmega32u4 | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | ATmega32U4 错误码速查表：ADC 参考电压与去耦（定位与恢复）（Arduino Micro · R04-002） |
| [r04-atmega32u4-error-003.md](./r04-atmega32u4-error-003.md) | 错误码 | atmega32u4 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | ATmega32U4 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（Pro Micro 5V/16MHz · R04-003） |
| [r04-atmega32u4-error-004.md](./r04-atmega32u4-error-004.md) | 错误码 | atmega32u4 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | ATmega32U4 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（ATmega32U4-AU（TQFP-44） · R04-004） |
| [r04-atmega32u4-api-001.md](./r04-atmega32u4-api-001.md) | API 对照 | atmega32u4 | 电池/充电管理：电池电压采样与分压（API 与寄存器） | ATmega32U4 API 对照速查表：电池电压采样与分压（API 与寄存器）（Arduino Leonardo · R04-001） |
| [r04-atmega32u4-api-002.md](./r04-atmega32u4-api-002.md) | API 对照 | atmega32u4 | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | ATmega32U4 API 对照速查表：充电芯片使能与状态（API 与寄存器）（Arduino Micro · R04-002） |
| [r04-atmega32u4-api-003.md](./r04-atmega32u4-api-003.md) | API 对照 | atmega32u4 | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | ATmega32U4 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（Pro Micro 5V/16MHz · R04-003） |
| [r04-atmega32u4-api-004.md](./r04-atmega32u4-api-004.md) | API 对照 | atmega32u4 | 电池/充电管理：NTC 温度采样（API 与寄存器） | ATmega32U4 API 对照速查表：NTC 温度采样（API 与寄存器）（ATmega32U4-AU（TQFP-44） · R04-004） |
| [r04-atmega32u4-porting-001.md](./r04-atmega32u4-porting-001.md) | 移植/验证 | atmega32u4 | 电池/充电管理：欠压与过流保护（迁移与回归） | ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——欠压与过流保护（迁移与回归）（其他 AVR → ATmega32U4 · R04-001） |
| [r04-atmega32u4-porting-002.md](./r04-atmega32u4-porting-002.md) | 移植/验证 | atmega32u4 | 电池/充电管理：电池保护板与均衡（迁移与回归） | ATmega32U4 移植/验证速查表：从 ATtiny 迁到 ATmega32U4——电池保护板与均衡（迁移与回归）（ATtiny → ATmega32U4 · R04-002） |
| [r04-atmega32u4-porting-003.md](./r04-atmega32u4-porting-003.md) | 移植/验证 | atmega32u4 | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——电源路径与 USB 电池切换（迁移与回归）（ATmega328P → ATmega32U4 · R04-003） |
| [r04-atmega32u4-porting-004.md](./r04-atmega32u4-porting-004.md) | 移植/验证 | atmega32u4 | 电池/充电管理：低功耗续航与休眠（迁移与回归） | ATmega32U4 移植/验证速查表：从 ATmega2560 迁到 ATmega32U4——低功耗续航与休眠（迁移与回归）（ATmega2560 → ATmega32U4 · R04-004） |
| [r04-attiny-pinout-001.md](./r04-attiny-pinout-001.md) | 引脚映射 | attiny | 电池/充电管理：电源路径与 USB 电池切换（引脚与电气） | ATtiny 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（ATtiny85-20PU · R04-001） |
| [r04-attiny-pinout-002.md](./r04-attiny-pinout-002.md) | 引脚映射 | attiny | 电池/充电管理：低功耗续航与休眠（引脚与电气） | ATtiny 引脚映射速查表：低功耗续航与休眠（引脚与电气）（ATtiny84A · R04-002） |
| [r04-attiny-pinout-003.md](./r04-attiny-pinout-003.md) | 引脚映射 | attiny | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | ATtiny 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（ATtiny25/45/85 · R04-003） |
| [r04-attiny-pinout-004.md](./r04-attiny-pinout-004.md) | 引脚映射 | attiny | ADC/模拟采样：ADC 参考电压与去耦（引脚与电气） | ATtiny 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（ATtiny1616（tinyAVR 1-series） · R04-004） |
| [r04-attiny-pinout-005.md](./r04-attiny-pinout-005.md) | 引脚映射 | attiny | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | ATtiny 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-005） |
| [r04-attiny-pinout-006.md](./r04-attiny-pinout-006.md) | 引脚映射 | attiny | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | ATtiny 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（ATtiny85-20PU · R04-006） |
| [r04-attiny-pinout-007.md](./r04-attiny-pinout-007.md) | 引脚映射 | attiny | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | ATtiny 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ATtiny84A · R04-007） |
| [r04-attiny-pinout-008.md](./r04-attiny-pinout-008.md) | 引脚映射 | attiny | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | ATtiny 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ATtiny25/45/85 · R04-008） |
| [r04-attiny-pinout-009.md](./r04-attiny-pinout-009.md) | 引脚映射 | attiny | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | ATtiny 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ATtiny1616（tinyAVR 1-series） · R04-009） |
| [r04-attiny-pinout-010.md](./r04-attiny-pinout-010.md) | 引脚映射 | attiny | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | ATtiny 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-010） |
| [r04-attiny-pinout-011.md](./r04-attiny-pinout-011.md) | 引脚映射 | attiny | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | ATtiny 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ATtiny85-20PU · R04-011） |
| [r04-attiny-periph-001.md](./r04-attiny-periph-001.md) | 外设/寄存器 | attiny | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | ATtiny 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ATtiny85-20PU · R04-001） |
| [r04-attiny-periph-002.md](./r04-attiny-periph-002.md) | 外设/寄存器 | attiny | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | ATtiny 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（ATtiny84A · R04-002） |
| [r04-attiny-periph-003.md](./r04-attiny-periph-003.md) | 外设/寄存器 | attiny | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | ATtiny 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（ATtiny25/45/85 · R04-003） |
| [r04-attiny-periph-004.md](./r04-attiny-periph-004.md) | 外设/寄存器 | attiny | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | ATtiny 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ATtiny1616（tinyAVR 1-series） · R04-004） |
| [r04-attiny-periph-005.md](./r04-attiny-periph-005.md) | 外设/寄存器 | attiny | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | ATtiny 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-005） |
| [r04-attiny-periph-006.md](./r04-attiny-periph-006.md) | 外设/寄存器 | attiny | PWM/定时输出：PWM 调光与限流（寄存器与配置） | ATtiny 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（ATtiny85-20PU · R04-006） |
| [r04-attiny-periph-007.md](./r04-attiny-periph-007.md) | 外设/寄存器 | attiny | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | ATtiny 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（ATtiny84A · R04-007） |
| [r04-attiny-periph-008.md](./r04-attiny-periph-008.md) | 外设/寄存器 | attiny | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | ATtiny 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（ATtiny25/45/85 · R04-008） |
| [r04-attiny-periph-009.md](./r04-attiny-periph-009.md) | 外设/寄存器 | attiny | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | ATtiny 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ATtiny1616（tinyAVR 1-series） · R04-009） |
| [r04-attiny-wiring-001.md](./r04-attiny-wiring-001.md) | 模块接线 | attiny | 电机/执行器：电机电流采样（接线与保护） | ATtiny 模块接线速查表：电机电流采样（接线与保护）（ATtiny85-20PU · R04-001） |
| [r04-attiny-wiring-002.md](./r04-attiny-wiring-002.md) | 模块接线 | attiny | 电机/执行器：限位开关与急停输入（接线与保护） | ATtiny 模块接线速查表：限位开关与急停输入（接线与保护）（ATtiny84A · R04-002） |
| [r04-attiny-wiring-003.md](./r04-attiny-wiring-003.md) | 模块接线 | attiny | 电机/执行器：舵机供电与 PWM（接线与保护） | ATtiny 模块接线速查表：舵机供电与 PWM（接线与保护）（ATtiny25/45/85 · R04-003） |
| [r04-attiny-wiring-004.md](./r04-attiny-wiring-004.md) | 模块接线 | attiny | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | ATtiny 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ATtiny1616（tinyAVR 1-series） · R04-004） |
| [r04-attiny-wiring-005.md](./r04-attiny-wiring-005.md) | 模块接线 | attiny | 电池/充电管理：电池电压采样与分压（接线与保护） | ATtiny 模块接线速查表：电池电压采样与分压（接线与保护）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-005） |
| [r04-attiny-toolchain-001.md](./r04-attiny-toolchain-001.md) | 工具链命令 | attiny | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | ATtiny 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（ATtiny85-20PU · R04-001） |
| [r04-attiny-toolchain-002.md](./r04-attiny-toolchain-002.md) | 工具链命令 | attiny | 电机/执行器：步进电机脉冲与方向（命令与验证） | ATtiny 工具链命令速查表：步进电机脉冲与方向（命令与验证）（ATtiny84A · R04-002） |
| [r04-attiny-toolchain-003.md](./r04-attiny-toolchain-003.md) | 工具链命令 | attiny | 电机/执行器：编码器 A/B 相输入（命令与验证） | ATtiny 工具链命令速查表：编码器 A/B 相输入（命令与验证）（ATtiny25/45/85 · R04-003） |
| [r04-attiny-toolchain-004.md](./r04-attiny-toolchain-004.md) | 工具链命令 | attiny | 电机/执行器：电机电流采样（命令与验证） | ATtiny 工具链命令速查表：电机电流采样（命令与验证）（ATtiny1616（tinyAVR 1-series） · R04-004） |
| [r04-attiny-toolchain-005.md](./r04-attiny-toolchain-005.md) | 工具链命令 | attiny | 电机/执行器：限位开关与急停输入（命令与验证） | ATtiny 工具链命令速查表：限位开关与急停输入（命令与验证）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-005） |
| [r04-attiny-toolchain-006.md](./r04-attiny-toolchain-006.md) | 工具链命令 | attiny | 电机/执行器：舵机供电与 PWM（命令与验证） | ATtiny 工具链命令速查表：舵机供电与 PWM（命令与验证）（ATtiny85-20PU · R04-006） |
| [r04-attiny-toolchain-007.md](./r04-attiny-toolchain-007.md) | 工具链命令 | attiny | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | ATtiny 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（ATtiny84A · R04-007） |
| [r04-attiny-error-001.md](./r04-attiny-error-001.md) | 错误码 | attiny | 电源/低功耗：核心电压与电源域（定位与恢复） | ATtiny 错误码速查表：核心电压与电源域（定位与恢复）（ATtiny85-20PU · R04-001） |
| [r04-attiny-error-002.md](./r04-attiny-error-002.md) | 错误码 | attiny | 电源/低功耗：电流采样与功耗测量（定位与恢复） | ATtiny 错误码速查表：电流采样与功耗测量（定位与恢复）（ATtiny84A · R04-002） |
| [r04-attiny-error-003.md](./r04-attiny-error-003.md) | 错误码 | attiny | 电源/低功耗：保险丝与反接保护（定位与恢复） | ATtiny 错误码速查表：保险丝与反接保护（定位与恢复）（ATtiny25/45/85 · R04-003） |
| [r04-attiny-error-004.md](./r04-attiny-error-004.md) | 错误码 | attiny | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | ATtiny 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（ATtiny1616（tinyAVR 1-series） · R04-004） |
| [r04-attiny-api-001.md](./r04-attiny-api-001.md) | API 对照 | attiny | 电源/低功耗：保险丝与反接保护（API 与寄存器） | ATtiny API 对照速查表：保险丝与反接保护（API 与寄存器）（ATtiny85-20PU · R04-001） |
| [r04-attiny-api-002.md](./r04-attiny-api-002.md) | API 对照 | attiny | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | ATtiny API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（ATtiny84A · R04-002） |
| [r04-attiny-api-003.md](./r04-attiny-api-003.md) | API 对照 | attiny | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | ATtiny API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（ATtiny25/45/85 · R04-003） |
| [r04-attiny-api-004.md](./r04-attiny-api-004.md) | API 对照 | attiny | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | ATtiny API 对照速查表：步进电机脉冲与方向（API 与寄存器）（ATtiny1616（tinyAVR 1-series） · R04-004） |
| [r04-attiny-porting-001.md](./r04-attiny-porting-001.md) | 移植/验证 | attiny | 电机/执行器：MOSFET 栅极驱动与续流（迁移与回归） | ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——MOSFET 栅极驱动与续流（迁移与回归）（ATmega32U4 → ATtiny · R04-001） |
| [r04-attiny-porting-002.md](./r04-attiny-porting-002.md) | 移植/验证 | attiny | 电池/充电管理：电池电压采样与分压（迁移与回归） | ATtiny 移植/验证速查表：从 ATmega2560 迁到 ATtiny——电池电压采样与分压（迁移与回归）（ATmega2560 → ATtiny · R04-002） |
| [r04-attiny-porting-003.md](./r04-attiny-porting-003.md) | 移植/验证 | attiny | 电池/充电管理：充电芯片使能与状态（迁移与回归） | ATtiny 移植/验证速查表：从 其他 AVR 迁到 ATtiny——充电芯片使能与状态（迁移与回归）（其他 AVR → ATtiny · R04-003） |
| [r04-attiny-porting-004.md](./r04-attiny-porting-004.md) | 移植/验证 | attiny | 电池/充电管理：电量计 I2C 与电压读取（迁移与回归） | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——电量计 I2C 与电压读取（迁移与回归）（ATmega328P → ATtiny · R04-004） |
| [r04-attiny-porting-005.md](./r04-attiny-porting-005.md) | 移植/验证 | attiny | 电池/充电管理：NTC 温度采样（迁移与回归） | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——NTC 温度采样（迁移与回归）（ATmega328P → ATtiny · R04-005） |
| [r04-avr-other-pinout-001.md](./r04-avr-other-pinout-001.md) | 引脚映射 | avr-other | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | 其他 AVR 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（ATmega168PA · R04-001） |
| [r04-avr-other-pinout-002.md](./r04-avr-other-pinout-002.md) | 引脚映射 | avr-other | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | 其他 AVR 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ATmega1284P · R04-002） |
| [r04-avr-other-pinout-003.md](./r04-avr-other-pinout-003.md) | 引脚映射 | avr-other | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | 其他 AVR 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ATmega4809（megaAVR 0-series） · R04-003） |
| [r04-avr-other-pinout-004.md](./r04-avr-other-pinout-004.md) | 引脚映射 | avr-other | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | 其他 AVR 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（AT90USB1286 · R04-004） |
| [r04-avr-other-pinout-005.md](./r04-avr-other-pinout-005.md) | 引脚映射 | avr-other | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | 其他 AVR 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ATmega128A · R04-005） |
| [r04-avr-other-pinout-006.md](./r04-avr-other-pinout-006.md) | 引脚映射 | avr-other | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | 其他 AVR 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ATtiny412 · R04-006） |
| [r04-avr-other-pinout-007.md](./r04-avr-other-pinout-007.md) | 引脚映射 | avr-other | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | 其他 AVR 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ATmega168PA · R04-007） |
| [r04-avr-other-pinout-008.md](./r04-avr-other-pinout-008.md) | 引脚映射 | avr-other | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | 其他 AVR 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ATmega1284P · R04-008） |
| [r04-avr-other-pinout-009.md](./r04-avr-other-pinout-009.md) | 引脚映射 | avr-other | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | 其他 AVR 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ATmega4809（megaAVR 0-series） · R04-009） |
| [r04-avr-other-pinout-010.md](./r04-avr-other-pinout-010.md) | 引脚映射 | avr-other | PWM/定时输出：PWM 调光与限流（引脚与电气） | 其他 AVR 引脚映射速查表：PWM 调光与限流（引脚与电气）（AT90USB1286 · R04-010） |
| [r04-avr-other-pinout-011.md](./r04-avr-other-pinout-011.md) | 引脚映射 | avr-other | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | 其他 AVR 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ATmega128A · R04-011） |
| [r04-avr-other-pinout-012.md](./r04-avr-other-pinout-012.md) | 引脚映射 | avr-other | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | 其他 AVR 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ATtiny412 · R04-012） |
| [r04-avr-other-pinout-013.md](./r04-avr-other-pinout-013.md) | 引脚映射 | avr-other | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | 其他 AVR 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ATmega168PA · R04-013） |
| [r04-avr-other-pinout-014.md](./r04-avr-other-pinout-014.md) | 引脚映射 | avr-other | 电源/低功耗：主电源输入与稳压（引脚与电气） | 其他 AVR 引脚映射速查表：主电源输入与稳压（引脚与电气）（ATmega1284P · R04-014） |
| [r04-avr-other-periph-001.md](./r04-avr-other-periph-001.md) | 外设/寄存器 | avr-other | 电池/充电管理：电池保护板与均衡（寄存器与配置） | 其他 AVR 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ATmega168PA · R04-001） |
| [r04-avr-other-periph-002.md](./r04-avr-other-periph-002.md) | 外设/寄存器 | avr-other | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | 其他 AVR 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（ATmega1284P · R04-002） |
| [r04-avr-other-periph-003.md](./r04-avr-other-periph-003.md) | 外设/寄存器 | avr-other | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | 其他 AVR 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（ATmega4809（megaAVR 0-series） · R04-003） |
| [r04-avr-other-periph-004.md](./r04-avr-other-periph-004.md) | 外设/寄存器 | avr-other | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | 其他 AVR 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（AT90USB1286 · R04-004） |
| [r04-avr-other-periph-005.md](./r04-avr-other-periph-005.md) | 外设/寄存器 | avr-other | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | 其他 AVR 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（ATmega128A · R04-005） |
| [r04-avr-other-periph-006.md](./r04-avr-other-periph-006.md) | 外设/寄存器 | avr-other | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | 其他 AVR 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（ATtiny412 · R04-006） |
| [r04-avr-other-periph-007.md](./r04-avr-other-periph-007.md) | 外设/寄存器 | avr-other | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | 其他 AVR 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（ATmega168PA · R04-007） |
| [r04-avr-other-periph-008.md](./r04-avr-other-periph-008.md) | 外设/寄存器 | avr-other | ADC/模拟采样：ADC 多通道扫描与 DMA（寄存器与配置） | 其他 AVR 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（ATmega1284P · R04-008） |
| [r04-avr-other-periph-009.md](./r04-avr-other-periph-009.md) | 外设/寄存器 | avr-other | ADC/模拟采样：ADC 校准与线性化（寄存器与配置） | 其他 AVR 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（ATmega4809（megaAVR 0-series） · R04-009） |
| [r04-avr-other-periph-010.md](./r04-avr-other-periph-010.md) | 外设/寄存器 | avr-other | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | 其他 AVR 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（AT90USB1286 · R04-010） |
| [r04-avr-other-periph-011.md](./r04-avr-other-periph-011.md) | 外设/寄存器 | avr-other | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | 其他 AVR 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ATmega128A · R04-011） |
| [r04-avr-other-periph-012.md](./r04-avr-other-periph-012.md) | 外设/寄存器 | avr-other | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | 其他 AVR 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（ATtiny412 · R04-012） |
| [r04-avr-other-wiring-001.md](./r04-avr-other-wiring-001.md) | 模块接线 | avr-other | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | 其他 AVR 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ATmega168PA · R04-001） |
| [r04-avr-other-wiring-002.md](./r04-avr-other-wiring-002.md) | 模块接线 | avr-other | 电池/充电管理：电池电压采样与分压（接线与保护） | 其他 AVR 模块接线速查表：电池电压采样与分压（接线与保护）（ATmega1284P · R04-002） |
| [r04-avr-other-wiring-003.md](./r04-avr-other-wiring-003.md) | 模块接线 | avr-other | 电池/充电管理：充电芯片使能与状态（接线与保护） | 其他 AVR 模块接线速查表：充电芯片使能与状态（接线与保护）（ATmega4809（megaAVR 0-series） · R04-003） |
| [r04-avr-other-wiring-004.md](./r04-avr-other-wiring-004.md) | 模块接线 | avr-other | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | 其他 AVR 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（AT90USB1286 · R04-004） |
| [r04-avr-other-wiring-005.md](./r04-avr-other-wiring-005.md) | 模块接线 | avr-other | 电池/充电管理：NTC 温度采样（接线与保护） | 其他 AVR 模块接线速查表：NTC 温度采样（接线与保护）（ATmega128A · R04-005） |
| [r04-avr-other-wiring-006.md](./r04-avr-other-wiring-006.md) | 模块接线 | avr-other | 电池/充电管理：欠压与过流保护（接线与保护） | 其他 AVR 模块接线速查表：欠压与过流保护（接线与保护）（ATtiny412 · R04-006） |
| [r04-avr-other-wiring-007.md](./r04-avr-other-wiring-007.md) | 模块接线 | avr-other | 电池/充电管理：电池保护板与均衡（接线与保护） | 其他 AVR 模块接线速查表：电池保护板与均衡（接线与保护）（ATmega168PA · R04-007） |
| [r04-avr-other-toolchain-001.md](./r04-avr-other-toolchain-001.md) | 工具链命令 | avr-other | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | 其他 AVR 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（ATmega168PA · R04-001） |
| [r04-avr-other-toolchain-002.md](./r04-avr-other-toolchain-002.md) | 工具链命令 | avr-other | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | 其他 AVR 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ATmega1284P · R04-002） |
| [r04-avr-other-toolchain-003.md](./r04-avr-other-toolchain-003.md) | 工具链命令 | avr-other | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | 其他 AVR 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（ATmega4809（megaAVR 0-series） · R04-003） |
| [r04-avr-other-toolchain-004.md](./r04-avr-other-toolchain-004.md) | 工具链命令 | avr-other | 电源/低功耗：主电源输入与稳压（命令与验证） | 其他 AVR 工具链命令速查表：主电源输入与稳压（命令与验证）（AT90USB1286 · R04-004） |
| [r04-avr-other-toolchain-005.md](./r04-avr-other-toolchain-005.md) | 工具链命令 | avr-other | 电源/低功耗：电源去耦与地回流（命令与验证） | 其他 AVR 工具链命令速查表：电源去耦与地回流（命令与验证）（ATmega128A · R04-005） |
| [r04-avr-other-toolchain-006.md](./r04-avr-other-toolchain-006.md) | 工具链命令 | avr-other | 电源/低功耗：复位与上电时序（命令与验证） | 其他 AVR 工具链命令速查表：复位与上电时序（命令与验证）（ATtiny412 · R04-006） |
| [r04-avr-other-toolchain-007.md](./r04-avr-other-toolchain-007.md) | 工具链命令 | avr-other | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | 其他 AVR 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（ATmega168PA · R04-007） |
| [r04-avr-other-toolchain-008.md](./r04-avr-other-toolchain-008.md) | 工具链命令 | avr-other | 电源/低功耗：低功耗模式与唤醒（命令与验证） | 其他 AVR 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ATmega1284P · R04-008） |
| [r04-avr-other-toolchain-009.md](./r04-avr-other-toolchain-009.md) | 工具链命令 | avr-other | 电源/低功耗：核心电压与电源域（命令与验证） | 其他 AVR 工具链命令速查表：核心电压与电源域（命令与验证）（ATmega4809（megaAVR 0-series） · R04-009） |
| [r04-avr-other-error-001.md](./r04-avr-other-error-001.md) | 错误码 | avr-other | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | 其他 AVR 错误码速查表：ADC 校准与线性化（定位与恢复）（ATmega168PA · R04-001） |
| [r04-avr-other-error-002.md](./r04-avr-other-error-002.md) | 错误码 | avr-other | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | 其他 AVR 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（ATmega1284P · R04-002） |
| [r04-avr-other-error-003.md](./r04-avr-other-error-003.md) | 错误码 | avr-other | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | 其他 AVR 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（ATmega4809（megaAVR 0-series） · R04-003） |
| [r04-avr-other-error-004.md](./r04-avr-other-error-004.md) | 错误码 | avr-other | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | 其他 AVR 错误码速查表：PWM 定时器与输出通道（定位与恢复）（AT90USB1286 · R04-004） |
| [r04-avr-other-error-005.md](./r04-avr-other-error-005.md) | 错误码 | avr-other | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | 其他 AVR 错误码速查表：PWM 频率与占空比计算（定位与恢复）（ATmega128A · R04-005） |
| [r04-avr-other-error-006.md](./r04-avr-other-error-006.md) | 错误码 | avr-other | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | 其他 AVR 错误码速查表：PWM 互补输出与死区（定位与恢复）（ATtiny412 · R04-006） |
| [r04-avr-other-api-001.md](./r04-avr-other-api-001.md) | API 对照 | avr-other | 电源/低功耗：复位与上电时序（API 与寄存器） | 其他 AVR API 对照速查表：复位与上电时序（API 与寄存器）（ATmega168PA · R04-001） |
| [r04-avr-other-api-002.md](./r04-avr-other-api-002.md) | API 对照 | avr-other | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 其他 AVR API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（ATmega1284P · R04-002） |
| [r04-avr-other-api-003.md](./r04-avr-other-api-003.md) | API 对照 | avr-other | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | 其他 AVR API 对照速查表：低功耗模式与唤醒（API 与寄存器）（ATmega4809（megaAVR 0-series） · R04-003） |
| [r04-avr-other-api-004.md](./r04-avr-other-api-004.md) | API 对照 | avr-other | 电源/低功耗：核心电压与电源域（API 与寄存器） | 其他 AVR API 对照速查表：核心电压与电源域（API 与寄存器）（AT90USB1286 · R04-004） |
| [r04-avr-other-api-005.md](./r04-avr-other-api-005.md) | API 对照 | avr-other | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | 其他 AVR API 对照速查表：电流采样与功耗测量（API 与寄存器）（ATmega128A · R04-005） |
| [r04-avr-other-api-006.md](./r04-avr-other-api-006.md) | API 对照 | avr-other | 电源/低功耗：保险丝与反接保护（API 与寄存器） | 其他 AVR API 对照速查表：保险丝与反接保护（API 与寄存器）（ATtiny412 · R04-006） |
| [r04-avr-other-porting-001.md](./r04-avr-other-porting-001.md) | 移植/验证 | avr-other | 电池/充电管理：电池电压采样与分压（迁移与回归） | 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——电池电压采样与分压（迁移与回归）（ESP32-S3 → 其他 AVR · R04-001） |
| [r04-avr-other-porting-002.md](./r04-avr-other-porting-002.md) | 移植/验证 | avr-other | 电池/充电管理：充电芯片使能与状态（迁移与回归） | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——充电芯片使能与状态（迁移与回归）（ATmega328P → 其他 AVR · R04-002） |
| [r04-avr-other-porting-003.md](./r04-avr-other-porting-003.md) | 移植/验证 | avr-other | 电池/充电管理：电量计 I2C 与电压读取（迁移与回归） | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——电量计 I2C 与电压读取（迁移与回归）（ATmega328P → 其他 AVR · R04-003） |
| [r04-avr-other-porting-004.md](./r04-avr-other-porting-004.md) | 移植/验证 | avr-other | 电池/充电管理：NTC 温度采样（迁移与回归） | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——NTC 温度采样（迁移与回归）（ATmega328P → 其他 AVR · R04-004） |
| [r04-avr-other-porting-005.md](./r04-avr-other-porting-005.md) | 移植/验证 | avr-other | 电池/充电管理：欠压与过流保护（迁移与回归） | 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——欠压与过流保护（迁移与回归）（ATmega32U4 → 其他 AVR · R04-005） |
| [r04-avr-other-porting-006.md](./r04-avr-other-porting-006.md) | 移植/验证 | avr-other | 电池/充电管理：电池保护板与均衡（迁移与回归） | 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——电池保护板与均衡（迁移与回归）（ATmega2560 → 其他 AVR · R04-006） |
| [r04-avr-toolchain-pinout-001.md](./r04-avr-toolchain-pinout-001.md) | 引脚映射 | avr-toolchain | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（avr-gcc 14.2 + avrdude 8.1 · R04-001） |
| [r04-avr-toolchain-pinout-002.md](./r04-avr-toolchain-pinout-002.md) | 引脚映射 | avr-toolchain | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（Arduino CLI 1.2.x · R04-002） |
| [r04-avr-toolchain-pinout-003.md](./r04-avr-toolchain-pinout-003.md) | 引脚映射 | avr-toolchain | 电机/执行器：步进电机脉冲与方向（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（PlatformIO 6.x · R04-003） |
| [r04-avr-toolchain-pinout-004.md](./r04-avr-toolchain-pinout-004.md) | 引脚映射 | avr-toolchain | 电机/执行器：编码器 A/B 相输入（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（USBasp / Arduino as ISP · R04-004） |
| [r04-avr-toolchain-pinout-005.md](./r04-avr-toolchain-pinout-005.md) | 引脚映射 | avr-toolchain | 电机/执行器：电机电流采样（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：电机电流采样（引脚与电气）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R04-005） |
| [r04-avr-toolchain-pinout-006.md](./r04-avr-toolchain-pinout-006.md) | 引脚映射 | avr-toolchain | 电机/执行器：限位开关与急停输入（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：限位开关与急停输入（引脚与电气）（avr-gcc 14.2 + avrdude 8.1 · R04-006） |
| [r04-avr-toolchain-pinout-007.md](./r04-avr-toolchain-pinout-007.md) | 引脚映射 | avr-toolchain | 电机/执行器：舵机供电与 PWM（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：舵机供电与 PWM（引脚与电气）（Arduino CLI 1.2.x · R04-007） |
| [r04-avr-toolchain-pinout-008.md](./r04-avr-toolchain-pinout-008.md) | 引脚映射 | avr-toolchain | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（PlatformIO 6.x · R04-008） |
| [r04-avr-toolchain-pinout-009.md](./r04-avr-toolchain-pinout-009.md) | 引脚映射 | avr-toolchain | 电池/充电管理：电池电压采样与分压（引脚与电气） | AVR 工具链/熔丝/ISP 引脚映射速查表：电池电压采样与分压（引脚与电气）（USBasp / Arduino as ISP · R04-009） |
| [r04-avr-toolchain-periph-001.md](./r04-avr-toolchain-periph-001.md) | 外设/寄存器 | avr-toolchain | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（avr-gcc 14.2 + avrdude 8.1 · R04-001） |
| [r04-avr-toolchain-periph-002.md](./r04-avr-toolchain-periph-002.md) | 外设/寄存器 | avr-toolchain | 电源/低功耗：核心电压与电源域（寄存器与配置） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（Arduino CLI 1.2.x · R04-002） |
| [r04-avr-toolchain-periph-003.md](./r04-avr-toolchain-periph-003.md) | 外设/寄存器 | avr-toolchain | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（PlatformIO 6.x · R04-003） |
| [r04-avr-toolchain-periph-004.md](./r04-avr-toolchain-periph-004.md) | 外设/寄存器 | avr-toolchain | 电源/低功耗：保险丝与反接保护（寄存器与配置） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（USBasp / Arduino as ISP · R04-004） |
| [r04-avr-toolchain-periph-005.md](./r04-avr-toolchain-periph-005.md) | 外设/寄存器 | avr-toolchain | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R04-005） |
| [r04-avr-toolchain-periph-006.md](./r04-avr-toolchain-periph-006.md) | 外设/寄存器 | avr-toolchain | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（avr-gcc 14.2 + avrdude 8.1 · R04-006） |
| [r04-avr-toolchain-periph-007.md](./r04-avr-toolchain-periph-007.md) | 外设/寄存器 | avr-toolchain | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（Arduino CLI 1.2.x · R04-007） |
| [r04-avr-toolchain-periph-008.md](./r04-avr-toolchain-periph-008.md) | 外设/寄存器 | avr-toolchain | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（PlatformIO 6.x · R04-008） |
| [r04-avr-toolchain-wiring-001.md](./r04-avr-toolchain-wiring-001.md) | 模块接线 | avr-toolchain | PWM/定时输出：PWM 输入捕获与编码器（接线与保护） | AVR 工具链/熔丝/ISP 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（avr-gcc 14.2 + avrdude 8.1 · R04-001） |
| [r04-avr-toolchain-wiring-002.md](./r04-avr-toolchain-wiring-002.md) | 模块接线 | avr-toolchain | PWM/定时输出：PWM 刹车与急停保护（接线与保护） | AVR 工具链/熔丝/ISP 模块接线速查表：PWM 刹车与急停保护（接线与保护）（Arduino CLI 1.2.x · R04-002） |
| [r04-avr-toolchain-wiring-003.md](./r04-avr-toolchain-wiring-003.md) | 模块接线 | avr-toolchain | PWM/定时输出：PWM 高频驱动与走线（接线与保护） | AVR 工具链/熔丝/ISP 模块接线速查表：PWM 高频驱动与走线（接线与保护）（PlatformIO 6.x · R04-003） |
| [r04-avr-toolchain-wiring-004.md](./r04-avr-toolchain-wiring-004.md) | 模块接线 | avr-toolchain | 电源/低功耗：主电源输入与稳压（接线与保护） | AVR 工具链/熔丝/ISP 模块接线速查表：主电源输入与稳压（接线与保护）（USBasp / Arduino as ISP · R04-004） |
| [r04-avr-toolchain-wiring-005.md](./r04-avr-toolchain-wiring-005.md) | 模块接线 | avr-toolchain | 电源/低功耗：电源去耦与地回流（接线与保护） | AVR 工具链/熔丝/ISP 模块接线速查表：电源去耦与地回流（接线与保护）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R04-005） |
| [r04-avr-toolchain-toolchain-001.md](./r04-avr-toolchain-toolchain-001.md) | 工具链命令 | avr-toolchain | PWM/定时输出：PWM 互补输出与死区（命令与验证） | AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 互补输出与死区（命令与验证）（avr-gcc 14.2 + avrdude 8.1 · R04-001） |
| [r04-avr-toolchain-toolchain-002.md](./r04-avr-toolchain-toolchain-002.md) | 工具链命令 | avr-toolchain | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Arduino CLI 1.2.x · R04-002） |
| [r04-avr-toolchain-toolchain-003.md](./r04-avr-toolchain-toolchain-003.md) | 工具链命令 | avr-toolchain | PWM/定时输出：PWM 调光与限流（命令与验证） | AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 调光与限流（命令与验证）（PlatformIO 6.x · R04-003） |
| [r04-avr-toolchain-toolchain-004.md](./r04-avr-toolchain-toolchain-004.md) | 工具链命令 | avr-toolchain | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（USBasp / Arduino as ISP · R04-004） |
| [r04-avr-toolchain-toolchain-005.md](./r04-avr-toolchain-toolchain-005.md) | 工具链命令 | avr-toolchain | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R04-005） |
| [r04-avr-toolchain-toolchain-006.md](./r04-avr-toolchain-toolchain-006.md) | 工具链命令 | avr-toolchain | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（avr-gcc 14.2 + avrdude 8.1 · R04-006） |
| [r04-avr-toolchain-error-001.md](./r04-avr-toolchain-error-001.md) | 错误码 | avr-toolchain | 电源/低功耗：复位与上电时序（定位与恢复） | AVR 工具链/熔丝/ISP 错误码速查表：复位与上电时序（定位与恢复）（avr-gcc 14.2 + avrdude 8.1 · R04-001） |
| [r04-avr-toolchain-error-002.md](./r04-avr-toolchain-error-002.md) | 错误码 | avr-toolchain | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | AVR 工具链/熔丝/ISP 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（Arduino CLI 1.2.x · R04-002） |
| [r04-avr-toolchain-error-003.md](./r04-avr-toolchain-error-003.md) | 错误码 | avr-toolchain | 电源/低功耗：低功耗模式与唤醒（定位与恢复） | AVR 工具链/熔丝/ISP 错误码速查表：低功耗模式与唤醒（定位与恢复）（PlatformIO 6.x · R04-003） |
| [r04-avr-toolchain-error-004.md](./r04-avr-toolchain-error-004.md) | 错误码 | avr-toolchain | 电源/低功耗：核心电压与电源域（定位与恢复） | AVR 工具链/熔丝/ISP 错误码速查表：核心电压与电源域（定位与恢复）（USBasp / Arduino as ISP · R04-004） |
| [r04-avr-toolchain-api-001.md](./r04-avr-toolchain-api-001.md) | API 对照 | avr-toolchain | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | AVR 工具链/熔丝/ISP API 对照速查表：步进电机脉冲与方向（API 与寄存器）（avr-gcc 14.2 + avrdude 8.1 · R04-001） |
| [r04-avr-toolchain-api-002.md](./r04-avr-toolchain-api-002.md) | API 对照 | avr-toolchain | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | AVR 工具链/熔丝/ISP API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Arduino CLI 1.2.x · R04-002） |
| [r04-avr-toolchain-api-003.md](./r04-avr-toolchain-api-003.md) | API 对照 | avr-toolchain | 电机/执行器：电机电流采样（API 与寄存器） | AVR 工具链/熔丝/ISP API 对照速查表：电机电流采样（API 与寄存器）（PlatformIO 6.x · R04-003） |
| [r04-avr-toolchain-api-004.md](./r04-avr-toolchain-api-004.md) | API 对照 | avr-toolchain | 电机/执行器：限位开关与急停输入（API 与寄存器） | AVR 工具链/熔丝/ISP API 对照速查表：限位开关与急停输入（API 与寄存器）（USBasp / Arduino as ISP · R04-004） |
| [r04-avr-toolchain-porting-001.md](./r04-avr-toolchain-porting-001.md) | 移植/验证 | avr-toolchain | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——ADC 校准与线性化（迁移与回归）（STM32F1 → AVR 工具链/熔丝/ISP · R04-001） |
| [r04-avr-toolchain-porting-002.md](./r04-avr-toolchain-porting-002.md) | 移植/验证 | avr-toolchain | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——ADC 噪声滤波与平均值（迁移与回归）（ATtiny → AVR 工具链/熔丝/ISP · R04-002） |
| [r04-avr-toolchain-porting-003.md](./r04-avr-toolchain-porting-003.md) | 移植/验证 | avr-toolchain | ADC/模拟采样：ADC 过压保护与误差预算（迁移与回归） | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——ADC 过压保护与误差预算（迁移与回归）（ATtiny → AVR 工具链/熔丝/ISP · R04-003） |
| [r04-avr-toolchain-porting-004.md](./r04-avr-toolchain-porting-004.md) | 移植/验证 | avr-toolchain | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——PWM 定时器与输出通道（迁移与回归）（ATtiny → AVR 工具链/熔丝/ISP · R04-004） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 300 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 6 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 34 |
| BLE/蓝牙低功耗（`ble`） | 40 |
| 以太网/LwIP（`ethernet`） | 39 |
| Thread/Zigbee/802.15.4（`thread`） | 40 |
| LoRaWAN/Sub-GHz（`lorawan`） | 36 |
| MQTT/HTTP/应用协议（`mqtt`） | 38 |
| TLS/DTLS/安全连接（`tls`） | 37 |
| TCP/UDP/IP/网络调试（`network`） | 36 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| atmega328p | 70 | 引脚映射 17、外设/寄存器 14、模块接线 8、工具链命令 10、错误码 7、API 对照 7、移植/验证 7 |
| atmega2560 | 45 | 引脚映射 10、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 5、API 对照 5、移植/验证 4 |
| atmega32u4 | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |
| attiny | 45 | 引脚映射 11、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 4、API 对照 4、移植/验证 5 |
| avr-other | 60 | 引脚映射 14、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 6、API 对照 6、移植/验证 6 |
| avr-toolchain | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-atmega2560-pinout-001.md](./r05-atmega2560-pinout-001.md) | 引脚映射 | atmega2560 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | ATmega2560 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（Arduino Mega 2560 R3 · R05-001） |
| [r05-atmega2560-pinout-002.md](./r05-atmega2560-pinout-002.md) | 引脚映射 | atmega2560 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | ATmega2560 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（Arduino Mega 2560 Pro · R05-002） |
| [r05-atmega2560-pinout-003.md](./r05-atmega2560-pinout-003.md) | 引脚映射 | atmega2560 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | ATmega2560 引脚映射速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（ATmega2560-16AU（TQFP-100） · R05-003） |
| [r05-atmega2560-pinout-004.md](./r05-atmega2560-pinout-004.md) | 引脚映射 | atmega2560 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | ATmega2560 引脚映射速查表：外接模组 TLS 内存与证书槽位优化（ATmega2560-16CU · R05-004） |
| [r05-atmega2560-pinout-005.md](./r05-atmega2560-pinout-005.md) | 引脚映射 | atmega2560 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | ATmega2560 引脚映射速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（RAMPS 1.4 控制板 · R05-005） |
| [r05-atmega2560-pinout-006.md](./r05-atmega2560-pinout-006.md) | 引脚映射 | atmega2560 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | ATmega2560 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（Arduino Mega 2560 R3 · R05-006） |
| [r05-atmega2560-pinout-007.md](./r05-atmega2560-pinout-007.md) | 引脚映射 | atmega2560 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | ATmega2560 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（Arduino Mega 2560 Pro · R05-007） |
| [r05-atmega2560-pinout-008.md](./r05-atmega2560-pinout-008.md) | 引脚映射 | atmega2560 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | ATmega2560 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（ATmega2560-16AU（TQFP-100） · R05-008） |
| [r05-atmega2560-pinout-009.md](./r05-atmega2560-pinout-009.md) | 引脚映射 | atmega2560 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | ATmega2560 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（ATmega2560-16CU · R05-009） |
| [r05-atmega2560-pinout-010.md](./r05-atmega2560-pinout-010.md) | 引脚映射 | atmega2560 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | ATmega2560 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（RAMPS 1.4 控制板 · R05-010） |
| [r05-atmega2560-periph-001.md](./r05-atmega2560-periph-001.md) | 外设/寄存器 | atmega2560 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | ATmega2560 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（Arduino Mega 2560 Pro · R05-001） |
| [r05-atmega2560-periph-002.md](./r05-atmega2560-periph-002.md) | 外设/寄存器 | atmega2560 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | ATmega2560 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（ATmega2560-16AU（TQFP-100） · R05-002） |
| [r05-atmega2560-periph-003.md](./r05-atmega2560-periph-003.md) | 外设/寄存器 | atmega2560 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | ATmega2560 外设/寄存器速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（ATmega2560-16CU · R05-003） |
| [r05-atmega2560-periph-004.md](./r05-atmega2560-periph-004.md) | 外设/寄存器 | atmega2560 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | ATmega2560 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（RAMPS 1.4 控制板 · R05-004） |
| [r05-atmega2560-periph-005.md](./r05-atmega2560-periph-005.md) | 外设/寄存器 | atmega2560 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | ATmega2560 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（Arduino Mega 2560 R3 · R05-005） |
| [r05-atmega2560-periph-006.md](./r05-atmega2560-periph-006.md) | 外设/寄存器 | atmega2560 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | ATmega2560 外设/寄存器速查表：外接 AT 网关：MQTT 吞吐与内存预算（Arduino Mega 2560 Pro · R05-006） |
| [r05-atmega2560-periph-007.md](./r05-atmega2560-periph-007.md) | 外设/寄存器 | atmega2560 | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | ATmega2560 外设/寄存器速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（ATmega2560-16AU（TQFP-100） · R05-007） |
| [r05-atmega2560-periph-008.md](./r05-atmega2560-periph-008.md) | 外设/寄存器 | atmega2560 | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | ATmega2560 外设/寄存器速查表：外接 AT 网关：UDP 广播与单播（ATmega2560-16CU · R05-008） |
| [r05-atmega2560-periph-009.md](./r05-atmega2560-periph-009.md) | 外设/寄存器 | atmega2560 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | ATmega2560 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（RAMPS 1.4 控制板 · R05-009） |
| [r05-atmega2560-wiring-001.md](./r05-atmega2560-wiring-001.md) | 模块接线 | atmega2560 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | ATmega2560 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（ATmega2560-16AU（TQFP-100） · R05-001） |
| [r05-atmega2560-wiring-002.md](./r05-atmega2560-wiring-002.md) | 模块接线 | atmega2560 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | ATmega2560 模块接线速查表：外接 AT 网关：MQTT 客户端 ID 冲突（ATmega2560-16CU · R05-002） |
| [r05-atmega2560-wiring-003.md](./r05-atmega2560-wiring-003.md) | 模块接线 | atmega2560 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | ATmega2560 模块接线速查表：AT 模组 SSL 配置（AT+CIPSSL）（RAMPS 1.4 控制板 · R05-003） |
| [r05-atmega2560-wiring-004.md](./r05-atmega2560-wiring-004.md) | 模块接线 | atmega2560 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | ATmega2560 模块接线速查表：外接 AT 网关：路由与默认网关（Arduino Mega 2560 R3 · R05-004） |
| [r05-atmega2560-wiring-005.md](./r05-atmega2560-wiring-005.md) | 模块接线 | atmega2560 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | ATmega2560 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（Arduino Mega 2560 Pro · R05-005） |
| [r05-atmega2560-toolchain-001.md](./r05-atmega2560-toolchain-001.md) | 工具链命令 | atmega2560 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | ATmega2560 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（ATmega2560-16CU · R05-001） |
| [r05-atmega2560-toolchain-002.md](./r05-atmega2560-toolchain-002.md) | 工具链命令 | atmega2560 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | ATmega2560 工具链命令速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（RAMPS 1.4 控制板 · R05-002） |
| [r05-atmega2560-toolchain-003.md](./r05-atmega2560-toolchain-003.md) | 工具链命令 | atmega2560 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | ATmega2560 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（Arduino Mega 2560 R3 · R05-003） |
| [r05-atmega2560-toolchain-004.md](./r05-atmega2560-toolchain-004.md) | 工具链命令 | atmega2560 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | ATmega2560 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（Arduino Mega 2560 Pro · R05-004） |
| [r05-atmega2560-toolchain-005.md](./r05-atmega2560-toolchain-005.md) | 工具链命令 | atmega2560 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | ATmega2560 工具链命令速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（ATmega2560-16AU（TQFP-100） · R05-005） |
| [r05-atmega2560-toolchain-006.md](./r05-atmega2560-toolchain-006.md) | 工具链命令 | atmega2560 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | ATmega2560 工具链命令速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（ATmega2560-16CU · R05-006） |
| [r05-atmega2560-toolchain-007.md](./r05-atmega2560-toolchain-007.md) | 工具链命令 | atmega2560 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | ATmega2560 工具链命令速查表：外接 AT 网关：DHCP 客户端与租约（RAMPS 1.4 控制板 · R05-007） |
| [r05-atmega2560-error-001.md](./r05-atmega2560-error-001.md) | 错误码 | atmega2560 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | ATmega2560 错误码速查表：外接模组 TLS 内存与证书槽位优化（RAMPS 1.4 控制板 · R05-001） |
| [r05-atmega2560-error-002.md](./r05-atmega2560-error-002.md) | 错误码 | atmega2560 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | ATmega2560 错误码速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（Arduino Mega 2560 R3 · R05-002） |
| [r05-atmega2560-error-003.md](./r05-atmega2560-error-003.md) | 错误码 | atmega2560 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | ATmega2560 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（Arduino Mega 2560 Pro · R05-003） |
| [r05-atmega2560-error-004.md](./r05-atmega2560-error-004.md) | 错误码 | atmega2560 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | ATmega2560 错误码速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（ATmega2560-16AU（TQFP-100） · R05-004） |
| [r05-atmega2560-error-005.md](./r05-atmega2560-error-005.md) | 错误码 | atmega2560 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | ATmega2560 错误码速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（ATmega2560-16CU · R05-005） |
| [r05-atmega2560-api-001.md](./r05-atmega2560-api-001.md) | API 对照 | atmega2560 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | ATmega2560 API 对照速查表：AT 模组 SSL 配置（AT+CIPSSL）（Arduino Mega 2560 R3 · R05-001） |
| [r05-atmega2560-api-002.md](./r05-atmega2560-api-002.md) | API 对照 | atmega2560 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | ATmega2560 API 对照速查表：外接 AT 网关：路由与默认网关（Arduino Mega 2560 Pro · R05-002） |
| [r05-atmega2560-api-003.md](./r05-atmega2560-api-003.md) | API 对照 | atmega2560 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | ATmega2560 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（ATmega2560-16AU（TQFP-100） · R05-003） |
| [r05-atmega2560-api-004.md](./r05-atmega2560-api-004.md) | API 对照 | atmega2560 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | ATmega2560 API 对照速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（ATmega2560-16CU · R05-004） |
| [r05-atmega2560-api-005.md](./r05-atmega2560-api-005.md) | API 对照 | atmega2560 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | ATmega2560 API 对照速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（RAMPS 1.4 控制板 · R05-005） |
| [r05-atmega2560-porting-001.md](./r05-atmega2560-porting-001.md) | 移植/验证 | atmega2560 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | ATmega2560 移植/验证速查表：从 ESP32-S3 迁到 ATmega2560——外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（ESP32-S3 → ATmega2560 · R05-001） |
| [r05-atmega2560-porting-002.md](./r05-atmega2560-porting-002.md) | 移植/验证 | atmega2560 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（ATmega32U4 → ATmega2560 · R05-002） |
| [r05-atmega2560-porting-003.md](./r05-atmega2560-porting-003.md) | 移植/验证 | atmega2560 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——外接 AT 网关：MQTT PUBLISH QoS0/1/2（STM32F1 → ATmega2560 · R05-003） |
| [r05-atmega2560-porting-004.md](./r05-atmega2560-porting-004.md) | 移植/验证 | atmega2560 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——外接模组 CA 证书与时间校验（ATtiny → ATmega2560 · R05-004） |
| [r05-atmega328p-pinout-001.md](./r05-atmega328p-pinout-001.md) | 引脚映射 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | ATmega328P 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（Arduino Uno R3 · R05-001） |
| [r05-atmega328p-pinout-002.md](./r05-atmega328p-pinout-002.md) | 引脚映射 | atmega328p | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | ATmega328P 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（Arduino Nano V3 · R05-002） |
| [r05-atmega328p-pinout-003.md](./r05-atmega328p-pinout-003.md) | 引脚映射 | atmega328p | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | ATmega328P 引脚映射速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（ATmega328P-PU（DIP-28） · R05-003） |
| [r05-atmega328p-pinout-004.md](./r05-atmega328p-pinout-004.md) | 引脚映射 | atmega328p | TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存 | ATmega328P 引脚映射速查表：外接模组 TLS 会话槽位与内存（ATmega328P-AU（TQFP-32） · R05-004） |
| [r05-atmega328p-pinout-005.md](./r05-atmega328p-pinout-005.md) | 引脚映射 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | ATmega328P 引脚映射速查表：外接 AT 网关：TCP Keepalive 与重连（Pro Mini 3.3V/5V · R05-005） |
| [r05-atmega328p-pinout-006.md](./r05-atmega328p-pinout-006.md) | 引脚映射 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | ATmega328P 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（Arduino Uno R3 · R05-006） |
| [r05-atmega328p-pinout-007.md](./r05-atmega328p-pinout-007.md) | 引脚映射 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | ATmega328P 引脚映射速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（Arduino Nano V3 · R05-007） |
| [r05-atmega328p-pinout-008.md](./r05-atmega328p-pinout-008.md) | 引脚映射 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | ATmega328P 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（ATmega328P-PU（DIP-28） · R05-008） |
| [r05-atmega328p-pinout-009.md](./r05-atmega328p-pinout-009.md) | 引脚映射 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | ATmega328P 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（ATmega328P-AU（TQFP-32） · R05-009） |
| [r05-atmega328p-pinout-010.md](./r05-atmega328p-pinout-010.md) | 引脚映射 | atmega328p | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | ATmega328P 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（Pro Mini 3.3V/5V · R05-010） |
| [r05-atmega328p-pinout-011.md](./r05-atmega328p-pinout-011.md) | 引脚映射 | atmega328p | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | ATmega328P 引脚映射速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（Arduino Uno R3 · R05-011） |
| [r05-atmega328p-pinout-012.md](./r05-atmega328p-pinout-012.md) | 引脚映射 | atmega328p | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | ATmega328P 引脚映射速查表：外接模组 TLS 内存与证书槽位优化（Arduino Nano V3 · R05-012） |
| [r05-atmega328p-pinout-013.md](./r05-atmega328p-pinout-013.md) | 引脚映射 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | ATmega328P 引脚映射速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（ATmega328P-PU（DIP-28） · R05-013） |
| [r05-atmega328p-pinout-014.md](./r05-atmega328p-pinout-014.md) | 引脚映射 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | ATmega328P 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（ATmega328P-AU（TQFP-32） · R05-014） |
| [r05-atmega328p-pinout-015.md](./r05-atmega328p-pinout-015.md) | 引脚映射 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | ATmega328P 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（Pro Mini 3.3V/5V · R05-015） |
| [r05-atmega328p-pinout-016.md](./r05-atmega328p-pinout-016.md) | 引脚映射 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | ATmega328P 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（Arduino Uno R3 · R05-016） |
| [r05-atmega328p-pinout-017.md](./r05-atmega328p-pinout-017.md) | 引脚映射 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | ATmega328P 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（Arduino Nano V3 · R05-017） |
| [r05-atmega328p-periph-001.md](./r05-atmega328p-periph-001.md) | 外设/寄存器 | atmega328p | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | ATmega328P 外设/寄存器速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（Arduino Nano V3 · R05-001） |
| [r05-atmega328p-periph-002.md](./r05-atmega328p-periph-002.md) | 外设/寄存器 | atmega328p | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | ATmega328P 外设/寄存器速查表：外接模组 CA 证书与时间校验（ATmega328P-PU（DIP-28） · R05-002） |
| [r05-atmega328p-periph-003.md](./r05-atmega328p-periph-003.md) | 外设/寄存器 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | ATmega328P 外设/寄存器速查表：外接 AT 网关：DNS 解析与缓存（ATmega328P-AU（TQFP-32） · R05-003） |
| [r05-atmega328p-periph-004.md](./r05-atmega328p-periph-004.md) | 外设/寄存器 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | ATmega328P 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（Pro Mini 3.3V/5V · R05-004） |
| [r05-atmega328p-periph-005.md](./r05-atmega328p-periph-005.md) | 外设/寄存器 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | ATmega328P 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（Arduino Uno R3 · R05-005） |
| [r05-atmega328p-periph-006.md](./r05-atmega328p-periph-006.md) | 外设/寄存器 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | ATmega328P 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Arduino Nano V3 · R05-006） |
| [r05-atmega328p-periph-007.md](./r05-atmega328p-periph-007.md) | 外设/寄存器 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | ATmega328P 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（ATmega328P-PU（DIP-28） · R05-007） |
| [r05-atmega328p-periph-008.md](./r05-atmega328p-periph-008.md) | 外设/寄存器 | atmega328p | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | ATmega328P 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（ATmega328P-AU（TQFP-32） · R05-008） |
| [r05-atmega328p-periph-009.md](./r05-atmega328p-periph-009.md) | 外设/寄存器 | atmega328p | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | ATmega328P 外设/寄存器速查表：外接 AT 网关：CoAP 请求/响应与 Observe（Pro Mini 3.3V/5V · R05-009） |
| [r05-atmega328p-periph-010.md](./r05-atmega328p-periph-010.md) | 外设/寄存器 | atmega328p | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | ATmega328P 外设/寄存器速查表：外接 AT 网关：MQTT over TLS 端口 8883（Arduino Uno R3 · R05-010） |
| [r05-atmega328p-periph-011.md](./r05-atmega328p-periph-011.md) | 外设/寄存器 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | ATmega328P 外设/寄存器速查表：外接 AT 网关：防火墙 nftables/iptables（Arduino Nano V3 · R05-011） |
| [r05-atmega328p-periph-012.md](./r05-atmega328p-periph-012.md) | 外设/寄存器 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | ATmega328P 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（ATmega328P-PU（DIP-28） · R05-012） |
| [r05-atmega328p-periph-013.md](./r05-atmega328p-periph-013.md) | 外设/寄存器 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | ATmega328P 外设/寄存器速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（ATmega328P-AU（TQFP-32） · R05-013） |
| [r05-atmega328p-periph-014.md](./r05-atmega328p-periph-014.md) | 外设/寄存器 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | ATmega328P 外设/寄存器速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（Pro Mini 3.3V/5V · R05-014） |
| [r05-atmega328p-wiring-001.md](./r05-atmega328p-wiring-001.md) | 模块接线 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | ATmega328P 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（ATmega328P-PU（DIP-28） · R05-001） |
| [r05-atmega328p-wiring-002.md](./r05-atmega328p-wiring-002.md) | 模块接线 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | ATmega328P 模块接线速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（ATmega328P-AU（TQFP-32） · R05-002） |
| [r05-atmega328p-wiring-003.md](./r05-atmega328p-wiring-003.md) | 模块接线 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | ATmega328P 模块接线速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（Pro Mini 3.3V/5V · R05-003） |
| [r05-atmega328p-wiring-004.md](./r05-atmega328p-wiring-004.md) | 模块接线 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | ATmega328P 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（Arduino Uno R3 · R05-004） |
| [r05-atmega328p-wiring-005.md](./r05-atmega328p-wiring-005.md) | 模块接线 | atmega328p | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | ATmega328P 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（Arduino Nano V3 · R05-005） |
| [r05-atmega328p-wiring-006.md](./r05-atmega328p-wiring-006.md) | 模块接线 | atmega328p | MQTT/HTTP/应用协议：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符 | ATmega328P 模块接线速查表：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符（ATmega328P-PU（DIP-28） · R05-006） |
| [r05-atmega328p-wiring-007.md](./r05-atmega328p-wiring-007.md) | 模块接线 | atmega328p | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | ATmega328P 模块接线速查表：外接模组 SNI 与主机名校验（ATmega328P-AU（TQFP-32） · R05-007） |
| [r05-atmega328p-wiring-008.md](./r05-atmega328p-wiring-008.md) | 模块接线 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | ATmega328P 模块接线速查表：外接 AT 网关：ICMP ping 与连通性（Pro Mini 3.3V/5V · R05-008） |
| [r05-atmega328p-toolchain-001.md](./r05-atmega328p-toolchain-001.md) | 工具链命令 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | ATmega328P 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（ATmega328P-AU（TQFP-32） · R05-001） |
| [r05-atmega328p-toolchain-002.md](./r05-atmega328p-toolchain-002.md) | 工具链命令 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | ATmega328P 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（Pro Mini 3.3V/5V · R05-002） |
| [r05-atmega328p-toolchain-003.md](./r05-atmega328p-toolchain-003.md) | 工具链命令 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | ATmega328P 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（Arduino Uno R3 · R05-003） |
| [r05-atmega328p-toolchain-004.md](./r05-atmega328p-toolchain-004.md) | 工具链命令 | atmega328p | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | ATmega328P 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（Arduino Nano V3 · R05-004） |
| [r05-atmega328p-toolchain-005.md](./r05-atmega328p-toolchain-005.md) | 工具链命令 | atmega328p | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | ATmega328P 工具链命令速查表：外接 AT 网关：MQTT 断线重连与退避（ATmega328P-PU（DIP-28） · R05-005） |
| [r05-atmega328p-toolchain-006.md](./r05-atmega328p-toolchain-006.md) | 工具链命令 | atmega328p | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | ATmega328P 工具链命令速查表：外接 AT 网关：DTLS 与 UDP 安全（ATmega328P-AU（TQFP-32） · R05-006） |
| [r05-atmega328p-toolchain-007.md](./r05-atmega328p-toolchain-007.md) | 工具链命令 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | ATmega328P 工具链命令速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（Pro Mini 3.3V/5V · R05-007） |
| [r05-atmega328p-toolchain-008.md](./r05-atmega328p-toolchain-008.md) | 工具链命令 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | ATmega328P 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（Arduino Uno R3 · R05-008） |
| [r05-atmega328p-toolchain-009.md](./r05-atmega328p-toolchain-009.md) | 工具链命令 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | ATmega328P 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（Arduino Nano V3 · R05-009） |
| [r05-atmega328p-toolchain-010.md](./r05-atmega328p-toolchain-010.md) | 工具链命令 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | ATmega328P 工具链命令速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（ATmega328P-PU（DIP-28） · R05-010） |
| [r05-atmega328p-error-001.md](./r05-atmega328p-error-001.md) | 错误码 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | ATmega328P 错误码速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（Pro Mini 3.3V/5V · R05-001） |
| [r05-atmega328p-error-002.md](./r05-atmega328p-error-002.md) | 错误码 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | ATmega328P 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（Arduino Uno R3 · R05-002） |
| [r05-atmega328p-error-003.md](./r05-atmega328p-error-003.md) | 错误码 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | ATmega328P 错误码速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（Arduino Nano V3 · R05-003） |
| [r05-atmega328p-error-004.md](./r05-atmega328p-error-004.md) | 错误码 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | ATmega328P 错误码速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（ATmega328P-PU（DIP-28） · R05-004） |
| [r05-atmega328p-error-005.md](./r05-atmega328p-error-005.md) | 错误码 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | ATmega328P 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（ATmega328P-AU（TQFP-32） · R05-005） |
| [r05-atmega328p-error-006.md](./r05-atmega328p-error-006.md) | 错误码 | atmega328p | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | ATmega328P 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（Pro Mini 3.3V/5V · R05-006） |
| [r05-atmega328p-error-007.md](./r05-atmega328p-error-007.md) | 错误码 | atmega328p | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | ATmega328P 错误码速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（Arduino Uno R3 · R05-007） |
| [r05-atmega328p-api-001.md](./r05-atmega328p-api-001.md) | API 对照 | atmega328p | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | ATmega328P API 对照速查表：外接模组 TLS 内存与证书槽位优化（Arduino Uno R3 · R05-001） |
| [r05-atmega328p-api-002.md](./r05-atmega328p-api-002.md) | API 对照 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | ATmega328P API 对照速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（Arduino Nano V3 · R05-002） |
| [r05-atmega328p-api-003.md](./r05-atmega328p-api-003.md) | API 对照 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | ATmega328P API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（ATmega328P-PU（DIP-28） · R05-003） |
| [r05-atmega328p-api-004.md](./r05-atmega328p-api-004.md) | API 对照 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | ATmega328P API 对照速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（ATmega328P-AU（TQFP-32） · R05-004） |
| [r05-atmega328p-api-005.md](./r05-atmega328p-api-005.md) | API 对照 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | ATmega328P API 对照速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（Pro Mini 3.3V/5V · R05-005） |
| [r05-atmega328p-api-006.md](./r05-atmega328p-api-006.md) | API 对照 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | ATmega328P API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（Arduino Uno R3 · R05-006） |
| [r05-atmega328p-api-007.md](./r05-atmega328p-api-007.md) | API 对照 | atmega328p | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | ATmega328P API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（Arduino Nano V3 · R05-007） |
| [r05-atmega328p-porting-001.md](./r05-atmega328p-porting-001.md) | 移植/验证 | atmega328p | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 AT 网关：CoAP 请求/响应与 Observe（STM32F1 → ATmega328P · R05-001） |
| [r05-atmega328p-porting-002.md](./r05-atmega328p-porting-002.md) | 移植/验证 | atmega328p | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——外接 AT 网关：MQTT over TLS 端口 8883（ATtiny → ATmega328P · R05-002） |
| [r05-atmega328p-porting-003.md](./r05-atmega328p-porting-003.md) | 移植/验证 | atmega328p | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——外接 AT 网关：防火墙 nftables/iptables（其他 AVR → ATmega328P · R05-003） |
| [r05-atmega328p-porting-004.md](./r05-atmega328p-porting-004.md) | 移植/验证 | atmega328p | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（ATmega2560 → ATmega328P · R05-004） |
| [r05-atmega328p-porting-005.md](./r05-atmega328p-porting-005.md) | 移植/验证 | atmega328p | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P——外接 BLE 模组（UART AT）：模组多连接与串口复用（ATmega32U4 → ATmega328P · R05-005） |
| [r05-atmega328p-porting-006.md](./r05-atmega328p-porting-006.md) | 移植/验证 | atmega328p | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（STM32F1 → ATmega328P · R05-006） |
| [r05-atmega328p-porting-007.md](./r05-atmega328p-porting-007.md) | 移植/验证 | atmega328p | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P——外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（ATmega32U4 → ATmega328P · R05-007） |
| [r05-atmega32u4-pinout-001.md](./r05-atmega32u4-pinout-001.md) | 引脚映射 | atmega32u4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | ATmega32U4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（Arduino Leonardo · R05-001） |
| [r05-atmega32u4-pinout-002.md](./r05-atmega32u4-pinout-002.md) | 引脚映射 | atmega32u4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | ATmega32U4 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（Arduino Micro · R05-002） |
| [r05-atmega32u4-pinout-003.md](./r05-atmega32u4-pinout-003.md) | 引脚映射 | atmega32u4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | ATmega32U4 引脚映射速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（Pro Micro 5V/16MHz · R05-003） |
| [r05-atmega32u4-pinout-004.md](./r05-atmega32u4-pinout-004.md) | 引脚映射 | atmega32u4 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | ATmega32U4 引脚映射速查表：外接模组 TLS 内存与证书槽位优化（ATmega32U4-AU（TQFP-44） · R05-004） |
| [r05-atmega32u4-pinout-005.md](./r05-atmega32u4-pinout-005.md) | 引脚映射 | atmega32u4 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | ATmega32U4 引脚映射速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（ATmega32U4-MU（QFN-44） · R05-005） |
| [r05-atmega32u4-pinout-006.md](./r05-atmega32u4-pinout-006.md) | 引脚映射 | atmega32u4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | ATmega32U4 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（Arduino Leonardo · R05-006） |
| [r05-atmega32u4-pinout-007.md](./r05-atmega32u4-pinout-007.md) | 引脚映射 | atmega32u4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | ATmega32U4 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（Arduino Micro · R05-007） |
| [r05-atmega32u4-pinout-008.md](./r05-atmega32u4-pinout-008.md) | 引脚映射 | atmega32u4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | ATmega32U4 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（Pro Micro 5V/16MHz · R05-008） |
| [r05-atmega32u4-pinout-009.md](./r05-atmega32u4-pinout-009.md) | 引脚映射 | atmega32u4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | ATmega32U4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（ATmega32U4-AU（TQFP-44） · R05-009） |
| [r05-atmega32u4-periph-001.md](./r05-atmega32u4-periph-001.md) | 外设/寄存器 | atmega32u4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | ATmega32U4 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（Arduino Micro · R05-001） |
| [r05-atmega32u4-periph-002.md](./r05-atmega32u4-periph-002.md) | 外设/寄存器 | atmega32u4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | ATmega32U4 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（Pro Micro 5V/16MHz · R05-002） |
| [r05-atmega32u4-periph-003.md](./r05-atmega32u4-periph-003.md) | 外设/寄存器 | atmega32u4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | ATmega32U4 外设/寄存器速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（ATmega32U4-AU（TQFP-44） · R05-003） |
| [r05-atmega32u4-periph-004.md](./r05-atmega32u4-periph-004.md) | 外设/寄存器 | atmega32u4 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | ATmega32U4 外设/寄存器速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（ATmega32U4-MU（QFN-44） · R05-004） |
| [r05-atmega32u4-periph-005.md](./r05-atmega32u4-periph-005.md) | 外设/寄存器 | atmega32u4 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | ATmega32U4 外设/寄存器速查表：外接 AT 网关：DHCP 客户端与租约（Arduino Leonardo · R05-005） |
| [r05-atmega32u4-periph-006.md](./r05-atmega32u4-periph-006.md) | 外设/寄存器 | atmega32u4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | ATmega32U4 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（Arduino Micro · R05-006） |
| [r05-atmega32u4-periph-007.md](./r05-atmega32u4-periph-007.md) | 外设/寄存器 | atmega32u4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | ATmega32U4 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（Pro Micro 5V/16MHz · R05-007） |
| [r05-atmega32u4-periph-008.md](./r05-atmega32u4-periph-008.md) | 外设/寄存器 | atmega32u4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | ATmega32U4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（ATmega32U4-AU（TQFP-44） · R05-008） |
| [r05-atmega32u4-wiring-001.md](./r05-atmega32u4-wiring-001.md) | 模块接线 | atmega32u4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | ATmega32U4 模块接线速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain（Pro Micro 5V/16MHz · R05-001） |
| [r05-atmega32u4-wiring-002.md](./r05-atmega32u4-wiring-002.md) | 模块接线 | atmega32u4 | TLS/DTLS/安全连接：外接模组双向认证 mTLS 证书 | ATmega32U4 模块接线速查表：外接模组双向认证 mTLS 证书（ATmega32U4-AU（TQFP-44） · R05-002） |
| [r05-atmega32u4-wiring-003.md](./r05-atmega32u4-wiring-003.md) | 模块接线 | atmega32u4 | TCP/UDP/IP/网络调试：外接 AT 网关：Socket 非阻塞与超时 | ATmega32U4 模块接线速查表：外接 AT 网关：Socket 非阻塞与超时（ATmega32U4-MU（QFN-44） · R05-003） |
| [r05-atmega32u4-wiring-004.md](./r05-atmega32u4-wiring-004.md) | 模块接线 | atmega32u4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | ATmega32U4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（Arduino Leonardo · R05-004） |
| [r05-atmega32u4-wiring-005.md](./r05-atmega32u4-wiring-005.md) | 模块接线 | atmega32u4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | ATmega32U4 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（Arduino Micro · R05-005） |
| [r05-atmega32u4-toolchain-001.md](./r05-atmega32u4-toolchain-001.md) | 工具链命令 | atmega32u4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | ATmega32U4 工具链命令速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（ATmega32U4-AU（TQFP-44） · R05-001） |
| [r05-atmega32u4-toolchain-002.md](./r05-atmega32u4-toolchain-002.md) | 工具链命令 | atmega32u4 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | ATmega32U4 工具链命令速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（ATmega32U4-MU（QFN-44） · R05-002） |
| [r05-atmega32u4-toolchain-003.md](./r05-atmega32u4-toolchain-003.md) | 工具链命令 | atmega32u4 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | ATmega32U4 工具链命令速查表：外接 AT 网关：DHCP 客户端与租约（Arduino Leonardo · R05-003） |
| [r05-atmega32u4-toolchain-004.md](./r05-atmega32u4-toolchain-004.md) | 工具链命令 | atmega32u4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | ATmega32U4 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（Arduino Micro · R05-004） |
| [r05-atmega32u4-toolchain-005.md](./r05-atmega32u4-toolchain-005.md) | 工具链命令 | atmega32u4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | ATmega32U4 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（Pro Micro 5V/16MHz · R05-005） |
| [r05-atmega32u4-toolchain-006.md](./r05-atmega32u4-toolchain-006.md) | 工具链命令 | atmega32u4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | ATmega32U4 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（ATmega32U4-AU（TQFP-44） · R05-006） |
| [r05-atmega32u4-error-001.md](./r05-atmega32u4-error-001.md) | 错误码 | atmega32u4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | ATmega32U4 错误码速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（ATmega32U4-MU（QFN-44） · R05-001） |
| [r05-atmega32u4-error-002.md](./r05-atmega32u4-error-002.md) | 错误码 | atmega32u4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | ATmega32U4 错误码速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（Arduino Leonardo · R05-002） |
| [r05-atmega32u4-error-003.md](./r05-atmega32u4-error-003.md) | 错误码 | atmega32u4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | ATmega32U4 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（Arduino Micro · R05-003） |
| [r05-atmega32u4-error-004.md](./r05-atmega32u4-error-004.md) | 错误码 | atmega32u4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | ATmega32U4 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（Pro Micro 5V/16MHz · R05-004） |
| [r05-atmega32u4-api-001.md](./r05-atmega32u4-api-001.md) | API 对照 | atmega32u4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | ATmega32U4 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（Arduino Leonardo · R05-001） |
| [r05-atmega32u4-api-002.md](./r05-atmega32u4-api-002.md) | API 对照 | atmega32u4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | ATmega32U4 API 对照速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（Arduino Micro · R05-002） |
| [r05-atmega32u4-api-003.md](./r05-atmega32u4-api-003.md) | API 对照 | atmega32u4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | ATmega32U4 API 对照速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Pro Micro 5V/16MHz · R05-003） |
| [r05-atmega32u4-api-004.md](./r05-atmega32u4-api-004.md) | API 对照 | atmega32u4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | ATmega32U4 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（ATmega32U4-AU（TQFP-44） · R05-004） |
| [r05-atmega32u4-porting-001.md](./r05-atmega32u4-porting-001.md) | 移植/验证 | atmega32u4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | ATmega32U4 移植/验证速查表：从 ATtiny 迁到 ATmega32U4——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（ATtiny → ATmega32U4 · R05-001） |
| [r05-atmega32u4-porting-002.md](./r05-atmega32u4-porting-002.md) | 移植/验证 | atmega32u4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | ATmega32U4 移植/验证速查表：从 ATmega2560 迁到 ATmega32U4——外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（ATmega2560 → ATmega32U4 · R05-002） |
| [r05-atmega32u4-porting-003.md](./r05-atmega32u4-porting-003.md) | 移植/验证 | atmega32u4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ATmega328P → ATmega32U4 · R05-003） |
| [r05-atmega32u4-porting-004.md](./r05-atmega32u4-porting-004.md) | 移植/验证 | atmega32u4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STM32F1 → ATmega32U4 · R05-004） |
| [r05-attiny-pinout-001.md](./r05-attiny-pinout-001.md) | 引脚映射 | attiny | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 抓包（Wireshark/tshark） | ATtiny 引脚映射速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）（ATtiny85-20PU · R05-001） |
| [r05-attiny-pinout-002.md](./r05-attiny-pinout-002.md) | 引脚映射 | attiny | TLS/DTLS/安全连接：外接 AT 网关：安全启动与密钥存储 | ATtiny 引脚映射速查表：外接 AT 网关：安全启动与密钥存储（ATtiny84A · R05-002） |
| [r05-attiny-pinout-003.md](./r05-attiny-pinout-003.md) | 引脚映射 | attiny | TCP/UDP/IP/网络调试：外接 AT 网关：TCP 服务器与客户端 | ATtiny 引脚映射速查表：外接 AT 网关：TCP 服务器与客户端（ATtiny25/45/85 · R05-003） |
| [r05-attiny-pinout-004.md](./r05-attiny-pinout-004.md) | 引脚映射 | attiny | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持） | ATtiny 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持）（ATtiny1616（tinyAVR 1-series） · R05-004） |
| [r05-attiny-pinout-005.md](./r05-attiny-pinout-005.md) | 引脚映射 | attiny | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值 | ATtiny 引脚映射速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R05-005） |
| [r05-attiny-pinout-006.md](./r05-attiny-pinout-006.md) | 引脚映射 | attiny | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | ATtiny 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（ATtiny85-20PU · R05-006） |
| [r05-attiny-pinout-007.md](./r05-attiny-pinout-007.md) | 引脚映射 | attiny | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | ATtiny 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（ATtiny84A · R05-007） |
| [r05-attiny-pinout-008.md](./r05-attiny-pinout-008.md) | 引脚映射 | attiny | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | ATtiny 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（ATtiny25/45/85 · R05-008） |
| [r05-attiny-pinout-009.md](./r05-attiny-pinout-009.md) | 引脚映射 | attiny | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | ATtiny 引脚映射速查表：外接 AT 网关：MQTT over TLS 与 8883（ATtiny1616（tinyAVR 1-series） · R05-009） |
| [r05-attiny-pinout-010.md](./r05-attiny-pinout-010.md) | 引脚映射 | attiny | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | ATtiny 引脚映射速查表：外接模组加密能力与主控硬件加密（按型号）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R05-010） |
| [r05-attiny-pinout-011.md](./r05-attiny-pinout-011.md) | 引脚映射 | attiny | TCP/UDP/IP/网络调试：外接 AT 网关：网络抓包 tcpdump/Wireshark | ATtiny 引脚映射速查表：外接 AT 网关：网络抓包 tcpdump/Wireshark（ATtiny85-20PU · R05-011） |
| [r05-attiny-periph-001.md](./r05-attiny-periph-001.md) | 外设/寄存器 | attiny | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | ATtiny 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（ATtiny84A · R05-001） |
| [r05-attiny-periph-002.md](./r05-attiny-periph-002.md) | 外设/寄存器 | attiny | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | ATtiny 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ATtiny25/45/85 · R05-002） |
| [r05-attiny-periph-003.md](./r05-attiny-periph-003.md) | 外设/寄存器 | attiny | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | ATtiny 外设/寄存器速查表：外接 AT 网关：MQTT 断线重连与退避（ATtiny1616（tinyAVR 1-series） · R05-003） |
| [r05-attiny-periph-004.md](./r05-attiny-periph-004.md) | 外设/寄存器 | attiny | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | ATtiny 外设/寄存器速查表：外接 AT 网关：DTLS 与 UDP 安全（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R05-004） |
| [r05-attiny-periph-005.md](./r05-attiny-periph-005.md) | 外设/寄存器 | attiny | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | ATtiny 外设/寄存器速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（ATtiny85-20PU · R05-005） |
| [r05-attiny-periph-006.md](./r05-attiny-periph-006.md) | 外设/寄存器 | attiny | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | ATtiny 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（ATtiny84A · R05-006） |
| [r05-attiny-periph-007.md](./r05-attiny-periph-007.md) | 外设/寄存器 | attiny | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | ATtiny 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（ATtiny25/45/85 · R05-007） |
| [r05-attiny-periph-008.md](./r05-attiny-periph-008.md) | 外设/寄存器 | attiny | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | ATtiny 外设/寄存器速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（ATtiny1616（tinyAVR 1-series） · R05-008） |
| [r05-attiny-periph-009.md](./r05-attiny-periph-009.md) | 外设/寄存器 | attiny | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | ATtiny 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R05-009） |
| [r05-attiny-wiring-001.md](./r05-attiny-wiring-001.md) | 模块接线 | attiny | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | ATtiny 模块接线速查表：外接 AT 网关：MQTT 吞吐与内存预算（ATtiny25/45/85 · R05-001） |
| [r05-attiny-wiring-002.md](./r05-attiny-wiring-002.md) | 模块接线 | attiny | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | ATtiny 模块接线速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（ATtiny1616（tinyAVR 1-series） · R05-002） |
| [r05-attiny-wiring-003.md](./r05-attiny-wiring-003.md) | 模块接线 | attiny | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | ATtiny 模块接线速查表：外接 AT 网关：UDP 广播与单播（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R05-003） |
| [r05-attiny-wiring-004.md](./r05-attiny-wiring-004.md) | 模块接线 | attiny | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | ATtiny 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（ATtiny85-20PU · R05-004） |
| [r05-attiny-wiring-005.md](./r05-attiny-wiring-005.md) | 模块接线 | attiny | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | ATtiny 模块接线速查表：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（ATtiny84A · R05-005） |
| [r05-attiny-toolchain-001.md](./r05-attiny-toolchain-001.md) | 工具链命令 | attiny | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | ATtiny 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ATtiny1616（tinyAVR 1-series） · R05-001） |
| [r05-attiny-toolchain-002.md](./r05-attiny-toolchain-002.md) | 工具链命令 | attiny | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | ATtiny 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R05-002） |
| [r05-attiny-toolchain-003.md](./r05-attiny-toolchain-003.md) | 工具链命令 | attiny | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | ATtiny 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（ATtiny85-20PU · R05-003） |
| [r05-attiny-toolchain-004.md](./r05-attiny-toolchain-004.md) | 工具链命令 | attiny | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | ATtiny 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ATtiny84A · R05-004） |
| [r05-attiny-toolchain-005.md](./r05-attiny-toolchain-005.md) | 工具链命令 | attiny | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | ATtiny 工具链命令速查表：AT 模组 MQTT 指令（ATtiny25/45/85 · R05-005） |
| [r05-attiny-toolchain-006.md](./r05-attiny-toolchain-006.md) | 工具链命令 | attiny | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | ATtiny 工具链命令速查表：外接 AT 网关 TLS 抓包与日志（ATtiny1616（tinyAVR 1-series） · R05-006） |
| [r05-attiny-toolchain-007.md](./r05-attiny-toolchain-007.md) | 工具链命令 | attiny | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | ATtiny 工具链命令速查表：外接 AT 网关：网络命名空间/容器网络（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R05-007） |
| [r05-attiny-error-001.md](./r05-attiny-error-001.md) | 错误码 | attiny | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | ATtiny 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R05-001） |
| [r05-attiny-error-002.md](./r05-attiny-error-002.md) | 错误码 | attiny | MQTT/HTTP/应用协议：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符 | ATtiny 错误码速查表：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符（ATtiny85-20PU · R05-002） |
| [r05-attiny-error-003.md](./r05-attiny-error-003.md) | 错误码 | attiny | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | ATtiny 错误码速查表：外接模组 SNI 与主机名校验（ATtiny84A · R05-003） |
| [r05-attiny-error-004.md](./r05-attiny-error-004.md) | 错误码 | attiny | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | ATtiny 错误码速查表：外接 AT 网关：ICMP ping 与连通性（ATtiny25/45/85 · R05-004） |
| [r05-attiny-api-001.md](./r05-attiny-api-001.md) | API 对照 | attiny | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | ATtiny API 对照速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ATtiny85-20PU · R05-001） |
| [r05-attiny-api-002.md](./r05-attiny-api-002.md) | API 对照 | attiny | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | ATtiny API 对照速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ATtiny84A · R05-002） |
| [r05-attiny-api-003.md](./r05-attiny-api-003.md) | API 对照 | attiny | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | ATtiny API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（ATtiny25/45/85 · R05-003） |
| [r05-attiny-api-004.md](./r05-attiny-api-004.md) | API 对照 | attiny | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | ATtiny API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ATtiny1616（tinyAVR 1-series） · R05-004） |
| [r05-attiny-porting-001.md](./r05-attiny-porting-001.md) | 移植/验证 | attiny | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | ATtiny 移植/验证速查表：从 ESP32-S3 迁到 ATtiny——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（ESP32-S3 → ATtiny · R05-001） |
| [r05-attiny-porting-002.md](./r05-attiny-porting-002.md) | 移植/验证 | attiny | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | ATtiny 移植/验证速查表：从 ESP32-S3 迁到 ATtiny——外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（ESP32-S3 → ATtiny · R05-002） |
| [r05-attiny-porting-003.md](./r05-attiny-porting-003.md) | 移植/验证 | attiny | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | ATtiny 移植/验证速查表：从 其他 AVR 迁到 ATtiny——外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（其他 AVR → ATtiny · R05-003） |
| [r05-attiny-porting-004.md](./r05-attiny-porting-004.md) | 移植/验证 | attiny | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | ATtiny 移植/验证速查表：从 ESP32-S3 迁到 ATtiny——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（ESP32-S3 → ATtiny · R05-004） |
| [r05-attiny-porting-005.md](./r05-attiny-porting-005.md) | 移植/验证 | attiny | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ATmega328P → ATtiny · R05-005） |
| [r05-avr-other-pinout-001.md](./r05-avr-other-pinout-001.md) | 引脚映射 | avr-other | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | 其他 AVR 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（ATmega168PA · R05-001） |
| [r05-avr-other-pinout-002.md](./r05-avr-other-pinout-002.md) | 引脚映射 | avr-other | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | 其他 AVR 引脚映射速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（ATmega1284P · R05-002） |
| [r05-avr-other-pinout-003.md](./r05-avr-other-pinout-003.md) | 引脚映射 | avr-other | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | 其他 AVR 引脚映射速查表：外接 AT 网关：随机数熵源与 RNG（ATmega4809（megaAVR 0-series） · R05-003） |
| [r05-avr-other-pinout-004.md](./r05-avr-other-pinout-004.md) | 引脚映射 | avr-other | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | 其他 AVR 引脚映射速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（AT90USB1286 · R05-004） |
| [r05-avr-other-pinout-005.md](./r05-avr-other-pinout-005.md) | 引脚映射 | avr-other | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | 其他 AVR 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（ATmega128A · R05-005） |
| [r05-avr-other-pinout-006.md](./r05-avr-other-pinout-006.md) | 引脚映射 | avr-other | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | 其他 AVR 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（ATtiny412 · R05-006） |
| [r05-avr-other-pinout-007.md](./r05-avr-other-pinout-007.md) | 引脚映射 | avr-other | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | 其他 AVR 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ATmega168PA · R05-007） |
| [r05-avr-other-pinout-008.md](./r05-avr-other-pinout-008.md) | 引脚映射 | avr-other | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | 其他 AVR 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（ATmega1284P · R05-008） |
| [r05-avr-other-pinout-009.md](./r05-avr-other-pinout-009.md) | 引脚映射 | avr-other | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | 其他 AVR 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ATmega4809（megaAVR 0-series） · R05-009） |
| [r05-avr-other-pinout-010.md](./r05-avr-other-pinout-010.md) | 引脚映射 | avr-other | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | 其他 AVR 引脚映射速查表：外接 AT 网关：MQTT 断线重连与退避（AT90USB1286 · R05-010） |
| [r05-avr-other-pinout-011.md](./r05-avr-other-pinout-011.md) | 引脚映射 | avr-other | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | 其他 AVR 引脚映射速查表：外接 AT 网关：DTLS 与 UDP 安全（ATmega128A · R05-011） |
| [r05-avr-other-pinout-012.md](./r05-avr-other-pinout-012.md) | 引脚映射 | avr-other | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | 其他 AVR 引脚映射速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（ATtiny412 · R05-012） |
| [r05-avr-other-pinout-013.md](./r05-avr-other-pinout-013.md) | 引脚映射 | avr-other | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | 其他 AVR 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（ATmega168PA · R05-013） |
| [r05-avr-other-pinout-014.md](./r05-avr-other-pinout-014.md) | 引脚映射 | avr-other | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | 其他 AVR 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（ATmega1284P · R05-014） |
| [r05-avr-other-periph-001.md](./r05-avr-other-periph-001.md) | 外设/寄存器 | avr-other | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | 其他 AVR 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（ATmega1284P · R05-001） |
| [r05-avr-other-periph-002.md](./r05-avr-other-periph-002.md) | 外设/寄存器 | avr-other | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | 其他 AVR 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（ATmega4809（megaAVR 0-series） · R05-002） |
| [r05-avr-other-periph-003.md](./r05-avr-other-periph-003.md) | 外设/寄存器 | avr-other | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | 其他 AVR 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（AT90USB1286 · R05-003） |
| [r05-avr-other-periph-004.md](./r05-avr-other-periph-004.md) | 外设/寄存器 | avr-other | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | 其他 AVR 外设/寄存器速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（ATmega128A · R05-004） |
| [r05-avr-other-periph-005.md](./r05-avr-other-periph-005.md) | 外设/寄存器 | avr-other | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | 其他 AVR 外设/寄存器速查表：外接模组 TLS 内存与证书槽位优化（ATtiny412 · R05-005） |
| [r05-avr-other-periph-006.md](./r05-avr-other-periph-006.md) | 外设/寄存器 | avr-other | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | 其他 AVR 外设/寄存器速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（ATmega168PA · R05-006） |
| [r05-avr-other-periph-007.md](./r05-avr-other-periph-007.md) | 外设/寄存器 | avr-other | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | 其他 AVR 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（ATmega1284P · R05-007） |
| [r05-avr-other-periph-008.md](./r05-avr-other-periph-008.md) | 外设/寄存器 | avr-other | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | 其他 AVR 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（ATmega4809（megaAVR 0-series） · R05-008） |
| [r05-avr-other-periph-009.md](./r05-avr-other-periph-009.md) | 外设/寄存器 | avr-other | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | 其他 AVR 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（AT90USB1286 · R05-009） |
| [r05-avr-other-periph-010.md](./r05-avr-other-periph-010.md) | 外设/寄存器 | avr-other | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 其他 AVR 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（ATmega128A · R05-010） |
| [r05-avr-other-periph-011.md](./r05-avr-other-periph-011.md) | 外设/寄存器 | avr-other | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | 其他 AVR 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（ATtiny412 · R05-011） |
| [r05-avr-other-periph-012.md](./r05-avr-other-periph-012.md) | 外设/寄存器 | avr-other | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | 其他 AVR 外设/寄存器速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（ATmega168PA · R05-012） |
| [r05-avr-other-wiring-001.md](./r05-avr-other-wiring-001.md) | 模块接线 | avr-other | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | 其他 AVR 模块接线速查表：外接 AT 网关：NAT 与端口转发（ATmega4809（megaAVR 0-series） · R05-001） |
| [r05-avr-other-wiring-002.md](./r05-avr-other-wiring-002.md) | 模块接线 | avr-other | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | 其他 AVR 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（AT90USB1286 · R05-002） |
| [r05-avr-other-wiring-003.md](./r05-avr-other-wiring-003.md) | 模块接线 | avr-other | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | 其他 AVR 模块接线速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（ATmega128A · R05-003） |
| [r05-avr-other-wiring-004.md](./r05-avr-other-wiring-004.md) | 模块接线 | avr-other | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | 其他 AVR 模块接线速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（ATtiny412 · R05-004） |
| [r05-avr-other-wiring-005.md](./r05-avr-other-wiring-005.md) | 模块接线 | avr-other | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | 其他 AVR 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（ATmega168PA · R05-005） |
| [r05-avr-other-wiring-006.md](./r05-avr-other-wiring-006.md) | 模块接线 | avr-other | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | 其他 AVR 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（ATmega1284P · R05-006） |
| [r05-avr-other-wiring-007.md](./r05-avr-other-wiring-007.md) | 模块接线 | avr-other | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | 其他 AVR 模块接线速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（ATmega4809（megaAVR 0-series） · R05-007） |
| [r05-avr-other-toolchain-001.md](./r05-avr-other-toolchain-001.md) | 工具链命令 | avr-other | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | 其他 AVR 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（AT90USB1286 · R05-001） |
| [r05-avr-other-toolchain-002.md](./r05-avr-other-toolchain-002.md) | 工具链命令 | avr-other | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | 其他 AVR 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（ATmega128A · R05-002） |
| [r05-avr-other-toolchain-003.md](./r05-avr-other-toolchain-003.md) | 工具链命令 | avr-other | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | 其他 AVR 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（ATtiny412 · R05-003） |
| [r05-avr-other-toolchain-004.md](./r05-avr-other-toolchain-004.md) | 工具链命令 | avr-other | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | 其他 AVR 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（ATmega168PA · R05-004） |
| [r05-avr-other-toolchain-005.md](./r05-avr-other-toolchain-005.md) | 工具链命令 | avr-other | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | 其他 AVR 工具链命令速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（ATmega1284P · R05-005） |
| [r05-avr-other-toolchain-006.md](./r05-avr-other-toolchain-006.md) | 工具链命令 | avr-other | TLS/DTLS/安全连接：外接 AT 网关：X.509 证书解析与过期 | 其他 AVR 工具链命令速查表：外接 AT 网关：X.509 证书解析与过期（ATmega4809（megaAVR 0-series） · R05-006） |
| [r05-avr-other-toolchain-007.md](./r05-avr-other-toolchain-007.md) | 工具链命令 | avr-other | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | 其他 AVR 工具链命令速查表：外接 AT 网关：NAT 与端口转发（AT90USB1286 · R05-007） |
| [r05-avr-other-toolchain-008.md](./r05-avr-other-toolchain-008.md) | 工具链命令 | avr-other | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | 其他 AVR 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（ATmega128A · R05-008） |
| [r05-avr-other-toolchain-009.md](./r05-avr-other-toolchain-009.md) | 工具链命令 | avr-other | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | 其他 AVR 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（ATtiny412 · R05-009） |
| [r05-avr-other-error-001.md](./r05-avr-other-error-001.md) | 错误码 | avr-other | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | 其他 AVR 错误码速查表：外接 AT 网关：MQTT 客户端 ID 冲突（ATmega128A · R05-001） |
| [r05-avr-other-error-002.md](./r05-avr-other-error-002.md) | 错误码 | avr-other | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | 其他 AVR 错误码速查表：AT 模组 SSL 配置（AT+CIPSSL）（ATtiny412 · R05-002） |
| [r05-avr-other-error-003.md](./r05-avr-other-error-003.md) | 错误码 | avr-other | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | 其他 AVR 错误码速查表：外接 AT 网关：路由与默认网关（ATmega168PA · R05-003） |
| [r05-avr-other-error-004.md](./r05-avr-other-error-004.md) | 错误码 | avr-other | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | 其他 AVR 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（ATmega1284P · R05-004） |
| [r05-avr-other-error-005.md](./r05-avr-other-error-005.md) | 错误码 | avr-other | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | 其他 AVR 错误码速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（ATmega4809（megaAVR 0-series） · R05-005） |
| [r05-avr-other-error-006.md](./r05-avr-other-error-006.md) | 错误码 | avr-other | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | 其他 AVR 错误码速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（AT90USB1286 · R05-006） |
| [r05-avr-other-api-001.md](./r05-avr-other-api-001.md) | API 对照 | avr-other | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | 其他 AVR API 对照速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（ATtiny412 · R05-001） |
| [r05-avr-other-api-002.md](./r05-avr-other-api-002.md) | API 对照 | avr-other | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | 其他 AVR API 对照速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（ATmega168PA · R05-002） |
| [r05-avr-other-api-003.md](./r05-avr-other-api-003.md) | API 对照 | avr-other | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 其他 AVR API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（ATmega1284P · R05-003） |
| [r05-avr-other-api-004.md](./r05-avr-other-api-004.md) | API 对照 | avr-other | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | 其他 AVR API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（ATmega4809（megaAVR 0-series） · R05-004） |
| [r05-avr-other-api-005.md](./r05-avr-other-api-005.md) | API 对照 | avr-other | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | 其他 AVR API 对照速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（AT90USB1286 · R05-005） |
| [r05-avr-other-api-006.md](./r05-avr-other-api-006.md) | API 对照 | avr-other | TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存 | 其他 AVR API 对照速查表：外接模组 TLS 会话槽位与内存（ATmega128A · R05-006） |
| [r05-avr-other-porting-001.md](./r05-avr-other-porting-001.md) | 移植/验证 | avr-other | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ATmega2560 → 其他 AVR · R05-001） |
| [r05-avr-other-porting-002.md](./r05-avr-other-porting-002.md) | 移植/验证 | avr-other | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（ATtiny → 其他 AVR · R05-002） |
| [r05-avr-other-porting-003.md](./r05-avr-other-porting-003.md) | 移植/验证 | avr-other | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ATmega2560 → 其他 AVR · R05-003） |
| [r05-avr-other-porting-004.md](./r05-avr-other-porting-004.md) | 移植/验证 | avr-other | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——AT 模组 MQTT 指令（ESP32-S3 → 其他 AVR · R05-004） |
| [r05-avr-other-porting-005.md](./r05-avr-other-porting-005.md) | 移植/验证 | avr-other | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——外接 AT 网关 TLS 抓包与日志（ATmega32U4 → 其他 AVR · R05-005） |
| [r05-avr-other-porting-006.md](./r05-avr-other-porting-006.md) | 移植/验证 | avr-other | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——外接 AT 网关：网络命名空间/容器网络（ESP32-S3 → 其他 AVR · R05-006） |
| [r05-avr-toolchain-pinout-001.md](./r05-avr-toolchain-pinout-001.md) | 引脚映射 | avr-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | AVR 工具链/熔丝/ISP 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（avr-gcc 14.2 + avrdude 8.1 · R05-001） |
| [r05-avr-toolchain-pinout-002.md](./r05-avr-toolchain-pinout-002.md) | 引脚映射 | avr-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | AVR 工具链/熔丝/ISP 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（Arduino CLI 1.2.x · R05-002） |
| [r05-avr-toolchain-pinout-003.md](./r05-avr-toolchain-pinout-003.md) | 引脚映射 | avr-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | AVR 工具链/熔丝/ISP 引脚映射速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（PlatformIO 6.x · R05-003） |
| [r05-avr-toolchain-pinout-004.md](./r05-avr-toolchain-pinout-004.md) | 引脚映射 | avr-toolchain | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | AVR 工具链/熔丝/ISP 引脚映射速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（USBasp / Arduino as ISP · R05-004） |
| [r05-avr-toolchain-pinout-005.md](./r05-avr-toolchain-pinout-005.md) | 引脚映射 | avr-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | AVR 工具链/熔丝/ISP 引脚映射速查表：外接 AT 网关：DHCP 客户端与租约（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R05-005） |
| [r05-avr-toolchain-pinout-006.md](./r05-avr-toolchain-pinout-006.md) | 引脚映射 | avr-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | AVR 工具链/熔丝/ISP 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（avr-gcc 14.2 + avrdude 8.1 · R05-006） |
| [r05-avr-toolchain-pinout-007.md](./r05-avr-toolchain-pinout-007.md) | 引脚映射 | avr-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | AVR 工具链/熔丝/ISP 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（Arduino CLI 1.2.x · R05-007） |
| [r05-avr-toolchain-pinout-008.md](./r05-avr-toolchain-pinout-008.md) | 引脚映射 | avr-toolchain | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | AVR 工具链/熔丝/ISP 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（PlatformIO 6.x · R05-008） |
| [r05-avr-toolchain-pinout-009.md](./r05-avr-toolchain-pinout-009.md) | 引脚映射 | avr-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | AVR 工具链/熔丝/ISP 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（USBasp / Arduino as ISP · R05-009） |
| [r05-avr-toolchain-periph-001.md](./r05-avr-toolchain-periph-001.md) | 外设/寄存器 | avr-toolchain | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外接模组 TLS 内存与证书槽位优化（Arduino CLI 1.2.x · R05-001） |
| [r05-avr-toolchain-periph-002.md](./r05-avr-toolchain-periph-002.md) | 外设/寄存器 | avr-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（PlatformIO 6.x · R05-002） |
| [r05-avr-toolchain-periph-003.md](./r05-avr-toolchain-periph-003.md) | 外设/寄存器 | avr-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（USBasp / Arduino as ISP · R05-003） |
| [r05-avr-toolchain-periph-004.md](./r05-avr-toolchain-periph-004.md) | 外设/寄存器 | avr-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R05-004） |
| [r05-avr-toolchain-periph-005.md](./r05-avr-toolchain-periph-005.md) | 外设/寄存器 | avr-toolchain | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（avr-gcc 14.2 + avrdude 8.1 · R05-005） |
| [r05-avr-toolchain-periph-006.md](./r05-avr-toolchain-periph-006.md) | 外设/寄存器 | avr-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（Arduino CLI 1.2.x · R05-006） |
| [r05-avr-toolchain-periph-007.md](./r05-avr-toolchain-periph-007.md) | 外设/寄存器 | avr-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（PlatformIO 6.x · R05-007） |
| [r05-avr-toolchain-periph-008.md](./r05-avr-toolchain-periph-008.md) | 外设/寄存器 | avr-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（USBasp / Arduino as ISP · R05-008） |
| [r05-avr-toolchain-wiring-001.md](./r05-avr-toolchain-wiring-001.md) | 模块接线 | avr-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | AVR 工具链/熔丝/ISP 模块接线速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（PlatformIO 6.x · R05-001） |
| [r05-avr-toolchain-wiring-002.md](./r05-avr-toolchain-wiring-002.md) | 模块接线 | avr-toolchain | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | AVR 工具链/熔丝/ISP 模块接线速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（USBasp / Arduino as ISP · R05-002） |
| [r05-avr-toolchain-wiring-003.md](./r05-avr-toolchain-wiring-003.md) | 模块接线 | avr-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | AVR 工具链/熔丝/ISP 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R05-003） |
| [r05-avr-toolchain-wiring-004.md](./r05-avr-toolchain-wiring-004.md) | 模块接线 | avr-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | AVR 工具链/熔丝/ISP 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（avr-gcc 14.2 + avrdude 8.1 · R05-004） |
| [r05-avr-toolchain-wiring-005.md](./r05-avr-toolchain-wiring-005.md) | 模块接线 | avr-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | AVR 工具链/熔丝/ISP 模块接线速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（Arduino CLI 1.2.x · R05-005） |
| [r05-avr-toolchain-toolchain-001.md](./r05-avr-toolchain-toolchain-001.md) | 工具链命令 | avr-toolchain | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | AVR 工具链/熔丝/ISP 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（USBasp / Arduino as ISP · R05-001） |
| [r05-avr-toolchain-toolchain-002.md](./r05-avr-toolchain-toolchain-002.md) | 工具链命令 | avr-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | AVR 工具链/熔丝/ISP 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R05-002） |
| [r05-avr-toolchain-toolchain-003.md](./r05-avr-toolchain-toolchain-003.md) | 工具链命令 | avr-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | AVR 工具链/熔丝/ISP 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（avr-gcc 14.2 + avrdude 8.1 · R05-003） |
| [r05-avr-toolchain-toolchain-004.md](./r05-avr-toolchain-toolchain-004.md) | 工具链命令 | avr-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | AVR 工具链/熔丝/ISP 工具链命令速查表：外接 AT 网关：MQTT 断线重连与退避（Arduino CLI 1.2.x · R05-004） |
| [r05-avr-toolchain-toolchain-005.md](./r05-avr-toolchain-toolchain-005.md) | 工具链命令 | avr-toolchain | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | AVR 工具链/熔丝/ISP 工具链命令速查表：外接 AT 网关：DTLS 与 UDP 安全（PlatformIO 6.x · R05-005） |
| [r05-avr-toolchain-toolchain-006.md](./r05-avr-toolchain-toolchain-006.md) | 工具链命令 | avr-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | AVR 工具链/熔丝/ISP 工具链命令速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（USBasp / Arduino as ISP · R05-006） |
| [r05-avr-toolchain-error-001.md](./r05-avr-toolchain-error-001.md) | 错误码 | avr-toolchain | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | AVR 工具链/熔丝/ISP 错误码速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R05-001） |
| [r05-avr-toolchain-error-002.md](./r05-avr-toolchain-error-002.md) | 错误码 | avr-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | AVR 工具链/熔丝/ISP 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（avr-gcc 14.2 + avrdude 8.1 · R05-002） |
| [r05-avr-toolchain-error-003.md](./r05-avr-toolchain-error-003.md) | 错误码 | avr-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | AVR 工具链/熔丝/ISP 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（Arduino CLI 1.2.x · R05-003） |
| [r05-avr-toolchain-error-004.md](./r05-avr-toolchain-error-004.md) | 错误码 | avr-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | AVR 工具链/熔丝/ISP 错误码速查表：外接 AT 网关：MQTT 吞吐与内存预算（PlatformIO 6.x · R05-004） |
| [r05-avr-toolchain-api-001.md](./r05-avr-toolchain-api-001.md) | API 对照 | avr-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | AVR 工具链/熔丝/ISP API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（avr-gcc 14.2 + avrdude 8.1 · R05-001） |
| [r05-avr-toolchain-api-002.md](./r05-avr-toolchain-api-002.md) | API 对照 | avr-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | AVR 工具链/熔丝/ISP API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（Arduino CLI 1.2.x · R05-002） |
| [r05-avr-toolchain-api-003.md](./r05-avr-toolchain-api-003.md) | API 对照 | avr-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符 | AVR 工具链/熔丝/ISP API 对照速查表：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符（PlatformIO 6.x · R05-003） |
| [r05-avr-toolchain-api-004.md](./r05-avr-toolchain-api-004.md) | API 对照 | avr-toolchain | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | AVR 工具链/熔丝/ISP API 对照速查表：外接模组 SNI 与主机名校验（USBasp / Arduino as ISP · R05-004） |
| [r05-avr-toolchain-porting-001.md](./r05-avr-toolchain-porting-001.md) | 移植/验证 | avr-toolchain | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ESP32-S3 迁到 AVR 工具链/熔丝/ISP——外接模组加密能力与主控硬件加密（按型号）（ESP32-S3 → AVR 工具链/熔丝/ISP · R05-001） |
| [r05-avr-toolchain-porting-002.md](./r05-avr-toolchain-porting-002.md) | 移植/验证 | avr-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：网络抓包 tcpdump/Wireshark | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——外接 AT 网关：网络抓包 tcpdump/Wireshark（ATtiny → AVR 工具链/熔丝/ISP · R05-002） |
| [r05-avr-toolchain-porting-003.md](./r05-avr-toolchain-porting-003.md) | 移植/验证 | avr-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32F1 → AVR 工具链/熔丝/ISP · R05-003） |
| [r05-avr-toolchain-porting-004.md](./r05-avr-toolchain-porting-004.md) | 移植/验证 | avr-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组固件升级（按型号） | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega2560 迁到 AVR 工具链/熔丝/ISP——外接 BLE 模组（UART AT）：模组固件升级（按型号）（ATmega2560 → AVR 工具链/熔丝/ISP · R05-004） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 300 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 6 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 56 |
| 中断优先级与响应（`interrupt`） | 61 |
| 时钟树与定时源（`clock`） | 59 |
| 看门狗与复位安全（`watchdog`） | 63 |
| 调度与实时性（`scheduling`） | 61 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| atmega328p | 70 | 引脚映射 17、外设/寄存器 14、模块接线 8、工具链命令 10、错误码 7、API 对照 7、移植/验证 7 |
| atmega2560 | 45 | 引脚映射 10、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 5、API 对照 5、移植/验证 4 |
| atmega32u4 | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |
| attiny | 45 | 引脚映射 11、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 4、API 对照 4、移植/验证 5 |
| avr-other | 60 | 引脚映射 14、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 6、API 对照 6、移植/验证 6 |
| avr-toolchain | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-atmega2560-pinout-001.md](./r06-atmega2560-pinout-001.md) | 引脚映射 | atmega2560 | RTOS 内核与并发：任务栈大小与高水位线 | ATmega2560 引脚映射速查表：任务栈大小与高水位线（Arduino Mega 2560 R3 · R06-001） |
| [r06-atmega2560-pinout-002.md](./r06-atmega2560-pinout-002.md) | 引脚映射 | atmega2560 | 中断优先级与响应：中断嵌套与全局中断屏蔽 | ATmega2560 引脚映射速查表：中断嵌套与全局中断屏蔽（Arduino Mega 2560 Pro · R06-002） |
| [r06-atmega2560-pinout-003.md](./r06-atmega2560-pinout-003.md) | 引脚映射 | atmega2560 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | ATmega2560 引脚映射速查表：RTC 时钟源 LSE 与 LSI 校准（ATmega2560-16AU（TQFP-100） · R06-003） |
| [r06-atmega2560-pinout-004.md](./r06-atmega2560-pinout-004.md) | 引脚映射 | atmega2560 | 看门狗与复位安全：看门狗复位标志与原因 | ATmega2560 引脚映射速查表：看门狗复位标志与原因（ATmega2560-16CU · R06-004） |
| [r06-atmega2560-pinout-005.md](./r06-atmega2560-pinout-005.md) | 引脚映射 | atmega2560 | 调度与实时性：CPU 负载与空闲任务统计 | ATmega2560 引脚映射速查表：CPU 负载与空闲任务统计（RAMPS 1.4 控制板 · R06-005） |
| [r06-atmega2560-pinout-006.md](./r06-atmega2560-pinout-006.md) | 引脚映射 | atmega2560 | RTOS 内核与并发：事件组与多任务同步 | ATmega2560 引脚映射速查表：事件组与多任务同步（Arduino Mega 2560 R3 · R06-006） |
| [r06-atmega2560-pinout-007.md](./r06-atmega2560-pinout-007.md) | 引脚映射 | atmega2560 | 中断优先级与响应：定时器更新与比较中断 | ATmega2560 引脚映射速查表：定时器更新与比较中断（Arduino Mega 2560 Pro · R06-007） |
| [r06-atmega2560-pinout-008.md](./r06-atmega2560-pinout-008.md) | 引脚映射 | atmega2560 | 时钟树与定时源：看门狗独立时钟偏差 | ATmega2560 引脚映射速查表：看门狗独立时钟偏差（ATmega2560-16AU（TQFP-100） · R06-008） |
| [r06-atmega2560-pinout-009.md](./r06-atmega2560-pinout-009.md) | 引脚映射 | atmega2560 | 看门狗与复位安全：看门狗超时与低频时钟公差 | ATmega2560 引脚映射速查表：看门狗超时与低频时钟公差（ATmega2560-16CU · R06-009） |
| [r06-atmega2560-pinout-010.md](./r06-atmega2560-pinout-010.md) | 引脚映射 | atmega2560 | 调度与实时性：看门狗与调度健康监控 | ATmega2560 引脚映射速查表：看门狗与调度健康监控（RAMPS 1.4 控制板 · R06-010） |
| [r06-atmega2560-periph-001.md](./r06-atmega2560-periph-001.md) | 外设/寄存器 | atmega2560 | 中断优先级与响应：GPIO 中断去抖与清除 | ATmega2560 外设/寄存器速查表：GPIO 中断去抖与清除（Arduino Mega 2560 Pro · R06-001） |
| [r06-atmega2560-periph-002.md](./r06-atmega2560-periph-002.md) | 外设/寄存器 | atmega2560 | 时钟树与定时源：低功耗定时器/唤醒时钟 | ATmega2560 外设/寄存器速查表：低功耗定时器/唤醒时钟（ATmega2560-16AU（TQFP-100） · R06-002） |
| [r06-atmega2560-periph-003.md](./r06-atmega2560-periph-003.md) | 外设/寄存器 | atmega2560 | 看门狗与复位安全：外部看门狗监控芯片 | ATmega2560 外设/寄存器速查表：外部看门狗监控芯片（ATmega2560-16CU · R06-003） |
| [r06-atmega2560-periph-004.md](./r06-atmega2560-periph-004.md) | 外设/寄存器 | atmega2560 | 调度与实时性：事件驱动任务拆分 | ATmega2560 外设/寄存器速查表：事件驱动任务拆分（RAMPS 1.4 控制板 · R06-004） |
| [r06-atmega2560-periph-005.md](./r06-atmega2560-periph-005.md) | 外设/寄存器 | atmega2560 | RTOS 内核与并发：空闲任务与空闲钩子 | ATmega2560 外设/寄存器速查表：空闲任务与空闲钩子（Arduino Mega 2560 R3 · R06-005） |
| [r06-atmega2560-periph-006.md](./r06-atmega2560-periph-006.md) | 外设/寄存器 | atmega2560 | 中断优先级与响应：软件中断/标志与上下文切换 | ATmega2560 外设/寄存器速查表：软件中断/标志与上下文切换（Arduino Mega 2560 Pro · R06-006） |
| [r06-atmega2560-periph-007.md](./r06-atmega2560-periph-007.md) | 外设/寄存器 | atmega2560 | 时钟树与定时源：双核时钟域与门控 | ATmega2560 外设/寄存器速查表：双核时钟域与门控（ATmega2560-16AU（TQFP-100） · R06-007） |
| [r06-atmega2560-periph-008.md](./r06-atmega2560-periph-008.md) | 外设/寄存器 | atmega2560 | 看门狗与复位安全：看门狗状态查询与复位原因 | ATmega2560 外设/寄存器速查表：看门狗状态查询与复位原因（ATmega2560-16CU · R06-008） |
| [r06-atmega2560-periph-009.md](./r06-atmega2560-periph-009.md) | 外设/寄存器 | atmega2560 | 调度与实时性：中断屏蔽与任务隔离 | ATmega2560 外设/寄存器速查表：中断屏蔽与任务隔离（RAMPS 1.4 控制板 · R06-009） |
| [r06-atmega2560-wiring-001.md](./r06-atmega2560-wiring-001.md) | 模块接线 | atmega2560 | 看门狗与复位安全：硬件看门狗与喂狗 | ATmega2560 模块接线速查表：硬件看门狗与喂狗（ATmega2560-16AU（TQFP-100） · R06-001） |
| [r06-atmega2560-wiring-002.md](./r06-atmega2560-wiring-002.md) | 模块接线 | atmega2560 | 调度与实时性：固定优先级抢占与时间片 | ATmega2560 模块接线速查表：固定优先级抢占与时间片（ATmega2560-16CU · R06-002） |
| [r06-atmega2560-wiring-003.md](./r06-atmega2560-wiring-003.md) | 模块接线 | atmega2560 | RTOS 内核与并发：单核任务优先级与抢占配置 | ATmega2560 模块接线速查表：单核任务优先级与抢占配置（RAMPS 1.4 控制板 · R06-003） |
| [r06-atmega2560-wiring-004.md](./r06-atmega2560-wiring-004.md) | 模块接线 | atmega2560 | 中断优先级与响应：中断分发与优先级规划 | ATmega2560 模块接线速查表：中断分发与优先级规划（Arduino Mega 2560 R3 · R06-004） |
| [r06-atmega2560-wiring-005.md](./r06-atmega2560-wiring-005.md) | 模块接线 | atmega2560 | 时钟树与定时源：时钟分频与睡眠功耗权衡 | ATmega2560 模块接线速查表：时钟分频与睡眠功耗权衡（Arduino Mega 2560 Pro · R06-005） |
| [r06-atmega2560-toolchain-001.md](./r06-atmega2560-toolchain-001.md) | 工具链命令 | atmega2560 | 调度与实时性：上下文切换时间测量 | ATmega2560 工具链命令速查表：上下文切换时间测量（ATmega2560-16CU · R06-001） |
| [r06-atmega2560-toolchain-002.md](./r06-atmega2560-toolchain-002.md) | 工具链命令 | atmega2560 | RTOS 内核与并发：递归互斥量与临界区 | ATmega2560 工具链命令速查表：递归互斥量与临界区（RAMPS 1.4 控制板 · R06-002） |
| [r06-atmega2560-toolchain-003.md](./r06-atmega2560-toolchain-003.md) | 工具链命令 | atmega2560 | 中断优先级与响应：GPIO 中断去抖与清除 | ATmega2560 工具链命令速查表：GPIO 中断去抖与清除（Arduino Mega 2560 R3 · R06-003） |
| [r06-atmega2560-toolchain-004.md](./r06-atmega2560-toolchain-004.md) | 工具链命令 | atmega2560 | 时钟树与定时源：低功耗定时器/唤醒时钟 | ATmega2560 工具链命令速查表：低功耗定时器/唤醒时钟（Arduino Mega 2560 Pro · R06-004） |
| [r06-atmega2560-toolchain-005.md](./r06-atmega2560-toolchain-005.md) | 工具链命令 | atmega2560 | 看门狗与复位安全：外部看门狗监控芯片 | ATmega2560 工具链命令速查表：外部看门狗监控芯片（ATmega2560-16AU（TQFP-100） · R06-005） |
| [r06-atmega2560-toolchain-006.md](./r06-atmega2560-toolchain-006.md) | 工具链命令 | atmega2560 | 调度与实时性：事件驱动任务拆分 | ATmega2560 工具链命令速查表：事件驱动任务拆分（ATmega2560-16CU · R06-006） |
| [r06-atmega2560-toolchain-007.md](./r06-atmega2560-toolchain-007.md) | 工具链命令 | atmega2560 | RTOS 内核与并发：空闲任务与空闲钩子 | ATmega2560 工具链命令速查表：空闲任务与空闲钩子（RAMPS 1.4 控制板 · R06-007） |
| [r06-atmega2560-error-001.md](./r06-atmega2560-error-001.md) | 错误码 | atmega2560 | 中断优先级与响应：中断向量命名与启动文件 | ATmega2560 错误码速查表：中断向量命名与启动文件（RAMPS 1.4 控制板 · R06-001） |
| [r06-atmega2560-error-002.md](./r06-atmega2560-error-002.md) | 错误码 | atmega2560 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ATmega2560 错误码速查表：外部晶振与内部 RC 时钟切换（Arduino Mega 2560 R3 · R06-002） |
| [r06-atmega2560-error-003.md](./r06-atmega2560-error-003.md) | 错误码 | atmega2560 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ATmega2560 错误码速查表：窗口看门狗 WWDG 窗口（Arduino Mega 2560 Pro · R06-003） |
| [r06-atmega2560-error-004.md](./r06-atmega2560-error-004.md) | 错误码 | atmega2560 | 调度与实时性：速率单调调度 RMS | ATmega2560 错误码速查表：速率单调调度 RMS（ATmega2560-16AU（TQFP-100） · R06-004） |
| [r06-atmega2560-error-005.md](./r06-atmega2560-error-005.md) | 错误码 | atmega2560 | RTOS 内核与并发：队列长度与阻塞超时 | ATmega2560 错误码速查表：队列长度与阻塞超时（ATmega2560-16CU · R06-005） |
| [r06-atmega2560-api-001.md](./r06-atmega2560-api-001.md) | API 对照 | atmega2560 | 中断优先级与响应：按键中断与任务通知 | ATmega2560 API 对照速查表：按键中断与任务通知（Arduino Mega 2560 R3 · R06-001） |
| [r06-atmega2560-api-002.md](./r06-atmega2560-api-002.md) | API 对照 | atmega2560 | 时钟树与定时源：时钟故障与复位标志 | ATmega2560 API 对照速查表：时钟故障与复位标志（Arduino Mega 2560 Pro · R06-002） |
| [r06-atmega2560-api-003.md](./r06-atmega2560-api-003.md) | API 对照 | atmega2560 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | ATmega2560 API 对照速查表：独立看门狗 IWDG 超时计算（ATmega2560-16AU（TQFP-100） · R06-003） |
| [r06-atmega2560-api-004.md](./r06-atmega2560-api-004.md) | API 对照 | atmega2560 | 调度与实时性：优先级调度与就绪队列 | ATmega2560 API 对照速查表：优先级调度与就绪队列（ATmega2560-16CU · R06-004） |
| [r06-atmega2560-api-005.md](./r06-atmega2560-api-005.md) | API 对照 | atmega2560 | RTOS 内核与并发：任务栈大小与高水位线 | ATmega2560 API 对照速查表：任务栈大小与高水位线（RAMPS 1.4 控制板 · R06-005） |
| [r06-atmega2560-porting-001.md](./r06-atmega2560-porting-001.md) | 移植/验证 | atmega2560 | RTOS 内核与并发：互斥量与优先级继承 | ATmega2560 移植/验证速查表：从 ATmega328P 迁到 ATmega2560——互斥量与优先级继承（ATmega328P → ATmega2560 · R06-001） |
| [r06-atmega2560-porting-002.md](./r06-atmega2560-porting-002.md) | 移植/验证 | atmega2560 | 中断优先级与响应：外部中断引脚与触发沿 | ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——外部中断引脚与触发沿（STM32F1 → ATmega2560 · R06-002） |
| [r06-atmega2560-porting-003.md](./r06-atmega2560-porting-003.md) | 移植/验证 | atmega2560 | 时钟树与定时源：时钟输出与频率测量 | ATmega2560 移植/验证速查表：从 ESP32-S3 迁到 ATmega2560——时钟输出与频率测量（ESP32-S3 → ATmega2560 · R06-003） |
| [r06-atmega2560-porting-004.md](./r06-atmega2560-porting-004.md) | 移植/验证 | atmega2560 | 看门狗与复位安全：低优先级任务喂狗风险 | ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——低优先级任务喂狗风险（ATmega32U4 → ATmega2560 · R06-004） |
| [r06-atmega328p-pinout-001.md](./r06-atmega328p-pinout-001.md) | 引脚映射 | atmega328p | 看门狗与复位安全：看门狗重载与配置寄存器 | ATmega328P 引脚映射速查表：看门狗重载与配置寄存器（Arduino Uno R3 · R06-001） |
| [r06-atmega328p-pinout-002.md](./r06-atmega328p-pinout-002.md) | 引脚映射 | atmega328p | 调度与实时性：抢占式配置与临界区保护 | ATmega328P 引脚映射速查表：抢占式配置与临界区保护（Arduino Nano V3 · R06-002） |
| [r06-atmega328p-pinout-003.md](./r06-atmega328p-pinout-003.md) | 引脚映射 | atmega328p | RTOS 内核与并发：RTOS 钩子与断言配置 | ATmega328P 引脚映射速查表：RTOS 钩子与断言配置（ATmega328P-PU（DIP-28） · R06-003） |
| [r06-atmega328p-pinout-004.md](./r06-atmega328p-pinout-004.md) | 引脚映射 | atmega328p | 中断优先级与响应：DMA 完成中断与半传输 | ATmega328P 引脚映射速查表：DMA 完成中断与半传输（ATmega328P-AU（TQFP-32） · R06-004） |
| [r06-atmega328p-pinout-005.md](./r06-atmega328p-pinout-005.md) | 引脚映射 | atmega328p | 时钟树与定时源：定时器时钟与 PWM 频率 | ATmega328P 引脚映射速查表：定时器时钟与 PWM 频率（Pro Mini 3.3V/5V · R06-005） |
| [r06-atmega328p-pinout-006.md](./r06-atmega328p-pinout-006.md) | 引脚映射 | atmega328p | 看门狗与复位安全：看门狗熔丝/选项配置 | ATmega328P 引脚映射速查表：看门狗熔丝/选项配置（Arduino Uno R3 · R06-006） |
| [r06-atmega328p-pinout-007.md](./r06-atmega328p-pinout-007.md) | 引脚映射 | atmega328p | 调度与实时性：抢占式调度与时间片 | ATmega328P 引脚映射速查表：抢占式调度与时间片（Arduino Nano V3 · R06-007） |
| [r06-atmega328p-pinout-008.md](./r06-atmega328p-pinout-008.md) | 引脚映射 | atmega328p | RTOS 内核与并发：静态创建任务与内存预算 | ATmega328P 引脚映射速查表：静态创建任务与内存预算（ATmega328P-PU（DIP-28） · R06-008） |
| [r06-atmega328p-pinout-009.md](./r06-atmega328p-pinout-009.md) | 引脚映射 | atmega328p | 中断优先级与响应：中断延迟测量与抖动 | ATmega328P 引脚映射速查表：中断延迟测量与抖动（ATmega328P-AU（TQFP-32） · R06-009） |
| [r06-atmega328p-pinout-010.md](./r06-atmega328p-pinout-010.md) | 引脚映射 | atmega328p | 时钟树与定时源：定时器节拍与比较值 | ATmega328P 引脚映射速查表：定时器节拍与比较值（Pro Mini 3.3V/5V · R06-010） |
| [r06-atmega328p-pinout-011.md](./r06-atmega328p-pinout-011.md) | 引脚映射 | atmega328p | 看门狗与复位安全：RTC 看门狗与深睡 | ATmega328P 引脚映射速查表：RTC 看门狗与深睡（Arduino Uno R3 · R06-011） |
| [r06-atmega328p-pinout-012.md](./r06-atmega328p-pinout-012.md) | 引脚映射 | atmega328p | 调度与实时性：上下文切换时间测量 | ATmega328P 引脚映射速查表：上下文切换时间测量（Arduino Nano V3 · R06-012） |
| [r06-atmega328p-pinout-013.md](./r06-atmega328p-pinout-013.md) | 引脚映射 | atmega328p | RTOS 内核与并发：递归互斥量与临界区 | ATmega328P 引脚映射速查表：递归互斥量与临界区（ATmega328P-PU（DIP-28） · R06-013） |
| [r06-atmega328p-pinout-014.md](./r06-atmega328p-pinout-014.md) | 引脚映射 | atmega328p | 中断优先级与响应：GPIO 中断去抖与清除 | ATmega328P 引脚映射速查表：GPIO 中断去抖与清除（ATmega328P-AU（TQFP-32） · R06-014） |
| [r06-atmega328p-pinout-015.md](./r06-atmega328p-pinout-015.md) | 引脚映射 | atmega328p | 时钟树与定时源：低功耗定时器/唤醒时钟 | ATmega328P 引脚映射速查表：低功耗定时器/唤醒时钟（Pro Mini 3.3V/5V · R06-015） |
| [r06-atmega328p-pinout-016.md](./r06-atmega328p-pinout-016.md) | 引脚映射 | atmega328p | 看门狗与复位安全：外部看门狗监控芯片 | ATmega328P 引脚映射速查表：外部看门狗监控芯片（Arduino Uno R3 · R06-016） |
| [r06-atmega328p-pinout-017.md](./r06-atmega328p-pinout-017.md) | 引脚映射 | atmega328p | 调度与实时性：事件驱动任务拆分 | ATmega328P 引脚映射速查表：事件驱动任务拆分（Arduino Nano V3 · R06-017） |
| [r06-atmega328p-periph-001.md](./r06-atmega328p-periph-001.md) | 外设/寄存器 | atmega328p | 看门狗与复位安全：看门狗启动与关闭顺序 | ATmega328P 外设/寄存器速查表：看门狗启动与关闭顺序（Arduino Nano V3 · R06-001） |
| [r06-atmega328p-periph-002.md](./r06-atmega328p-periph-002.md) | 外设/寄存器 | atmega328p | 调度与实时性：死锁与锁顺序 | ATmega328P 外设/寄存器速查表：死锁与锁顺序（ATmega328P-PU（DIP-28） · R06-002） |
| [r06-atmega328p-periph-003.md](./r06-atmega328p-periph-003.md) | 外设/寄存器 | atmega328p | RTOS 内核与并发：RTOS 运行统计与追踪 | ATmega328P 外设/寄存器速查表：RTOS 运行统计与追踪（ATmega328P-AU（TQFP-32） · R06-003） |
| [r06-atmega328p-periph-004.md](./r06-atmega328p-periph-004.md) | 外设/寄存器 | atmega328p | 中断优先级与响应：中断向量命名与启动文件 | ATmega328P 外设/寄存器速查表：中断向量命名与启动文件（Pro Mini 3.3V/5V · R06-004） |
| [r06-atmega328p-periph-005.md](./r06-atmega328p-periph-005.md) | 外设/寄存器 | atmega328p | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ATmega328P 外设/寄存器速查表：外部晶振与内部 RC 时钟切换（Arduino Uno R3 · R06-005） |
| [r06-atmega328p-periph-006.md](./r06-atmega328p-periph-006.md) | 外设/寄存器 | atmega328p | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ATmega328P 外设/寄存器速查表：窗口看门狗 WWDG 窗口（Arduino Nano V3 · R06-006） |
| [r06-atmega328p-periph-007.md](./r06-atmega328p-periph-007.md) | 外设/寄存器 | atmega328p | 调度与实时性：速率单调调度 RMS | ATmega328P 外设/寄存器速查表：速率单调调度 RMS（ATmega328P-PU（DIP-28） · R06-007） |
| [r06-atmega328p-periph-008.md](./r06-atmega328p-periph-008.md) | 外设/寄存器 | atmega328p | RTOS 内核与并发：队列长度与阻塞超时 | ATmega328P 外设/寄存器速查表：队列长度与阻塞超时（ATmega328P-AU（TQFP-32） · R06-008） |
| [r06-atmega328p-periph-009.md](./r06-atmega328p-periph-009.md) | 外设/寄存器 | atmega328p | 中断优先级与响应：全局中断屏蔽与临界区保护 | ATmega328P 外设/寄存器速查表：全局中断屏蔽与临界区保护（Pro Mini 3.3V/5V · R06-009） |
| [r06-atmega328p-periph-010.md](./r06-atmega328p-periph-010.md) | 外设/寄存器 | atmega328p | 时钟树与定时源：内部 RC 时钟源配置 | ATmega328P 外设/寄存器速查表：内部 RC 时钟源配置（Arduino Uno R3 · R06-010） |
| [r06-atmega328p-periph-011.md](./r06-atmega328p-periph-011.md) | 外设/寄存器 | atmega328p | 看门狗与复位安全：看门狗预警中断 | ATmega328P 外设/寄存器速查表：看门狗预警中断（Arduino Nano V3 · R06-011） |
| [r06-atmega328p-periph-012.md](./r06-atmega328p-periph-012.md) | 外设/寄存器 | atmega328p | 调度与实时性：任务周期与截止时间 | ATmega328P 外设/寄存器速查表：任务周期与截止时间（ATmega328P-PU（DIP-28） · R06-012） |
| [r06-atmega328p-periph-013.md](./r06-atmega328p-periph-013.md) | 外设/寄存器 | atmega328p | RTOS 内核与并发：任务通知替代队列 | ATmega328P 外设/寄存器速查表：任务通知替代队列（ATmega328P-AU（TQFP-32） · R06-013） |
| [r06-atmega328p-periph-014.md](./r06-atmega328p-periph-014.md) | 外设/寄存器 | atmega328p | 中断优先级与响应：中断标志清除与重复进入 | ATmega328P 外设/寄存器速查表：中断标志清除与重复进入（Pro Mini 3.3V/5V · R06-014） |
| [r06-atmega328p-wiring-001.md](./r06-atmega328p-wiring-001.md) | 模块接线 | atmega328p | 时钟树与定时源：时钟输出与频率测量 | ATmega328P 模块接线速查表：时钟输出与频率测量（ATmega328P-PU（DIP-28） · R06-001） |
| [r06-atmega328p-wiring-002.md](./r06-atmega328p-wiring-002.md) | 模块接线 | atmega328p | 看门狗与复位安全：低优先级任务喂狗风险 | ATmega328P 模块接线速查表：低优先级任务喂狗风险（ATmega328P-AU（TQFP-32） · R06-002） |
| [r06-atmega328p-wiring-003.md](./r06-atmega328p-wiring-003.md) | 模块接线 | atmega328p | 调度与实时性：协同式调度与状态机 | ATmega328P 模块接线速查表：协同式调度与状态机（Pro Mini 3.3V/5V · R06-003） |
| [r06-atmega328p-wiring-004.md](./r06-atmega328p-wiring-004.md) | 模块接线 | atmega328p | RTOS 内核与并发：软件定时器与定时器服务任务 | ATmega328P 模块接线速查表：软件定时器与定时器服务任务（Arduino Uno R3 · R06-004） |
| [r06-atmega328p-wiring-005.md](./r06-atmega328p-wiring-005.md) | 模块接线 | atmega328p | 中断优先级与响应：RTOS 中断优先级上限 | ATmega328P 模块接线速查表：RTOS 中断优先级上限（Arduino Nano V3 · R06-005） |
| [r06-atmega328p-wiring-006.md](./r06-atmega328p-wiring-006.md) | 模块接线 | atmega328p | 时钟树与定时源：低功耗模式时钟切换 | ATmega328P 模块接线速查表：低功耗模式时钟切换（ATmega328P-PU（DIP-28） · R06-006） |
| [r06-atmega328p-wiring-007.md](./r06-atmega328p-wiring-007.md) | 模块接线 | atmega328p | 看门狗与复位安全：运行时看门狗托管 | ATmega328P 模块接线速查表：运行时看门狗托管（ATmega328P-AU（TQFP-32） · R06-007） |
| [r06-atmega328p-wiring-008.md](./r06-atmega328p-wiring-008.md) | 模块接线 | atmega328p | 调度与实时性：截止时间调度与可调度性分析 | ATmega328P 模块接线速查表：截止时间调度与可调度性分析（Pro Mini 3.3V/5V · R06-008） |
| [r06-atmega328p-toolchain-001.md](./r06-atmega328p-toolchain-001.md) | 工具链命令 | atmega328p | 时钟树与定时源：双核时钟域与门控 | ATmega328P 工具链命令速查表：双核时钟域与门控（ATmega328P-AU（TQFP-32） · R06-001） |
| [r06-atmega328p-toolchain-002.md](./r06-atmega328p-toolchain-002.md) | 工具链命令 | atmega328p | 看门狗与复位安全：看门狗状态查询与复位原因 | ATmega328P 工具链命令速查表：看门狗状态查询与复位原因（Pro Mini 3.3V/5V · R06-002） |
| [r06-atmega328p-toolchain-003.md](./r06-atmega328p-toolchain-003.md) | 工具链命令 | atmega328p | 调度与实时性：中断屏蔽与任务隔离 | ATmega328P 工具链命令速查表：中断屏蔽与任务隔离（Arduino Uno R3 · R06-003） |
| [r06-atmega328p-toolchain-004.md](./r06-atmega328p-toolchain-004.md) | 工具链命令 | atmega328p | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | ATmega328P 工具链命令速查表：FreeRTOS 队列与信号量对照（Arduino Nano V3 · R06-004） |
| [r06-atmega328p-toolchain-005.md](./r06-atmega328p-toolchain-005.md) | 工具链命令 | atmega328p | 中断优先级与响应：中断优先级反转与屏蔽 | ATmega328P 工具链命令速查表：中断优先级反转与屏蔽（ATmega328P-PU（DIP-28） · R06-005） |
| [r06-atmega328p-toolchain-006.md](./r06-atmega328p-toolchain-006.md) | 工具链命令 | atmega328p | 时钟树与定时源：RTC 日历与闹钟唤醒 | ATmega328P 工具链命令速查表：RTC 日历与闹钟唤醒（ATmega328P-AU（TQFP-32） · R06-006） |
| [r06-atmega328p-toolchain-007.md](./r06-atmega328p-toolchain-007.md) | 工具链命令 | atmega328p | 看门狗与复位安全：看门狗控制/重载寄存器 | ATmega328P 工具链命令速查表：看门狗控制/重载寄存器（Pro Mini 3.3V/5V · R06-007） |
| [r06-atmega328p-toolchain-008.md](./r06-atmega328p-toolchain-008.md) | 工具链命令 | atmega328p | 调度与实时性：栈水位与任务栈规划 | ATmega328P 工具链命令速查表：栈水位与任务栈规划（Arduino Uno R3 · R06-008） |
| [r06-atmega328p-toolchain-009.md](./r06-atmega328p-toolchain-009.md) | 工具链命令 | atmega328p | RTOS 内核与并发：RTOS 任务看门狗集成 | ATmega328P 工具链命令速查表：RTOS 任务看门狗集成（Arduino Nano V3 · R06-009） |
| [r06-atmega328p-toolchain-010.md](./r06-atmega328p-toolchain-010.md) | 工具链命令 | atmega328p | 中断优先级与响应：按键中断与任务通知 | ATmega328P 工具链命令速查表：按键中断与任务通知（ATmega328P-PU（DIP-28） · R06-010） |
| [r06-atmega328p-error-001.md](./r06-atmega328p-error-001.md) | 错误码 | atmega328p | 调度与实时性：中断优先级与负载分配 | ATmega328P 错误码速查表：中断优先级与负载分配（Pro Mini 3.3V/5V · R06-001） |
| [r06-atmega328p-error-002.md](./r06-atmega328p-error-002.md) | 错误码 | atmega328p | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | ATmega328P 错误码速查表：RTOS 启动顺序与调度器启动（Arduino Uno R3 · R06-002） |
| [r06-atmega328p-error-003.md](./r06-atmega328p-error-003.md) | 错误码 | atmega328p | 中断优先级与响应：串口接收中断与环形缓冲 | ATmega328P 错误码速查表：串口接收中断与环形缓冲（Arduino Nano V3 · R06-003） |
| [r06-atmega328p-error-004.md](./r06-atmega328p-error-004.md) | 错误码 | atmega328p | 时钟树与定时源：内部 RC 时钟校准 | ATmega328P 错误码速查表：内部 RC 时钟校准（ATmega328P-PU（DIP-28） · R06-004） |
| [r06-atmega328p-error-005.md](./r06-atmega328p-error-005.md) | 错误码 | atmega328p | 看门狗与复位安全：看门狗复位后的状态恢复 | ATmega328P 错误码速查表：看门狗复位后的状态恢复（ATmega328P-AU（TQFP-32） · R06-005） |
| [r06-atmega328p-error-006.md](./r06-atmega328p-error-006.md) | 错误码 | atmega328p | 调度与实时性：调度追踪与运行统计 | ATmega328P 错误码速查表：调度追踪与运行统计（Pro Mini 3.3V/5V · R06-006） |
| [r06-atmega328p-error-007.md](./r06-atmega328p-error-007.md) | 错误码 | atmega328p | RTOS 内核与并发：FreeRTOS 任务创建与优先级（按 RAM 裁剪） | ATmega328P 错误码速查表：FreeRTOS 任务创建与优先级（按 RAM 裁剪）（Arduino Uno R3 · R06-007） |
| [r06-atmega328p-api-001.md](./r06-atmega328p-api-001.md) | API 对照 | atmega328p | RTOS 内核与并发：队列长度与阻塞超时 | ATmega328P API 对照速查表：队列长度与阻塞超时（Arduino Uno R3 · R06-001） |
| [r06-atmega328p-api-002.md](./r06-atmega328p-api-002.md) | API 对照 | atmega328p | 中断优先级与响应：全局中断屏蔽与临界区保护 | ATmega328P API 对照速查表：全局中断屏蔽与临界区保护（Arduino Nano V3 · R06-002） |
| [r06-atmega328p-api-003.md](./r06-atmega328p-api-003.md) | API 对照 | atmega328p | 时钟树与定时源：内部 RC 时钟源配置 | ATmega328P API 对照速查表：内部 RC 时钟源配置（ATmega328P-PU（DIP-28） · R06-003） |
| [r06-atmega328p-api-004.md](./r06-atmega328p-api-004.md) | API 对照 | atmega328p | 看门狗与复位安全：看门狗预警中断 | ATmega328P API 对照速查表：看门狗预警中断（ATmega328P-AU（TQFP-32） · R06-004） |
| [r06-atmega328p-api-005.md](./r06-atmega328p-api-005.md) | API 对照 | atmega328p | 调度与实时性：任务周期与截止时间 | ATmega328P API 对照速查表：任务周期与截止时间（Pro Mini 3.3V/5V · R06-005） |
| [r06-atmega328p-api-006.md](./r06-atmega328p-api-006.md) | API 对照 | atmega328p | RTOS 内核与并发：任务通知替代队列 | ATmega328P API 对照速查表：任务通知替代队列（Arduino Uno R3 · R06-006） |
| [r06-atmega328p-api-007.md](./r06-atmega328p-api-007.md) | API 对照 | atmega328p | 中断优先级与响应：中断标志清除与重复进入 | ATmega328P API 对照速查表：中断标志清除与重复进入（Arduino Nano V3 · R06-007） |
| [r06-atmega328p-porting-001.md](./r06-atmega328p-porting-001.md) | 移植/验证 | atmega328p | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——FreeRTOS 消息缓冲与 IPC 对照（ATmega2560 → ATmega328P · R06-001） |
| [r06-atmega328p-porting-002.md](./r06-atmega328p-porting-002.md) | 移植/验证 | atmega328p | 中断优先级与响应：异常/复位与故障现场定位 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——异常/复位与故障现场定位（ATmega2560 → ATmega328P · R06-002） |
| [r06-atmega328p-porting-003.md](./r06-atmega328p-porting-003.md) | 移植/验证 | atmega328p | 时钟树与定时源：外部 32.768 kHz 晶振 | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——外部 32.768 kHz 晶振（ATtiny → ATmega328P · R06-003） |
| [r06-atmega328p-porting-004.md](./r06-atmega328p-porting-004.md) | 移植/验证 | atmega328p | 看门狗与复位安全：看门狗与 Bootloader 交接 | ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——看门狗与 Bootloader 交接（其他 AVR → ATmega328P · R06-004） |
| [r06-atmega328p-porting-005.md](./r06-atmega328p-porting-005.md) | 移植/验证 | atmega328p | 调度与实时性：优先级天花板协议 | ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——优先级天花板协议（ATtiny → ATmega328P · R06-005） |
| [r06-atmega328p-porting-006.md](./r06-atmega328p-porting-006.md) | 移植/验证 | atmega328p | RTOS 内核与并发：RTOS 中断安全 API 规则 | ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——RTOS 中断安全 API 规则（其他 AVR → ATmega328P · R06-006） |
| [r06-atmega328p-porting-007.md](./r06-atmega328p-porting-007.md) | 移植/验证 | atmega328p | 中断优先级与响应：中断优先级与向量顺序 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——中断优先级与向量顺序（ATmega2560 → ATmega328P · R06-007） |
| [r06-atmega32u4-pinout-001.md](./r06-atmega32u4-pinout-001.md) | 引脚映射 | atmega32u4 | 中断优先级与响应：RTOS 中断优先级上限 | ATmega32U4 引脚映射速查表：RTOS 中断优先级上限（Arduino Leonardo · R06-001） |
| [r06-atmega32u4-pinout-002.md](./r06-atmega32u4-pinout-002.md) | 引脚映射 | atmega32u4 | 时钟树与定时源：低功耗模式时钟切换 | ATmega32U4 引脚映射速查表：低功耗模式时钟切换（Arduino Micro · R06-002） |
| [r06-atmega32u4-pinout-003.md](./r06-atmega32u4-pinout-003.md) | 引脚映射 | atmega32u4 | 看门狗与复位安全：运行时看门狗托管 | ATmega32U4 引脚映射速查表：运行时看门狗托管（Pro Micro 5V/16MHz · R06-003） |
| [r06-atmega32u4-pinout-004.md](./r06-atmega32u4-pinout-004.md) | 引脚映射 | atmega32u4 | 调度与实时性：截止时间调度与可调度性分析 | ATmega32U4 引脚映射速查表：截止时间调度与可调度性分析（ATmega32U4-AU（TQFP-44） · R06-004） |
| [r06-atmega32u4-pinout-005.md](./r06-atmega32u4-pinout-005.md) | 引脚映射 | atmega32u4 | RTOS 内核与并发：ISR 到任务的延迟处理 | ATmega32U4 引脚映射速查表：ISR 到任务的延迟处理（ATmega32U4-MU（QFN-44） · R06-005） |
| [r06-atmega32u4-pinout-006.md](./r06-atmega32u4-pinout-006.md) | 引脚映射 | atmega32u4 | 中断优先级与响应：看门狗与唤醒中断 | ATmega32U4 引脚映射速查表：看门狗与唤醒中断（Arduino Leonardo · R06-006） |
| [r06-atmega32u4-pinout-007.md](./r06-atmega32u4-pinout-007.md) | 引脚映射 | atmega32u4 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | ATmega32U4 引脚映射速查表：时钟精度与 RTOS tick 漂移（Arduino Micro · R06-007） |
| [r06-atmega32u4-pinout-008.md](./r06-atmega32u4-pinout-008.md) | 引脚映射 | atmega32u4 | 看门狗与复位安全：看门狗重载与配置寄存器 | ATmega32U4 引脚映射速查表：看门狗重载与配置寄存器（Pro Micro 5V/16MHz · R06-008） |
| [r06-atmega32u4-pinout-009.md](./r06-atmega32u4-pinout-009.md) | 引脚映射 | atmega32u4 | 调度与实时性：抢占式配置与临界区保护 | ATmega32U4 引脚映射速查表：抢占式配置与临界区保护（ATmega32U4-AU（TQFP-44） · R06-009） |
| [r06-atmega32u4-periph-001.md](./r06-atmega32u4-periph-001.md) | 外设/寄存器 | atmega32u4 | 时钟树与定时源：低功耗模式时钟切换 | ATmega32U4 外设/寄存器速查表：低功耗模式时钟切换（Arduino Micro · R06-001） |
| [r06-atmega32u4-periph-002.md](./r06-atmega32u4-periph-002.md) | 外设/寄存器 | atmega32u4 | 看门狗与复位安全：运行时看门狗托管 | ATmega32U4 外设/寄存器速查表：运行时看门狗托管（Pro Micro 5V/16MHz · R06-002） |
| [r06-atmega32u4-periph-003.md](./r06-atmega32u4-periph-003.md) | 外设/寄存器 | atmega32u4 | 调度与实时性：截止时间调度与可调度性分析 | ATmega32U4 外设/寄存器速查表：截止时间调度与可调度性分析（ATmega32U4-AU（TQFP-44） · R06-003） |
| [r06-atmega32u4-periph-004.md](./r06-atmega32u4-periph-004.md) | 外设/寄存器 | atmega32u4 | RTOS 内核与并发：ISR 到任务的延迟处理 | ATmega32U4 外设/寄存器速查表：ISR 到任务的延迟处理（ATmega32U4-MU（QFN-44） · R06-004） |
| [r06-atmega32u4-periph-005.md](./r06-atmega32u4-periph-005.md) | 外设/寄存器 | atmega32u4 | 中断优先级与响应：看门狗与唤醒中断 | ATmega32U4 外设/寄存器速查表：看门狗与唤醒中断（Arduino Leonardo · R06-005） |
| [r06-atmega32u4-periph-006.md](./r06-atmega32u4-periph-006.md) | 外设/寄存器 | atmega32u4 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | ATmega32U4 外设/寄存器速查表：时钟精度与 RTOS tick 漂移（Arduino Micro · R06-006） |
| [r06-atmega32u4-periph-007.md](./r06-atmega32u4-periph-007.md) | 外设/寄存器 | atmega32u4 | 看门狗与复位安全：看门狗重载与配置寄存器 | ATmega32U4 外设/寄存器速查表：看门狗重载与配置寄存器（Pro Micro 5V/16MHz · R06-007） |
| [r06-atmega32u4-periph-008.md](./r06-atmega32u4-periph-008.md) | 外设/寄存器 | atmega32u4 | 调度与实时性：抢占式配置与临界区保护 | ATmega32U4 外设/寄存器速查表：抢占式配置与临界区保护（ATmega32U4-AU（TQFP-44） · R06-008） |
| [r06-atmega32u4-wiring-001.md](./r06-atmega32u4-wiring-001.md) | 模块接线 | atmega32u4 | 中断优先级与响应：看门狗与唤醒中断 | ATmega32U4 模块接线速查表：看门狗与唤醒中断（Pro Micro 5V/16MHz · R06-001） |
| [r06-atmega32u4-wiring-002.md](./r06-atmega32u4-wiring-002.md) | 模块接线 | atmega32u4 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | ATmega32U4 模块接线速查表：时钟精度与 RTOS tick 漂移（ATmega32U4-AU（TQFP-44） · R06-002） |
| [r06-atmega32u4-wiring-003.md](./r06-atmega32u4-wiring-003.md) | 模块接线 | atmega32u4 | 看门狗与复位安全：看门狗重载与配置寄存器 | ATmega32U4 模块接线速查表：看门狗重载与配置寄存器（ATmega32U4-MU（QFN-44） · R06-003） |
| [r06-atmega32u4-wiring-004.md](./r06-atmega32u4-wiring-004.md) | 模块接线 | atmega32u4 | 调度与实时性：抢占式配置与临界区保护 | ATmega32U4 模块接线速查表：抢占式配置与临界区保护（Arduino Leonardo · R06-004） |
| [r06-atmega32u4-wiring-005.md](./r06-atmega32u4-wiring-005.md) | 模块接线 | atmega32u4 | RTOS 内核与并发：RTOS 钩子与断言配置 | ATmega32U4 模块接线速查表：RTOS 钩子与断言配置（Arduino Micro · R06-005） |
| [r06-atmega32u4-toolchain-001.md](./r06-atmega32u4-toolchain-001.md) | 工具链命令 | atmega32u4 | 时钟树与定时源：时钟分频与睡眠功耗权衡 | ATmega32U4 工具链命令速查表：时钟分频与睡眠功耗权衡（ATmega32U4-AU（TQFP-44） · R06-001） |
| [r06-atmega32u4-toolchain-002.md](./r06-atmega32u4-toolchain-002.md) | 工具链命令 | atmega32u4 | 看门狗与复位安全：看门狗控制寄存器喂狗 | ATmega32U4 工具链命令速查表：看门狗控制寄存器喂狗（ATmega32U4-MU（QFN-44） · R06-002） |
| [r06-atmega32u4-toolchain-003.md](./r06-atmega32u4-toolchain-003.md) | 工具链命令 | atmega32u4 | 调度与实时性：中断优先级与负载分配 | ATmega32U4 工具链命令速查表：中断优先级与负载分配（Arduino Leonardo · R06-003） |
| [r06-atmega32u4-toolchain-004.md](./r06-atmega32u4-toolchain-004.md) | 工具链命令 | atmega32u4 | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | ATmega32U4 工具链命令速查表：RTOS 启动顺序与调度器启动（Arduino Micro · R06-004） |
| [r06-atmega32u4-toolchain-005.md](./r06-atmega32u4-toolchain-005.md) | 工具链命令 | atmega32u4 | 中断优先级与响应：串口接收中断与环形缓冲 | ATmega32U4 工具链命令速查表：串口接收中断与环形缓冲（Pro Micro 5V/16MHz · R06-005） |
| [r06-atmega32u4-toolchain-006.md](./r06-atmega32u4-toolchain-006.md) | 工具链命令 | atmega32u4 | 时钟树与定时源：内部 RC 时钟校准 | ATmega32U4 工具链命令速查表：内部 RC 时钟校准（ATmega32U4-AU（TQFP-44） · R06-006） |
| [r06-atmega32u4-error-001.md](./r06-atmega32u4-error-001.md) | 错误码 | atmega32u4 | 中断优先级与响应：中断向量命名与启动文件 | ATmega32U4 错误码速查表：中断向量命名与启动文件（ATmega32U4-MU（QFN-44） · R06-001） |
| [r06-atmega32u4-error-002.md](./r06-atmega32u4-error-002.md) | 错误码 | atmega32u4 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ATmega32U4 错误码速查表：外部晶振与内部 RC 时钟切换（Arduino Leonardo · R06-002） |
| [r06-atmega32u4-error-003.md](./r06-atmega32u4-error-003.md) | 错误码 | atmega32u4 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ATmega32U4 错误码速查表：窗口看门狗 WWDG 窗口（Arduino Micro · R06-003） |
| [r06-atmega32u4-error-004.md](./r06-atmega32u4-error-004.md) | 错误码 | atmega32u4 | 调度与实时性：速率单调调度 RMS | ATmega32U4 错误码速查表：速率单调调度 RMS（Pro Micro 5V/16MHz · R06-004） |
| [r06-atmega32u4-api-001.md](./r06-atmega32u4-api-001.md) | API 对照 | atmega32u4 | 看门狗与复位安全：看门狗复位后的状态恢复 | ATmega32U4 API 对照速查表：看门狗复位后的状态恢复（Arduino Leonardo · R06-001） |
| [r06-atmega32u4-api-002.md](./r06-atmega32u4-api-002.md) | API 对照 | atmega32u4 | 调度与实时性：调度追踪与运行统计 | ATmega32U4 API 对照速查表：调度追踪与运行统计（Arduino Micro · R06-002） |
| [r06-atmega32u4-api-003.md](./r06-atmega32u4-api-003.md) | API 对照 | atmega32u4 | RTOS 内核与并发：FreeRTOS 任务创建与优先级（按 RAM 裁剪） | ATmega32U4 API 对照速查表：FreeRTOS 任务创建与优先级（按 RAM 裁剪）（Pro Micro 5V/16MHz · R06-003） |
| [r06-atmega32u4-api-004.md](./r06-atmega32u4-api-004.md) | API 对照 | atmega32u4 | 中断优先级与响应：中断优先级与自然顺序 | ATmega32U4 API 对照速查表：中断优先级与自然顺序（ATmega32U4-AU（TQFP-44） · R06-004） |
| [r06-atmega32u4-porting-001.md](./r06-atmega32u4-porting-001.md) | 移植/验证 | atmega32u4 | 时钟树与定时源：分频与定时器时钟换算 | ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——分频与定时器时钟换算（ESP32-S3 → ATmega32U4 · R06-001） |
| [r06-atmega32u4-porting-002.md](./r06-atmega32u4-porting-002.md) | 移植/验证 | atmega32u4 | 看门狗与复位安全：中断看门狗 IWDT | ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——中断看门狗 IWDT（ESP32-S3 → ATmega32U4 · R06-002） |
| [r06-atmega32u4-porting-003.md](./r06-atmega32u4-porting-003.md) | 移植/验证 | atmega32u4 | 调度与实时性：优先级反转与继承 | ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——优先级反转与继承（其他 AVR → ATmega32U4 · R06-003） |
| [r06-atmega32u4-porting-004.md](./r06-atmega32u4-porting-004.md) | 移植/验证 | atmega32u4 | RTOS 内核与并发：互斥量与优先级继承 | ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——互斥量与优先级继承（ATmega328P → ATmega32U4 · R06-004） |
| [r06-attiny-pinout-001.md](./r06-attiny-pinout-001.md) | 引脚映射 | attiny | 中断优先级与响应：串口接收中断与环形缓冲 | ATtiny 引脚映射速查表：串口接收中断与环形缓冲（ATtiny85-20PU · R06-001） |
| [r06-attiny-pinout-002.md](./r06-attiny-pinout-002.md) | 引脚映射 | attiny | 时钟树与定时源：内部 RC 时钟校准 | ATtiny 引脚映射速查表：内部 RC 时钟校准（ATtiny84A · R06-002） |
| [r06-attiny-pinout-003.md](./r06-attiny-pinout-003.md) | 引脚映射 | attiny | 看门狗与复位安全：看门狗复位后的状态恢复 | ATtiny 引脚映射速查表：看门狗复位后的状态恢复（ATtiny25/45/85 · R06-003） |
| [r06-attiny-pinout-004.md](./r06-attiny-pinout-004.md) | 引脚映射 | attiny | 调度与实时性：调度追踪与运行统计 | ATtiny 引脚映射速查表：调度追踪与运行统计（ATtiny1616（tinyAVR 1-series） · R06-004） |
| [r06-attiny-pinout-005.md](./r06-attiny-pinout-005.md) | 引脚映射 | attiny | RTOS 内核与并发：FreeRTOS 任务创建与优先级（按 RAM 裁剪） | ATtiny 引脚映射速查表：FreeRTOS 任务创建与优先级（按 RAM 裁剪）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-005） |
| [r06-attiny-pinout-006.md](./r06-attiny-pinout-006.md) | 引脚映射 | attiny | 中断优先级与响应：中断优先级与自然顺序 | ATtiny 引脚映射速查表：中断优先级与自然顺序（ATtiny85-20PU · R06-006） |
| [r06-attiny-pinout-007.md](./r06-attiny-pinout-007.md) | 引脚映射 | attiny | 时钟树与定时源：分频与定时器时钟换算 | ATtiny 引脚映射速查表：分频与定时器时钟换算（ATtiny84A · R06-007） |
| [r06-attiny-pinout-008.md](./r06-attiny-pinout-008.md) | 引脚映射 | attiny | 看门狗与复位安全：中断看门狗 IWDT | ATtiny 引脚映射速查表：中断看门狗 IWDT（ATtiny25/45/85 · R06-008） |
| [r06-attiny-pinout-009.md](./r06-attiny-pinout-009.md) | 引脚映射 | attiny | 调度与实时性：优先级反转与继承 | ATtiny 引脚映射速查表：优先级反转与继承（ATtiny1616（tinyAVR 1-series） · R06-009） |
| [r06-attiny-pinout-010.md](./r06-attiny-pinout-010.md) | 引脚映射 | attiny | RTOS 内核与并发：互斥量与优先级继承 | ATtiny 引脚映射速查表：互斥量与优先级继承（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-010） |
| [r06-attiny-pinout-011.md](./r06-attiny-pinout-011.md) | 引脚映射 | attiny | 中断优先级与响应：外部中断引脚与触发沿 | ATtiny 引脚映射速查表：外部中断引脚与触发沿（ATtiny85-20PU · R06-011） |
| [r06-attiny-periph-001.md](./r06-attiny-periph-001.md) | 外设/寄存器 | attiny | 调度与实时性：优先级调度与就绪队列 | ATtiny 外设/寄存器速查表：优先级调度与就绪队列（ATtiny84A · R06-001） |
| [r06-attiny-periph-002.md](./r06-attiny-periph-002.md) | 外设/寄存器 | attiny | RTOS 内核与并发：任务栈大小与高水位线 | ATtiny 外设/寄存器速查表：任务栈大小与高水位线（ATtiny25/45/85 · R06-002） |
| [r06-attiny-periph-003.md](./r06-attiny-periph-003.md) | 外设/寄存器 | attiny | 中断优先级与响应：中断嵌套与全局中断屏蔽 | ATtiny 外设/寄存器速查表：中断嵌套与全局中断屏蔽（ATtiny1616（tinyAVR 1-series） · R06-003） |
| [r06-attiny-periph-004.md](./r06-attiny-periph-004.md) | 外设/寄存器 | attiny | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | ATtiny 外设/寄存器速查表：RTC 时钟源 LSE 与 LSI 校准（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-004） |
| [r06-attiny-periph-005.md](./r06-attiny-periph-005.md) | 外设/寄存器 | attiny | 看门狗与复位安全：看门狗复位标志与原因 | ATtiny 外设/寄存器速查表：看门狗复位标志与原因（ATtiny85-20PU · R06-005） |
| [r06-attiny-periph-006.md](./r06-attiny-periph-006.md) | 外设/寄存器 | attiny | 调度与实时性：CPU 负载与空闲任务统计 | ATtiny 外设/寄存器速查表：CPU 负载与空闲任务统计（ATtiny84A · R06-006） |
| [r06-attiny-periph-007.md](./r06-attiny-periph-007.md) | 外设/寄存器 | attiny | RTOS 内核与并发：事件组与多任务同步 | ATtiny 外设/寄存器速查表：事件组与多任务同步（ATtiny25/45/85 · R06-007） |
| [r06-attiny-periph-008.md](./r06-attiny-periph-008.md) | 外设/寄存器 | attiny | 中断优先级与响应：定时器更新与比较中断 | ATtiny 外设/寄存器速查表：定时器更新与比较中断（ATtiny1616（tinyAVR 1-series） · R06-008） |
| [r06-attiny-periph-009.md](./r06-attiny-periph-009.md) | 外设/寄存器 | attiny | 时钟树与定时源：看门狗独立时钟偏差 | ATtiny 外设/寄存器速查表：看门狗独立时钟偏差（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-009） |
| [r06-attiny-wiring-001.md](./r06-attiny-wiring-001.md) | 模块接线 | attiny | 中断优先级与响应：共享中断与中断风暴 | ATtiny 模块接线速查表：共享中断与中断风暴（ATtiny25/45/85 · R06-001） |
| [r06-attiny-wiring-002.md](./r06-attiny-wiring-002.md) | 模块接线 | attiny | 时钟树与定时源：时钟树初始化顺序与回读 | ATtiny 模块接线速查表：时钟树初始化顺序与回读（ATtiny1616（tinyAVR 1-series） · R06-002） |
| [r06-attiny-wiring-003.md](./r06-attiny-wiring-003.md) | 模块接线 | attiny | 看门狗与复位安全：看门狗启动与关闭顺序 | ATtiny 模块接线速查表：看门狗启动与关闭顺序（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-003） |
| [r06-attiny-wiring-004.md](./r06-attiny-wiring-004.md) | 模块接线 | attiny | 调度与实时性：死锁与锁顺序 | ATtiny 模块接线速查表：死锁与锁顺序（ATtiny85-20PU · R06-004） |
| [r06-attiny-wiring-005.md](./r06-attiny-wiring-005.md) | 模块接线 | attiny | RTOS 内核与并发：RTOS 运行统计与追踪 | ATtiny 模块接线速查表：RTOS 运行统计与追踪（ATtiny84A · R06-005） |
| [r06-attiny-toolchain-001.md](./r06-attiny-toolchain-001.md) | 工具链命令 | attiny | 时钟树与定时源：时钟树初始化顺序与回读 | ATtiny 工具链命令速查表：时钟树初始化顺序与回读（ATtiny1616（tinyAVR 1-series） · R06-001） |
| [r06-attiny-toolchain-002.md](./r06-attiny-toolchain-002.md) | 工具链命令 | attiny | 看门狗与复位安全：看门狗启动与关闭顺序 | ATtiny 工具链命令速查表：看门狗启动与关闭顺序（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-002） |
| [r06-attiny-toolchain-003.md](./r06-attiny-toolchain-003.md) | 工具链命令 | attiny | 调度与实时性：死锁与锁顺序 | ATtiny 工具链命令速查表：死锁与锁顺序（ATtiny85-20PU · R06-003） |
| [r06-attiny-toolchain-004.md](./r06-attiny-toolchain-004.md) | 工具链命令 | attiny | RTOS 内核与并发：RTOS 运行统计与追踪 | ATtiny 工具链命令速查表：RTOS 运行统计与追踪（ATtiny84A · R06-004） |
| [r06-attiny-toolchain-005.md](./r06-attiny-toolchain-005.md) | 工具链命令 | attiny | 中断优先级与响应：中断向量命名与启动文件 | ATtiny 工具链命令速查表：中断向量命名与启动文件（ATtiny25/45/85 · R06-005） |
| [r06-attiny-toolchain-006.md](./r06-attiny-toolchain-006.md) | 工具链命令 | attiny | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ATtiny 工具链命令速查表：外部晶振与内部 RC 时钟切换（ATtiny1616（tinyAVR 1-series） · R06-006） |
| [r06-attiny-toolchain-007.md](./r06-attiny-toolchain-007.md) | 工具链命令 | attiny | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ATtiny 工具链命令速查表：窗口看门狗 WWDG 窗口（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-007） |
| [r06-attiny-error-001.md](./r06-attiny-error-001.md) | 错误码 | attiny | 看门狗与复位安全：看门狗超时与低频时钟公差 | ATtiny 错误码速查表：看门狗超时与低频时钟公差（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-001） |
| [r06-attiny-error-002.md](./r06-attiny-error-002.md) | 错误码 | attiny | 调度与实时性：看门狗与调度健康监控 | ATtiny 错误码速查表：看门狗与调度健康监控（ATtiny85-20PU · R06-002） |
| [r06-attiny-error-003.md](./r06-attiny-error-003.md) | 错误码 | attiny | RTOS 内核与并发：Tickless Idle 低功耗节拍 | ATtiny 错误码速查表：Tickless Idle 低功耗节拍（ATtiny84A · R06-003） |
| [r06-attiny-error-004.md](./r06-attiny-error-004.md) | 错误码 | attiny | 中断优先级与响应：中断优先级与事件分发 | ATtiny 错误码速查表：中断优先级与事件分发（ATtiny25/45/85 · R06-004） |
| [r06-attiny-api-001.md](./r06-attiny-api-001.md) | API 对照 | attiny | 看门狗与复位安全：看门狗与 Bootloader 交接 | ATtiny API 对照速查表：看门狗与 Bootloader 交接（ATtiny85-20PU · R06-001） |
| [r06-attiny-api-002.md](./r06-attiny-api-002.md) | API 对照 | attiny | 调度与实时性：优先级天花板协议 | ATtiny API 对照速查表：优先级天花板协议（ATtiny84A · R06-002） |
| [r06-attiny-api-003.md](./r06-attiny-api-003.md) | API 对照 | attiny | RTOS 内核与并发：RTOS 中断安全 API 规则 | ATtiny API 对照速查表：RTOS 中断安全 API 规则（ATtiny25/45/85 · R06-003） |
| [r06-attiny-api-004.md](./r06-attiny-api-004.md) | API 对照 | attiny | 中断优先级与响应：中断优先级与向量顺序 | ATtiny API 对照速查表：中断优先级与向量顺序（ATtiny1616（tinyAVR 1-series） · R06-004） |
| [r06-attiny-porting-001.md](./r06-attiny-porting-001.md) | 移植/验证 | attiny | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ATtiny 移植/验证速查表：从 ESP32-S3 迁到 ATtiny——窗口看门狗 WWDG 窗口（ESP32-S3 → ATtiny · R06-001） |
| [r06-attiny-porting-002.md](./r06-attiny-porting-002.md) | 移植/验证 | attiny | 调度与实时性：速率单调调度 RMS | ATtiny 移植/验证速查表：从 ATmega2560 迁到 ATtiny——速率单调调度 RMS（ATmega2560 → ATtiny · R06-002） |
| [r06-attiny-porting-003.md](./r06-attiny-porting-003.md) | 移植/验证 | attiny | RTOS 内核与并发：队列长度与阻塞超时 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——队列长度与阻塞超时（ATmega328P → ATtiny · R06-003） |
| [r06-attiny-porting-004.md](./r06-attiny-porting-004.md) | 移植/验证 | attiny | 中断优先级与响应：全局中断屏蔽与临界区保护 | ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——全局中断屏蔽与临界区保护（ATmega32U4 → ATtiny · R06-004） |
| [r06-attiny-porting-005.md](./r06-attiny-porting-005.md) | 移植/验证 | attiny | 时钟树与定时源：内部 RC 时钟源配置 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——内部 RC 时钟源配置（ATmega328P → ATtiny · R06-005） |
| [r06-avr-other-pinout-001.md](./r06-avr-other-pinout-001.md) | 引脚映射 | avr-other | 中断优先级与响应：中断优先级反转与屏蔽 | 其他 AVR 引脚映射速查表：中断优先级反转与屏蔽（ATmega168PA · R06-001） |
| [r06-avr-other-pinout-002.md](./r06-avr-other-pinout-002.md) | 引脚映射 | avr-other | 时钟树与定时源：RTC 日历与闹钟唤醒 | 其他 AVR 引脚映射速查表：RTC 日历与闹钟唤醒（ATmega1284P · R06-002） |
| [r06-avr-other-pinout-003.md](./r06-avr-other-pinout-003.md) | 引脚映射 | avr-other | 看门狗与复位安全：看门狗控制/重载寄存器 | 其他 AVR 引脚映射速查表：看门狗控制/重载寄存器（ATmega4809（megaAVR 0-series） · R06-003） |
| [r06-avr-other-pinout-004.md](./r06-avr-other-pinout-004.md) | 引脚映射 | avr-other | 调度与实时性：栈水位与任务栈规划 | 其他 AVR 引脚映射速查表：栈水位与任务栈规划（AT90USB1286 · R06-004） |
| [r06-avr-other-pinout-005.md](./r06-avr-other-pinout-005.md) | 引脚映射 | avr-other | RTOS 内核与并发：RTOS 任务看门狗集成 | 其他 AVR 引脚映射速查表：RTOS 任务看门狗集成（ATmega128A · R06-005） |
| [r06-avr-other-pinout-006.md](./r06-avr-other-pinout-006.md) | 引脚映射 | avr-other | 中断优先级与响应：按键中断与任务通知 | 其他 AVR 引脚映射速查表：按键中断与任务通知（ATtiny412 · R06-006） |
| [r06-avr-other-pinout-007.md](./r06-avr-other-pinout-007.md) | 引脚映射 | avr-other | 时钟树与定时源：时钟故障与复位标志 | 其他 AVR 引脚映射速查表：时钟故障与复位标志（ATmega168PA · R06-007） |
| [r06-avr-other-pinout-008.md](./r06-avr-other-pinout-008.md) | 引脚映射 | avr-other | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | 其他 AVR 引脚映射速查表：独立看门狗 IWDG 超时计算（ATmega1284P · R06-008） |
| [r06-avr-other-pinout-009.md](./r06-avr-other-pinout-009.md) | 引脚映射 | avr-other | 调度与实时性：优先级调度与就绪队列 | 其他 AVR 引脚映射速查表：优先级调度与就绪队列（ATmega4809（megaAVR 0-series） · R06-009） |
| [r06-avr-other-pinout-010.md](./r06-avr-other-pinout-010.md) | 引脚映射 | avr-other | RTOS 内核与并发：任务栈大小与高水位线 | 其他 AVR 引脚映射速查表：任务栈大小与高水位线（AT90USB1286 · R06-010） |
| [r06-avr-other-pinout-011.md](./r06-avr-other-pinout-011.md) | 引脚映射 | avr-other | 中断优先级与响应：中断嵌套与全局中断屏蔽 | 其他 AVR 引脚映射速查表：中断嵌套与全局中断屏蔽（ATmega128A · R06-011） |
| [r06-avr-other-pinout-012.md](./r06-avr-other-pinout-012.md) | 引脚映射 | avr-other | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | 其他 AVR 引脚映射速查表：RTC 时钟源 LSE 与 LSI 校准（ATtiny412 · R06-012） |
| [r06-avr-other-pinout-013.md](./r06-avr-other-pinout-013.md) | 引脚映射 | avr-other | 看门狗与复位安全：看门狗复位标志与原因 | 其他 AVR 引脚映射速查表：看门狗复位标志与原因（ATmega168PA · R06-013） |
| [r06-avr-other-pinout-014.md](./r06-avr-other-pinout-014.md) | 引脚映射 | avr-other | 调度与实时性：CPU 负载与空闲任务统计 | 其他 AVR 引脚映射速查表：CPU 负载与空闲任务统计（ATmega1284P · R06-014） |
| [r06-avr-other-periph-001.md](./r06-avr-other-periph-001.md) | 外设/寄存器 | avr-other | 时钟树与定时源：定时器预分频与计数周期 | 其他 AVR 外设/寄存器速查表：定时器预分频与计数周期（ATmega1284P · R06-001） |
| [r06-avr-other-periph-002.md](./r06-avr-other-periph-002.md) | 外设/寄存器 | avr-other | 看门狗与复位安全：看门狗在 Tickless 下的处理 | 其他 AVR 外设/寄存器速查表：看门狗在 Tickless 下的处理（ATmega4809（megaAVR 0-series） · R06-002） |
| [r06-avr-other-periph-003.md](./r06-avr-other-periph-003.md) | 外设/寄存器 | avr-other | 调度与实时性：单核负载与任务优先级规划 | 其他 AVR 外设/寄存器速查表：单核负载与任务优先级规划（AT90USB1286 · R06-003） |
| [r06-avr-other-periph-004.md](./r06-avr-other-periph-004.md) | 外设/寄存器 | avr-other | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | 其他 AVR 外设/寄存器速查表：RTOS 堆方案 heap_1 至 heap_5（ATmega128A · R06-004） |
| [r06-avr-other-periph-005.md](./r06-avr-other-periph-005.md) | 外设/寄存器 | avr-other | 中断优先级与响应：中断控制器与向量表 | 其他 AVR 外设/寄存器速查表：中断控制器与向量表（ATtiny412 · R06-005） |
| [r06-avr-other-periph-006.md](./r06-avr-other-periph-006.md) | 外设/寄存器 | avr-other | 时钟树与定时源：定时器节拍源与精度对照 | 其他 AVR 外设/寄存器速查表：定时器节拍源与精度对照（ATmega168PA · R06-006） |
| [r06-avr-other-periph-007.md](./r06-avr-other-periph-007.md) | 外设/寄存器 | avr-other | 看门狗与复位安全：看门狗间隔定时模式 | 其他 AVR 外设/寄存器速查表：看门狗间隔定时模式（ATmega1284P · R06-007） |
| [r06-avr-other-periph-008.md](./r06-avr-other-periph-008.md) | 外设/寄存器 | avr-other | 调度与实时性：调度延迟与抖动测量方法 | 其他 AVR 外设/寄存器速查表：调度延迟与抖动测量方法（ATmega4809（megaAVR 0-series） · R06-008） |
| [r06-avr-other-periph-009.md](./r06-avr-other-periph-009.md) | 外设/寄存器 | avr-other | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | 其他 AVR 外设/寄存器速查表：FreeRTOS 消息缓冲与 IPC 对照（AT90USB1286 · R06-009） |
| [r06-avr-other-periph-010.md](./r06-avr-other-periph-010.md) | 外设/寄存器 | avr-other | 中断优先级与响应：异常/复位与故障现场定位 | 其他 AVR 外设/寄存器速查表：异常/复位与故障现场定位（ATmega128A · R06-010） |
| [r06-avr-other-periph-011.md](./r06-avr-other-periph-011.md) | 外设/寄存器 | avr-other | 时钟树与定时源：外部 32.768 kHz 晶振 | 其他 AVR 外设/寄存器速查表：外部 32.768 kHz 晶振（ATtiny412 · R06-011） |
| [r06-avr-other-periph-012.md](./r06-avr-other-periph-012.md) | 外设/寄存器 | avr-other | 看门狗与复位安全：看门狗与 Bootloader 交接 | 其他 AVR 外设/寄存器速查表：看门狗与 Bootloader 交接（ATmega168PA · R06-012） |
| [r06-avr-other-wiring-001.md](./r06-avr-other-wiring-001.md) | 模块接线 | avr-other | 看门狗与复位安全：运行时看门狗托管 | 其他 AVR 模块接线速查表：运行时看门狗托管（ATmega4809（megaAVR 0-series） · R06-001） |
| [r06-avr-other-wiring-002.md](./r06-avr-other-wiring-002.md) | 模块接线 | avr-other | 调度与实时性：截止时间调度与可调度性分析 | 其他 AVR 模块接线速查表：截止时间调度与可调度性分析（AT90USB1286 · R06-002） |
| [r06-avr-other-wiring-003.md](./r06-avr-other-wiring-003.md) | 模块接线 | avr-other | RTOS 内核与并发：ISR 到任务的延迟处理 | 其他 AVR 模块接线速查表：ISR 到任务的延迟处理（ATmega128A · R06-003） |
| [r06-avr-other-wiring-004.md](./r06-avr-other-wiring-004.md) | 模块接线 | avr-other | 中断优先级与响应：看门狗与唤醒中断 | 其他 AVR 模块接线速查表：看门狗与唤醒中断（ATtiny412 · R06-004） |
| [r06-avr-other-wiring-005.md](./r06-avr-other-wiring-005.md) | 模块接线 | avr-other | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | 其他 AVR 模块接线速查表：时钟精度与 RTOS tick 漂移（ATmega168PA · R06-005） |
| [r06-avr-other-wiring-006.md](./r06-avr-other-wiring-006.md) | 模块接线 | avr-other | 看门狗与复位安全：看门狗重载与配置寄存器 | 其他 AVR 模块接线速查表：看门狗重载与配置寄存器（ATmega1284P · R06-006） |
| [r06-avr-other-wiring-007.md](./r06-avr-other-wiring-007.md) | 模块接线 | avr-other | 调度与实时性：抢占式配置与临界区保护 | 其他 AVR 模块接线速查表：抢占式配置与临界区保护（ATmega4809（megaAVR 0-series） · R06-007） |
| [r06-avr-other-toolchain-001.md](./r06-avr-other-toolchain-001.md) | 工具链命令 | avr-other | 中断优先级与响应：按键中断与任务通知 | 其他 AVR 工具链命令速查表：按键中断与任务通知（AT90USB1286 · R06-001） |
| [r06-avr-other-toolchain-002.md](./r06-avr-other-toolchain-002.md) | 工具链命令 | avr-other | 时钟树与定时源：时钟故障与复位标志 | 其他 AVR 工具链命令速查表：时钟故障与复位标志（ATmega128A · R06-002） |
| [r06-avr-other-toolchain-003.md](./r06-avr-other-toolchain-003.md) | 工具链命令 | avr-other | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | 其他 AVR 工具链命令速查表：独立看门狗 IWDG 超时计算（ATtiny412 · R06-003） |
| [r06-avr-other-toolchain-004.md](./r06-avr-other-toolchain-004.md) | 工具链命令 | avr-other | 调度与实时性：优先级调度与就绪队列 | 其他 AVR 工具链命令速查表：优先级调度与就绪队列（ATmega168PA · R06-004） |
| [r06-avr-other-toolchain-005.md](./r06-avr-other-toolchain-005.md) | 工具链命令 | avr-other | RTOS 内核与并发：任务栈大小与高水位线 | 其他 AVR 工具链命令速查表：任务栈大小与高水位线（ATmega1284P · R06-005） |
| [r06-avr-other-toolchain-006.md](./r06-avr-other-toolchain-006.md) | 工具链命令 | avr-other | 中断优先级与响应：中断嵌套与全局中断屏蔽 | 其他 AVR 工具链命令速查表：中断嵌套与全局中断屏蔽（ATmega4809（megaAVR 0-series） · R06-006） |
| [r06-avr-other-toolchain-007.md](./r06-avr-other-toolchain-007.md) | 工具链命令 | avr-other | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | 其他 AVR 工具链命令速查表：RTC 时钟源 LSE 与 LSI 校准（AT90USB1286 · R06-007） |
| [r06-avr-other-toolchain-008.md](./r06-avr-other-toolchain-008.md) | 工具链命令 | avr-other | 看门狗与复位安全：看门狗复位标志与原因 | 其他 AVR 工具链命令速查表：看门狗复位标志与原因（ATmega128A · R06-008） |
| [r06-avr-other-toolchain-009.md](./r06-avr-other-toolchain-009.md) | 工具链命令 | avr-other | 调度与实时性：CPU 负载与空闲任务统计 | 其他 AVR 工具链命令速查表：CPU 负载与空闲任务统计（ATtiny412 · R06-009） |
| [r06-avr-other-error-001.md](./r06-avr-other-error-001.md) | 错误码 | avr-other | 时钟树与定时源：晶振频偏与负载电容 | 其他 AVR 错误码速查表：晶振频偏与负载电容（ATmega128A · R06-001） |
| [r06-avr-other-error-002.md](./r06-avr-other-error-002.md) | 错误码 | avr-other | 看门狗与复位安全：硬件看门狗与喂狗 | 其他 AVR 错误码速查表：硬件看门狗与喂狗（ATtiny412 · R06-002） |
| [r06-avr-other-error-003.md](./r06-avr-other-error-003.md) | 错误码 | avr-other | 调度与实时性：固定优先级抢占与时间片 | 其他 AVR 错误码速查表：固定优先级抢占与时间片（ATmega168PA · R06-003） |
| [r06-avr-other-error-004.md](./r06-avr-other-error-004.md) | 错误码 | avr-other | RTOS 内核与并发：单核任务优先级与抢占配置 | 其他 AVR 错误码速查表：单核任务优先级与抢占配置（ATmega1284P · R06-004） |
| [r06-avr-other-error-005.md](./r06-avr-other-error-005.md) | 错误码 | avr-other | 中断优先级与响应：中断分发与优先级规划 | 其他 AVR 错误码速查表：中断分发与优先级规划（ATmega4809（megaAVR 0-series） · R06-005） |
| [r06-avr-other-error-006.md](./r06-avr-other-error-006.md) | 错误码 | avr-other | 时钟树与定时源：时钟分频与睡眠功耗权衡 | 其他 AVR 错误码速查表：时钟分频与睡眠功耗权衡（AT90USB1286 · R06-006） |
| [r06-avr-other-api-001.md](./r06-avr-other-api-001.md) | API 对照 | avr-other | 调度与实时性：优先级反转与继承 | 其他 AVR API 对照速查表：优先级反转与继承（ATtiny412 · R06-001） |
| [r06-avr-other-api-002.md](./r06-avr-other-api-002.md) | API 对照 | avr-other | RTOS 内核与并发：互斥量与优先级继承 | 其他 AVR API 对照速查表：互斥量与优先级继承（ATmega168PA · R06-002） |
| [r06-avr-other-api-003.md](./r06-avr-other-api-003.md) | API 对照 | avr-other | 中断优先级与响应：外部中断引脚与触发沿 | 其他 AVR API 对照速查表：外部中断引脚与触发沿（ATmega1284P · R06-003） |
| [r06-avr-other-api-004.md](./r06-avr-other-api-004.md) | API 对照 | avr-other | 时钟树与定时源：时钟输出与频率测量 | 其他 AVR API 对照速查表：时钟输出与频率测量（ATmega4809（megaAVR 0-series） · R06-004） |
| [r06-avr-other-api-005.md](./r06-avr-other-api-005.md) | API 对照 | avr-other | 看门狗与复位安全：低优先级任务喂狗风险 | 其他 AVR API 对照速查表：低优先级任务喂狗风险（AT90USB1286 · R06-005） |
| [r06-avr-other-api-006.md](./r06-avr-other-api-006.md) | API 对照 | avr-other | 调度与实时性：协同式调度与状态机 | 其他 AVR API 对照速查表：协同式调度与状态机（ATmega128A · R06-006） |
| [r06-avr-other-porting-001.md](./r06-avr-other-porting-001.md) | 移植/验证 | avr-other | 中断优先级与响应：RTOS 中断优先级上限 | 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——RTOS 中断优先级上限（ATmega2560 → 其他 AVR · R06-001） |
| [r06-avr-other-porting-002.md](./r06-avr-other-porting-002.md) | 移植/验证 | avr-other | 时钟树与定时源：低功耗模式时钟切换 | 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——低功耗模式时钟切换（ATtiny → 其他 AVR · R06-002） |
| [r06-avr-other-porting-003.md](./r06-avr-other-porting-003.md) | 移植/验证 | avr-other | 看门狗与复位安全：运行时看门狗托管 | 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——运行时看门狗托管（ATtiny → 其他 AVR · R06-003） |
| [r06-avr-other-porting-004.md](./r06-avr-other-porting-004.md) | 移植/验证 | avr-other | 调度与实时性：截止时间调度与可调度性分析 | 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——截止时间调度与可调度性分析（ESP32-S3 → 其他 AVR · R06-004） |
| [r06-avr-other-porting-005.md](./r06-avr-other-porting-005.md) | 移植/验证 | avr-other | RTOS 内核与并发：ISR 到任务的延迟处理 | 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——ISR 到任务的延迟处理（ESP32-S3 → 其他 AVR · R06-005） |
| [r06-avr-other-porting-006.md](./r06-avr-other-porting-006.md) | 移植/验证 | avr-other | 中断优先级与响应：看门狗与唤醒中断 | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——看门狗与唤醒中断（ATmega328P → 其他 AVR · R06-006） |
| [r06-avr-toolchain-pinout-001.md](./r06-avr-toolchain-pinout-001.md) | 引脚映射 | avr-toolchain | RTOS 内核与并发：软件定时器与定时器服务任务 | AVR 工具链/熔丝/ISP 引脚映射速查表：软件定时器与定时器服务任务（avr-gcc 14.2 + avrdude 8.1 · R06-001） |
| [r06-avr-toolchain-pinout-002.md](./r06-avr-toolchain-pinout-002.md) | 引脚映射 | avr-toolchain | 中断优先级与响应：RTOS 中断优先级上限 | AVR 工具链/熔丝/ISP 引脚映射速查表：RTOS 中断优先级上限（Arduino CLI 1.2.x · R06-002） |
| [r06-avr-toolchain-pinout-003.md](./r06-avr-toolchain-pinout-003.md) | 引脚映射 | avr-toolchain | 时钟树与定时源：低功耗模式时钟切换 | AVR 工具链/熔丝/ISP 引脚映射速查表：低功耗模式时钟切换（PlatformIO 6.x · R06-003） |
| [r06-avr-toolchain-pinout-004.md](./r06-avr-toolchain-pinout-004.md) | 引脚映射 | avr-toolchain | 看门狗与复位安全：运行时看门狗托管 | AVR 工具链/熔丝/ISP 引脚映射速查表：运行时看门狗托管（USBasp / Arduino as ISP · R06-004） |
| [r06-avr-toolchain-pinout-005.md](./r06-avr-toolchain-pinout-005.md) | 引脚映射 | avr-toolchain | 调度与实时性：截止时间调度与可调度性分析 | AVR 工具链/熔丝/ISP 引脚映射速查表：截止时间调度与可调度性分析（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-005） |
| [r06-avr-toolchain-pinout-006.md](./r06-avr-toolchain-pinout-006.md) | 引脚映射 | avr-toolchain | RTOS 内核与并发：ISR 到任务的延迟处理 | AVR 工具链/熔丝/ISP 引脚映射速查表：ISR 到任务的延迟处理（avr-gcc 14.2 + avrdude 8.1 · R06-006） |
| [r06-avr-toolchain-pinout-007.md](./r06-avr-toolchain-pinout-007.md) | 引脚映射 | avr-toolchain | 中断优先级与响应：看门狗与唤醒中断 | AVR 工具链/熔丝/ISP 引脚映射速查表：看门狗与唤醒中断（Arduino CLI 1.2.x · R06-007） |
| [r06-avr-toolchain-pinout-008.md](./r06-avr-toolchain-pinout-008.md) | 引脚映射 | avr-toolchain | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | AVR 工具链/熔丝/ISP 引脚映射速查表：时钟精度与 RTOS tick 漂移（PlatformIO 6.x · R06-008） |
| [r06-avr-toolchain-pinout-009.md](./r06-avr-toolchain-pinout-009.md) | 引脚映射 | avr-toolchain | 看门狗与复位安全：看门狗重载与配置寄存器 | AVR 工具链/熔丝/ISP 引脚映射速查表：看门狗重载与配置寄存器（USBasp / Arduino as ISP · R06-009） |
| [r06-avr-toolchain-periph-001.md](./r06-avr-toolchain-periph-001.md) | 外设/寄存器 | avr-toolchain | RTOS 内核与并发：空闲任务与空闲钩子 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：空闲任务与空闲钩子（Arduino CLI 1.2.x · R06-001） |
| [r06-avr-toolchain-periph-002.md](./r06-avr-toolchain-periph-002.md) | 外设/寄存器 | avr-toolchain | 中断优先级与响应：软件中断/标志与上下文切换 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：软件中断/标志与上下文切换（PlatformIO 6.x · R06-002） |
| [r06-avr-toolchain-periph-003.md](./r06-avr-toolchain-periph-003.md) | 外设/寄存器 | avr-toolchain | 时钟树与定时源：双核时钟域与门控 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：双核时钟域与门控（USBasp / Arduino as ISP · R06-003） |
| [r06-avr-toolchain-periph-004.md](./r06-avr-toolchain-periph-004.md) | 外设/寄存器 | avr-toolchain | 看门狗与复位安全：看门狗状态查询与复位原因 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：看门狗状态查询与复位原因（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-004） |
| [r06-avr-toolchain-periph-005.md](./r06-avr-toolchain-periph-005.md) | 外设/寄存器 | avr-toolchain | 调度与实时性：中断屏蔽与任务隔离 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：中断屏蔽与任务隔离（avr-gcc 14.2 + avrdude 8.1 · R06-005） |
| [r06-avr-toolchain-periph-006.md](./r06-avr-toolchain-periph-006.md) | 外设/寄存器 | avr-toolchain | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：FreeRTOS 队列与信号量对照（Arduino CLI 1.2.x · R06-006） |
| [r06-avr-toolchain-periph-007.md](./r06-avr-toolchain-periph-007.md) | 外设/寄存器 | avr-toolchain | 中断优先级与响应：中断优先级反转与屏蔽 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：中断优先级反转与屏蔽（PlatformIO 6.x · R06-007） |
| [r06-avr-toolchain-periph-008.md](./r06-avr-toolchain-periph-008.md) | 外设/寄存器 | avr-toolchain | 时钟树与定时源：RTC 日历与闹钟唤醒 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：RTC 日历与闹钟唤醒（USBasp / Arduino as ISP · R06-008） |
| [r06-avr-toolchain-wiring-001.md](./r06-avr-toolchain-wiring-001.md) | 模块接线 | avr-toolchain | 看门狗与复位安全：低优先级任务喂狗风险 | AVR 工具链/熔丝/ISP 模块接线速查表：低优先级任务喂狗风险（PlatformIO 6.x · R06-001） |
| [r06-avr-toolchain-wiring-002.md](./r06-avr-toolchain-wiring-002.md) | 模块接线 | avr-toolchain | 调度与实时性：协同式调度与状态机 | AVR 工具链/熔丝/ISP 模块接线速查表：协同式调度与状态机（USBasp / Arduino as ISP · R06-002） |
| [r06-avr-toolchain-wiring-003.md](./r06-avr-toolchain-wiring-003.md) | 模块接线 | avr-toolchain | RTOS 内核与并发：软件定时器与定时器服务任务 | AVR 工具链/熔丝/ISP 模块接线速查表：软件定时器与定时器服务任务（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-003） |
| [r06-avr-toolchain-wiring-004.md](./r06-avr-toolchain-wiring-004.md) | 模块接线 | avr-toolchain | 中断优先级与响应：RTOS 中断优先级上限 | AVR 工具链/熔丝/ISP 模块接线速查表：RTOS 中断优先级上限（avr-gcc 14.2 + avrdude 8.1 · R06-004） |
| [r06-avr-toolchain-wiring-005.md](./r06-avr-toolchain-wiring-005.md) | 模块接线 | avr-toolchain | 时钟树与定时源：低功耗模式时钟切换 | AVR 工具链/熔丝/ISP 模块接线速查表：低功耗模式时钟切换（Arduino CLI 1.2.x · R06-005） |
| [r06-avr-toolchain-toolchain-001.md](./r06-avr-toolchain-toolchain-001.md) | 工具链命令 | avr-toolchain | 看门狗与复位安全：看门狗重载与配置寄存器 | AVR 工具链/熔丝/ISP 工具链命令速查表：看门狗重载与配置寄存器（USBasp / Arduino as ISP · R06-001） |
| [r06-avr-toolchain-toolchain-002.md](./r06-avr-toolchain-toolchain-002.md) | 工具链命令 | avr-toolchain | 调度与实时性：抢占式配置与临界区保护 | AVR 工具链/熔丝/ISP 工具链命令速查表：抢占式配置与临界区保护（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-002） |
| [r06-avr-toolchain-toolchain-003.md](./r06-avr-toolchain-toolchain-003.md) | 工具链命令 | avr-toolchain | RTOS 内核与并发：RTOS 钩子与断言配置 | AVR 工具链/熔丝/ISP 工具链命令速查表：RTOS 钩子与断言配置（avr-gcc 14.2 + avrdude 8.1 · R06-003） |
| [r06-avr-toolchain-toolchain-004.md](./r06-avr-toolchain-toolchain-004.md) | 工具链命令 | avr-toolchain | 中断优先级与响应：DMA 完成中断与半传输 | AVR 工具链/熔丝/ISP 工具链命令速查表：DMA 完成中断与半传输（Arduino CLI 1.2.x · R06-004） |
| [r06-avr-toolchain-toolchain-005.md](./r06-avr-toolchain-toolchain-005.md) | 工具链命令 | avr-toolchain | 时钟树与定时源：定时器时钟与 PWM 频率 | AVR 工具链/熔丝/ISP 工具链命令速查表：定时器时钟与 PWM 频率（PlatformIO 6.x · R06-005） |
| [r06-avr-toolchain-toolchain-006.md](./r06-avr-toolchain-toolchain-006.md) | 工具链命令 | avr-toolchain | 看门狗与复位安全：看门狗熔丝/选项配置 | AVR 工具链/熔丝/ISP 工具链命令速查表：看门狗熔丝/选项配置（USBasp / Arduino as ISP · R06-006） |
| [r06-avr-toolchain-error-001.md](./r06-avr-toolchain-error-001.md) | 错误码 | avr-toolchain | 看门狗与复位安全：主循环看门狗与喂狗策略 | AVR 工具链/熔丝/ISP 错误码速查表：主循环看门狗与喂狗策略（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-001） |
| [r06-avr-toolchain-error-002.md](./r06-avr-toolchain-error-002.md) | 错误码 | avr-toolchain | 调度与实时性：最早截止优先 EDF | AVR 工具链/熔丝/ISP 错误码速查表：最早截止优先 EDF（avr-gcc 14.2 + avrdude 8.1 · R06-002） |
| [r06-avr-toolchain-error-003.md](./r06-avr-toolchain-error-003.md) | 错误码 | avr-toolchain | RTOS 内核与并发：二值信号量与计数信号量 | AVR 工具链/熔丝/ISP 错误码速查表：二值信号量与计数信号量（Arduino CLI 1.2.x · R06-003） |
| [r06-avr-toolchain-error-004.md](./r06-avr-toolchain-error-004.md) | 错误码 | avr-toolchain | 中断优先级与响应：向量表重定位与 Bootloader | AVR 工具链/熔丝/ISP 错误码速查表：向量表重定位与 Bootloader（PlatformIO 6.x · R06-004） |
| [r06-avr-toolchain-api-001.md](./r06-avr-toolchain-api-001.md) | API 对照 | avr-toolchain | 中断优先级与响应：ISR 最小化与延迟处理 | AVR 工具链/熔丝/ISP API 对照速查表：ISR 最小化与延迟处理（avr-gcc 14.2 + avrdude 8.1 · R06-001） |
| [r06-avr-toolchain-api-002.md](./r06-avr-toolchain-api-002.md) | API 对照 | avr-toolchain | 时钟树与定时源：晶振频偏与负载电容 | AVR 工具链/熔丝/ISP API 对照速查表：晶振频偏与负载电容（Arduino CLI 1.2.x · R06-002） |
| [r06-avr-toolchain-api-003.md](./r06-avr-toolchain-api-003.md) | API 对照 | avr-toolchain | 看门狗与复位安全：硬件看门狗与喂狗 | AVR 工具链/熔丝/ISP API 对照速查表：硬件看门狗与喂狗（PlatformIO 6.x · R06-003） |
| [r06-avr-toolchain-api-004.md](./r06-avr-toolchain-api-004.md) | API 对照 | avr-toolchain | 调度与实时性：固定优先级抢占与时间片 | AVR 工具链/熔丝/ISP API 对照速查表：固定优先级抢占与时间片（USBasp / Arduino as ISP · R06-004） |
| [r06-avr-toolchain-porting-001.md](./r06-avr-toolchain-porting-001.md) | 移植/验证 | avr-toolchain | RTOS 内核与并发：软件定时器与定时器服务任务 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ESP32-S3 迁到 AVR 工具链/熔丝/ISP——软件定时器与定时器服务任务（ESP32-S3 → AVR 工具链/熔丝/ISP · R06-001） |
| [r06-avr-toolchain-porting-002.md](./r06-avr-toolchain-porting-002.md) | 移植/验证 | avr-toolchain | 中断优先级与响应：RTOS 中断优先级上限 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——RTOS 中断优先级上限（STM32F1 → AVR 工具链/熔丝/ISP · R06-002） |
| [r06-avr-toolchain-porting-003.md](./r06-avr-toolchain-porting-003.md) | 移植/验证 | avr-toolchain | 时钟树与定时源：低功耗模式时钟切换 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——低功耗模式时钟切换（其他 AVR → AVR 工具链/熔丝/ISP · R06-003） |
| [r06-avr-toolchain-porting-004.md](./r06-avr-toolchain-porting-004.md) | 移植/验证 | avr-toolchain | 看门狗与复位安全：运行时看门狗托管 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——运行时看门狗托管（ATmega328P → AVR 工具链/熔丝/ISP · R06-004） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 300 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 6 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 62 |
| EEPROM/NVS 配置存储（`eeprom`） | 58 |
| OTA/DFU/IAP 固件升级（`ota`） | 61 |
| 分区表与启动布局（`partition`） | 63 |
| 文件系统与掉电一致性（`filesystem`） | 56 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| atmega328p | 70 | 引脚映射 17、外设/寄存器 14、模块接线 8、工具链命令 10、错误码 7、API 对照 7、移植/验证 7 |
| atmega2560 | 45 | 引脚映射 10、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 5、API 对照 5、移植/验证 4 |
| atmega32u4 | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |
| attiny | 45 | 引脚映射 11、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 4、API 对照 4、移植/验证 5 |
| avr-other | 60 | 引脚映射 14、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 6、API 对照 6、移植/验证 6 |
| avr-toolchain | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-atmega2560-pinout-001.md](./r07-atmega2560-pinout-001.md) | 引脚映射 | atmega2560 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ATmega2560 引脚映射速查表：SPI NOR 读 JEDEC ID（Arduino Mega 2560 R3 · R07-001） |
| [r07-atmega2560-pinout-002.md](./r07-atmega2560-pinout-002.md) | 引脚映射 | atmega2560 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | ATmega2560 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino Mega 2560 Pro · R07-002） |
| [r07-atmega2560-pinout-003.md](./r07-atmega2560-pinout-003.md) | 引脚映射 | atmega2560 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ATmega2560 引脚映射速查表：A/B 双分区 OTA（ATmega2560-16AU（TQFP-100） · R07-003） |
| [r07-atmega2560-pinout-004.md](./r07-atmega2560-pinout-004.md) | 引脚映射 | atmega2560 | 分区表与启动布局：Flash/Boot 区地址布局 | ATmega2560 引脚映射速查表：Flash/Boot 区地址布局（ATmega2560-16CU · R07-004） |
| [r07-atmega2560-pinout-005.md](./r07-atmega2560-pinout-005.md) | 引脚映射 | atmega2560 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ATmega2560 引脚映射速查表：LittleFS 挂载与恢复（RAMPS 1.4 控制板 · R07-005） |
| [r07-atmega2560-pinout-006.md](./r07-atmega2560-pinout-006.md) | 引脚映射 | atmega2560 | Flash 读写与擦除：QSPI 四线模式与模式位 | ATmega2560 引脚映射速查表：QSPI 四线模式与模式位（Arduino Mega 2560 R3 · R07-006） |
| [r07-atmega2560-pinout-007.md](./r07-atmega2560-pinout-007.md) | 引脚映射 | atmega2560 | EEPROM/NVS 配置存储：ACK 轮询与超时 | ATmega2560 引脚映射速查表：ACK 轮询与超时（Arduino Mega 2560 Pro · R07-007） |
| [r07-atmega2560-pinout-008.md](./r07-atmega2560-pinout-008.md) | 引脚映射 | atmega2560 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ATmega2560 引脚映射速查表：OTA 回滚与确认标志（ATmega2560-16AU（TQFP-100） · R07-008） |
| [r07-atmega2560-pinout-009.md](./r07-atmega2560-pinout-009.md) | 引脚映射 | atmega2560 | 分区表与启动布局：应用/Boot/参数页布局 | ATmega2560 引脚映射速查表：应用/Boot/参数页布局（ATmega2560-16CU · R07-009） |
| [r07-atmega2560-pinout-010.md](./r07-atmega2560-pinout-010.md) | 引脚映射 | atmega2560 | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | ATmega2560 引脚映射速查表：Petit FatFs 与 LittleFS 选型（RAMPS 1.4 控制板 · R07-010） |
| [r07-atmega2560-periph-001.md](./r07-atmega2560-periph-001.md) | 外设/寄存器 | atmega2560 | OTA/DFU/IAP 固件升级：USB DFU 升级 | ATmega2560 外设/寄存器速查表：USB DFU 升级（Arduino Mega 2560 Pro · R07-001） |
| [r07-atmega2560-periph-002.md](./r07-atmega2560-periph-002.md) | 外设/寄存器 | atmega2560 | 分区表与启动布局：复位向量与 Boot 标志 | ATmega2560 外设/寄存器速查表：复位向量与 Boot 标志（ATmega2560-16AU（TQFP-100） · R07-002） |
| [r07-atmega2560-periph-003.md](./r07-atmega2560-periph-003.md) | 外设/寄存器 | atmega2560 | 文件系统与掉电一致性：只读固件镜像 | ATmega2560 外设/寄存器速查表：只读固件镜像（ATmega2560-16CU · R07-003） |
| [r07-atmega2560-periph-004.md](./r07-atmega2560-periph-004.md) | 外设/寄存器 | atmega2560 | Flash 读写与擦除：写保护与状态寄存器 | ATmega2560 外设/寄存器速查表：写保护与状态寄存器（RAMPS 1.4 控制板 · R07-004） |
| [r07-atmega2560-periph-005.md](./r07-atmega2560-periph-005.md) | 外设/寄存器 | atmega2560 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ATmega2560 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Mega 2560 R3 · R07-005） |
| [r07-atmega2560-periph-006.md](./r07-atmega2560-periph-006.md) | 外设/寄存器 | atmega2560 | OTA/DFU/IAP 固件升级：UART IAP 升级 | ATmega2560 外设/寄存器速查表：UART IAP 升级（Arduino Mega 2560 Pro · R07-006） |
| [r07-atmega2560-periph-007.md](./r07-atmega2560-periph-007.md) | 外设/寄存器 | atmega2560 | 分区表与启动布局：A/B 应用分区 | ATmega2560 外设/寄存器速查表：A/B 应用分区（ATmega2560-16AU（TQFP-100） · R07-007） |
| [r07-atmega2560-periph-008.md](./r07-atmega2560-periph-008.md) | 外设/寄存器 | atmega2560 | 文件系统与掉电一致性：外置 Flash 坏块管理 | ATmega2560 外设/寄存器速查表：外置 Flash 坏块管理（ATmega2560-16CU · R07-008） |
| [r07-atmega2560-periph-009.md](./r07-atmega2560-periph-009.md) | 外设/寄存器 | atmega2560 | Flash 读写与擦除：XIP 与内存映射 | ATmega2560 外设/寄存器速查表：XIP 与内存映射（RAMPS 1.4 控制板 · R07-009） |
| [r07-atmega2560-wiring-001.md](./r07-atmega2560-wiring-001.md) | 模块接线 | atmega2560 | 文件系统与掉电一致性：临时文件写后替换 | ATmega2560 模块接线速查表：临时文件写后替换（ATmega2560-16AU（TQFP-100） · R07-001） |
| [r07-atmega2560-wiring-002.md](./r07-atmega2560-wiring-002.md) | 模块接线 | atmega2560 | Flash 读写与擦除：双 Bank 交换与回滚 | ATmega2560 模块接线速查表：双 Bank 交换与回滚（ATmega2560-16CU · R07-002） |
| [r07-atmega2560-wiring-003.md](./r07-atmega2560-wiring-003.md) | 模块接线 | atmega2560 | EEPROM/NVS 配置存储：配置记录双备份与轮换 | ATmega2560 模块接线速查表：配置记录双备份与轮换（RAMPS 1.4 控制板 · R07-003） |
| [r07-atmega2560-wiring-004.md](./r07-atmega2560-wiring-004.md) | 模块接线 | atmega2560 | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | ATmega2560 模块接线速查表：串口 Bootloader 升级（Arduino Mega 2560 R3 · R07-004） |
| [r07-atmega2560-wiring-005.md](./r07-atmega2560-wiring-005.md) | 模块接线 | atmega2560 | 分区表与启动布局：链接脚本与 Flash 偏移 | ATmega2560 模块接线速查表：链接脚本与 Flash 偏移（Arduino Mega 2560 Pro · R07-005） |
| [r07-atmega2560-toolchain-001.md](./r07-atmega2560-toolchain-001.md) | 工具链命令 | atmega2560 | EEPROM/NVS 配置存储：EEPROM 写前更新策略 | ATmega2560 工具链命令速查表：EEPROM 写前更新策略（ATmega2560-16CU · R07-001） |
| [r07-atmega2560-toolchain-002.md](./r07-atmega2560-toolchain-002.md) | 工具链命令 | atmega2560 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ATmega2560 工具链命令速查表：Bootloader 自身升级（RAMPS 1.4 控制板 · R07-002） |
| [r07-atmega2560-toolchain-003.md](./r07-atmega2560-toolchain-003.md) | 工具链命令 | atmega2560 | 分区表与启动布局：参数页双备份 | ATmega2560 工具链命令速查表：参数页双备份（Arduino Mega 2560 R3 · R07-003） |
| [r07-atmega2560-toolchain-004.md](./r07-atmega2560-toolchain-004.md) | 工具链命令 | atmega2560 | 文件系统与掉电一致性：外置存储初始化排查 | ATmega2560 工具链命令速查表：外置存储初始化排查（Arduino Mega 2560 Pro · R07-004） |
| [r07-atmega2560-toolchain-005.md](./r07-atmega2560-toolchain-005.md) | 工具链命令 | atmega2560 | Flash 读写与擦除：SPI 时序与上拉 | ATmega2560 工具链命令速查表：SPI 时序与上拉（ATmega2560-16AU（TQFP-100） · R07-005） |
| [r07-atmega2560-toolchain-006.md](./r07-atmega2560-toolchain-006.md) | 工具链命令 | atmega2560 | EEPROM/NVS 配置存储：掉电配置原子写 | ATmega2560 工具链命令速查表：掉电配置原子写（ATmega2560-16CU · R07-006） |
| [r07-atmega2560-toolchain-007.md](./r07-atmega2560-toolchain-007.md) | 工具链命令 | atmega2560 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | ATmega2560 工具链命令速查表：升级状态机与断电恢复（RAMPS 1.4 控制板 · R07-007） |
| [r07-atmega2560-error-001.md](./r07-atmega2560-error-001.md) | 错误码 | atmega2560 | 分区表与启动布局：分区标签命名 | ATmega2560 错误码速查表：分区标签命名（RAMPS 1.4 控制板 · R07-001） |
| [r07-atmega2560-error-002.md](./r07-atmega2560-error-002.md) | 错误码 | atmega2560 | 文件系统与掉电一致性：磨损均衡与块分配 | ATmega2560 错误码速查表：磨损均衡与块分配（Arduino Mega 2560 R3 · R07-002） |
| [r07-atmega2560-error-003.md](./r07-atmega2560-error-003.md) | 错误码 | atmega2560 | Flash 读写与擦除：容量识别与 0x9F 命令 | ATmega2560 错误码速查表：容量识别与 0x9F 命令（Arduino Mega 2560 Pro · R07-003） |
| [r07-atmega2560-error-004.md](./r07-atmega2560-error-004.md) | 错误码 | atmega2560 | EEPROM/NVS 配置存储：配置版本迁移 | ATmega2560 错误码速查表：配置版本迁移（ATmega2560-16AU（TQFP-100） · R07-004） |
| [r07-atmega2560-error-005.md](./r07-atmega2560-error-005.md) | 错误码 | atmega2560 | OTA/DFU/IAP 固件升级：升级前后配置保留 | ATmega2560 错误码速查表：升级前后配置保留（ATmega2560-16CU · R07-005） |
| [r07-atmega2560-api-001.md](./r07-atmega2560-api-001.md) | API 对照 | atmega2560 | Flash 读写与擦除：Flash 寿命与数据保持 | ATmega2560 API 对照速查表：Flash 寿命与数据保持（Arduino Mega 2560 R3 · R07-001） |
| [r07-atmega2560-api-002.md](./r07-atmega2560-api-002.md) | API 对照 | atmega2560 | EEPROM/NVS 配置存储：配置区对齐与填充 | ATmega2560 API 对照速查表：配置区对齐与填充（Arduino Mega 2560 Pro · R07-002） |
| [r07-atmega2560-api-003.md](./r07-atmega2560-api-003.md) | API 对照 | atmega2560 | OTA/DFU/IAP 固件升级：升级日志与上报 | ATmega2560 API 对照速查表：升级日志与上报（ATmega2560-16AU（TQFP-100） · R07-003） |
| [r07-atmega2560-api-004.md](./r07-atmega2560-api-004.md) | API 对照 | atmega2560 | 分区表与启动布局：FATFS 分区对齐 | ATmega2560 API 对照速查表：FATFS 分区对齐（ATmega2560-16CU · R07-004） |
| [r07-atmega2560-api-005.md](./r07-atmega2560-api-005.md) | API 对照 | atmega2560 | 文件系统与掉电一致性：文件系统日志模式 | ATmega2560 API 对照速查表：文件系统日志模式（RAMPS 1.4 控制板 · R07-005） |
| [r07-atmega2560-porting-001.md](./r07-atmega2560-porting-001.md) | 移植/验证 | atmega2560 | OTA/DFU/IAP 固件升级：密文固件与解密 | ATmega2560 移植/验证速查表：从 其他 AVR 迁到 ATmega2560——密文固件与解密（其他 AVR → ATmega2560 · R07-001） |
| [r07-atmega2560-porting-002.md](./r07-atmega2560-porting-002.md) | 移植/验证 | atmega2560 | 分区表与启动布局：链接脚本与段布局 | ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——链接脚本与段布局（ATtiny → ATmega2560 · R07-002） |
| [r07-atmega2560-porting-003.md](./r07-atmega2560-porting-003.md) | 移植/验证 | atmega2560 | 文件系统与掉电一致性：分区格式化 | ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——分区格式化（ATtiny → ATmega2560 · R07-003） |
| [r07-atmega2560-porting-004.md](./r07-atmega2560-porting-004.md) | 移植/验证 | atmega2560 | Flash 读写与擦除：量产烧录与校验 | ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——量产烧录与校验（ATtiny → ATmega2560 · R07-004） |
| [r07-atmega328p-pinout-001.md](./r07-atmega328p-pinout-001.md) | 引脚映射 | atmega328p | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ATmega328P 引脚映射速查表：SPI NOR 读 JEDEC ID（Arduino Uno R3 · R07-001） |
| [r07-atmega328p-pinout-002.md](./r07-atmega328p-pinout-002.md) | 引脚映射 | atmega328p | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | ATmega328P 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino Nano V3 · R07-002） |
| [r07-atmega328p-pinout-003.md](./r07-atmega328p-pinout-003.md) | 引脚映射 | atmega328p | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ATmega328P 引脚映射速查表：A/B 双分区 OTA（ATmega328P-PU（DIP-28） · R07-003） |
| [r07-atmega328p-pinout-004.md](./r07-atmega328p-pinout-004.md) | 引脚映射 | atmega328p | 分区表与启动布局：Flash/Boot 区地址布局 | ATmega328P 引脚映射速查表：Flash/Boot 区地址布局（ATmega328P-AU（TQFP-32） · R07-004） |
| [r07-atmega328p-pinout-005.md](./r07-atmega328p-pinout-005.md) | 引脚映射 | atmega328p | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ATmega328P 引脚映射速查表：LittleFS 挂载与恢复（Pro Mini 3.3V/5V · R07-005） |
| [r07-atmega328p-pinout-006.md](./r07-atmega328p-pinout-006.md) | 引脚映射 | atmega328p | Flash 读写与擦除：QSPI 四线模式与模式位 | ATmega328P 引脚映射速查表：QSPI 四线模式与模式位（Arduino Uno R3 · R07-006） |
| [r07-atmega328p-pinout-007.md](./r07-atmega328p-pinout-007.md) | 引脚映射 | atmega328p | EEPROM/NVS 配置存储：ACK 轮询与超时 | ATmega328P 引脚映射速查表：ACK 轮询与超时（Arduino Nano V3 · R07-007） |
| [r07-atmega328p-pinout-008.md](./r07-atmega328p-pinout-008.md) | 引脚映射 | atmega328p | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ATmega328P 引脚映射速查表：OTA 回滚与确认标志（ATmega328P-PU（DIP-28） · R07-008） |
| [r07-atmega328p-pinout-009.md](./r07-atmega328p-pinout-009.md) | 引脚映射 | atmega328p | 分区表与启动布局：应用/Boot/参数页布局 | ATmega328P 引脚映射速查表：应用/Boot/参数页布局（ATmega328P-AU（TQFP-32） · R07-009） |
| [r07-atmega328p-pinout-010.md](./r07-atmega328p-pinout-010.md) | 引脚映射 | atmega328p | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | ATmega328P 引脚映射速查表：Petit FatFs 与 LittleFS 选型（Pro Mini 3.3V/5V · R07-010） |
| [r07-atmega328p-pinout-011.md](./r07-atmega328p-pinout-011.md) | 引脚映射 | atmega328p | Flash 读写与擦除：擦除粒度与页编程 | ATmega328P 引脚映射速查表：擦除粒度与页编程（Arduino Uno R3 · R07-011） |
| [r07-atmega328p-pinout-012.md](./r07-atmega328p-pinout-012.md) | 引脚映射 | atmega328p | EEPROM/NVS 配置存储：WP 写保护引脚 | ATmega328P 引脚映射速查表：WP 写保护引脚（Arduino Nano V3 · R07-012） |
| [r07-atmega328p-pinout-013.md](./r07-atmega328p-pinout-013.md) | 引脚映射 | atmega328p | OTA/DFU/IAP 固件升级：固件签名验证 | ATmega328P 引脚映射速查表：固件签名验证（ATmega328P-PU（DIP-28） · R07-013） |
| [r07-atmega328p-pinout-014.md](./r07-atmega328p-pinout-014.md) | 引脚映射 | atmega328p | 分区表与启动布局：参数页与校准区 | ATmega328P 引脚映射速查表：参数页与校准区（ATmega328P-AU（TQFP-32） · R07-014） |
| [r07-atmega328p-pinout-015.md](./r07-atmega328p-pinout-015.md) | 引脚映射 | atmega328p | 文件系统与掉电一致性：Petit FatFs 扇区/缓冲配置 | ATmega328P 引脚映射速查表：Petit FatFs 扇区/缓冲配置（Pro Mini 3.3V/5V · R07-015） |
| [r07-atmega328p-pinout-016.md](./r07-atmega328p-pinout-016.md) | 引脚映射 | atmega328p | Flash 读写与擦除：写保护与状态寄存器 | ATmega328P 引脚映射速查表：写保护与状态寄存器（Arduino Uno R3 · R07-016） |
| [r07-atmega328p-pinout-017.md](./r07-atmega328p-pinout-017.md) | 引脚映射 | atmega328p | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ATmega328P 引脚映射速查表：I2C 地址偏移与 A2-A0（Arduino Nano V3 · R07-017） |
| [r07-atmega328p-periph-001.md](./r07-atmega328p-periph-001.md) | 外设/寄存器 | atmega328p | OTA/DFU/IAP 固件升级：USB DFU 升级 | ATmega328P 外设/寄存器速查表：USB DFU 升级（Arduino Nano V3 · R07-001） |
| [r07-atmega328p-periph-002.md](./r07-atmega328p-periph-002.md) | 外设/寄存器 | atmega328p | 分区表与启动布局：复位向量与 Boot 标志 | ATmega328P 外设/寄存器速查表：复位向量与 Boot 标志（ATmega328P-PU（DIP-28） · R07-002） |
| [r07-atmega328p-periph-003.md](./r07-atmega328p-periph-003.md) | 外设/寄存器 | atmega328p | 文件系统与掉电一致性：只读固件镜像 | ATmega328P 外设/寄存器速查表：只读固件镜像（ATmega328P-AU（TQFP-32） · R07-003） |
| [r07-atmega328p-periph-004.md](./r07-atmega328p-periph-004.md) | 外设/寄存器 | atmega328p | Flash 读写与擦除：写保护与状态寄存器 | ATmega328P 外设/寄存器速查表：写保护与状态寄存器（Pro Mini 3.3V/5V · R07-004） |
| [r07-atmega328p-periph-005.md](./r07-atmega328p-periph-005.md) | 外设/寄存器 | atmega328p | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ATmega328P 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Uno R3 · R07-005） |
| [r07-atmega328p-periph-006.md](./r07-atmega328p-periph-006.md) | 外设/寄存器 | atmega328p | OTA/DFU/IAP 固件升级：UART IAP 升级 | ATmega328P 外设/寄存器速查表：UART IAP 升级（Arduino Nano V3 · R07-006） |
| [r07-atmega328p-periph-007.md](./r07-atmega328p-periph-007.md) | 外设/寄存器 | atmega328p | 分区表与启动布局：A/B 应用分区 | ATmega328P 外设/寄存器速查表：A/B 应用分区（ATmega328P-PU（DIP-28） · R07-007） |
| [r07-atmega328p-periph-008.md](./r07-atmega328p-periph-008.md) | 外设/寄存器 | atmega328p | 文件系统与掉电一致性：外置 Flash 坏块管理 | ATmega328P 外设/寄存器速查表：外置 Flash 坏块管理（ATmega328P-AU（TQFP-32） · R07-008） |
| [r07-atmega328p-periph-009.md](./r07-atmega328p-periph-009.md) | 外设/寄存器 | atmega328p | Flash 读写与擦除：XIP 与内存映射 | ATmega328P 外设/寄存器速查表：XIP 与内存映射（Pro Mini 3.3V/5V · R07-009） |
| [r07-atmega328p-periph-010.md](./r07-atmega328p-periph-010.md) | 外设/寄存器 | atmega328p | EEPROM/NVS 配置存储：EEPROM 键值与地址布局 | ATmega328P 外设/寄存器速查表：EEPROM 键值与地址布局（Arduino Uno R3 · R07-010） |
| [r07-atmega328p-periph-011.md](./r07-atmega328p-periph-011.md) | 外设/寄存器 | atmega328p | OTA/DFU/IAP 固件升级：Optiboot/DFU 双区 | ATmega328P 外设/寄存器速查表：Optiboot/DFU 双区（Arduino Nano V3 · R07-011） |
| [r07-atmega328p-periph-012.md](./r07-atmega328p-periph-012.md) | 外设/寄存器 | atmega328p | 分区表与启动布局：存储数据分区 | ATmega328P 外设/寄存器速查表：存储数据分区（ATmega328P-PU（DIP-28） · R07-012） |
| [r07-atmega328p-periph-013.md](./r07-atmega328p-periph-013.md) | 外设/寄存器 | atmega328p | 文件系统与掉电一致性：fsync 与原子 rename | ATmega328P 外设/寄存器速查表：fsync 与原子 rename（ATmega328P-AU（TQFP-32） · R07-013） |
| [r07-atmega328p-periph-014.md](./r07-atmega328p-periph-014.md) | 外设/寄存器 | atmega328p | Flash 读写与擦除：锁定位与读保护 | ATmega328P 外设/寄存器速查表：锁定位与读保护（Pro Mini 3.3V/5V · R07-014） |
| [r07-atmega328p-wiring-001.md](./r07-atmega328p-wiring-001.md) | 模块接线 | atmega328p | 文件系统与掉电一致性：临时文件写后替换 | ATmega328P 模块接线速查表：临时文件写后替换（ATmega328P-PU（DIP-28） · R07-001） |
| [r07-atmega328p-wiring-002.md](./r07-atmega328p-wiring-002.md) | 模块接线 | atmega328p | Flash 读写与擦除：双 Bank 交换与回滚 | ATmega328P 模块接线速查表：双 Bank 交换与回滚（ATmega328P-AU（TQFP-32） · R07-002） |
| [r07-atmega328p-wiring-003.md](./r07-atmega328p-wiring-003.md) | 模块接线 | atmega328p | EEPROM/NVS 配置存储：配置记录双备份与轮换 | ATmega328P 模块接线速查表：配置记录双备份与轮换（Pro Mini 3.3V/5V · R07-003） |
| [r07-atmega328p-wiring-004.md](./r07-atmega328p-wiring-004.md) | 模块接线 | atmega328p | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | ATmega328P 模块接线速查表：串口 Bootloader 升级（Arduino Uno R3 · R07-004） |
| [r07-atmega328p-wiring-005.md](./r07-atmega328p-wiring-005.md) | 模块接线 | atmega328p | 分区表与启动布局：链接脚本与 Flash 偏移 | ATmega328P 模块接线速查表：链接脚本与 Flash 偏移（Arduino Nano V3 · R07-005） |
| [r07-atmega328p-wiring-006.md](./r07-atmega328p-wiring-006.md) | 模块接线 | atmega328p | 文件系统与掉电一致性：目录项与掉电恢复 | ATmega328P 模块接线速查表：目录项与掉电恢复（ATmega328P-PU（DIP-28） · R07-006） |
| [r07-atmega328p-wiring-007.md](./r07-atmega328p-wiring-007.md) | 模块接线 | atmega328p | Flash 读写与擦除：坏块与寿命管理 | ATmega328P 模块接线速查表：坏块与寿命管理（ATmega328P-AU（TQFP-32） · R07-007） |
| [r07-atmega328p-wiring-008.md](./r07-atmega328p-wiring-008.md) | 模块接线 | atmega328p | EEPROM/NVS 配置存储：EEPROM 配置后端 | ATmega328P 模块接线速查表：EEPROM 配置后端（Pro Mini 3.3V/5V · R07-008） |
| [r07-atmega328p-toolchain-001.md](./r07-atmega328p-toolchain-001.md) | 工具链命令 | atmega328p | EEPROM/NVS 配置存储：EEPROM 写前更新策略 | ATmega328P 工具链命令速查表：EEPROM 写前更新策略（ATmega328P-AU（TQFP-32） · R07-001） |
| [r07-atmega328p-toolchain-002.md](./r07-atmega328p-toolchain-002.md) | 工具链命令 | atmega328p | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ATmega328P 工具链命令速查表：Bootloader 自身升级（Pro Mini 3.3V/5V · R07-002） |
| [r07-atmega328p-toolchain-003.md](./r07-atmega328p-toolchain-003.md) | 工具链命令 | atmega328p | 分区表与启动布局：参数页双备份 | ATmega328P 工具链命令速查表：参数页双备份（Arduino Uno R3 · R07-003） |
| [r07-atmega328p-toolchain-004.md](./r07-atmega328p-toolchain-004.md) | 工具链命令 | atmega328p | 文件系统与掉电一致性：外置存储初始化排查 | ATmega328P 工具链命令速查表：外置存储初始化排查（Arduino Nano V3 · R07-004） |
| [r07-atmega328p-toolchain-005.md](./r07-atmega328p-toolchain-005.md) | 工具链命令 | atmega328p | Flash 读写与擦除：SPI 时序与上拉 | ATmega328P 工具链命令速查表：SPI 时序与上拉（ATmega328P-PU（DIP-28） · R07-005） |
| [r07-atmega328p-toolchain-006.md](./r07-atmega328p-toolchain-006.md) | 工具链命令 | atmega328p | EEPROM/NVS 配置存储：掉电配置原子写 | ATmega328P 工具链命令速查表：掉电配置原子写（ATmega328P-AU（TQFP-32） · R07-006） |
| [r07-atmega328p-toolchain-007.md](./r07-atmega328p-toolchain-007.md) | 工具链命令 | atmega328p | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | ATmega328P 工具链命令速查表：升级状态机与断电恢复（Pro Mini 3.3V/5V · R07-007） |
| [r07-atmega328p-toolchain-008.md](./r07-atmega328p-toolchain-008.md) | 工具链命令 | atmega328p | 分区表与启动布局：扇区与分区边界对齐 | ATmega328P 工具链命令速查表：扇区与分区边界对齐（Arduino Uno R3 · R07-008） |
| [r07-atmega328p-toolchain-009.md](./r07-atmega328p-toolchain-009.md) | 工具链命令 | atmega328p | 文件系统与掉电一致性：空间不足与扩容 | ATmega328P 工具链命令速查表：空间不足与扩容（Arduino Nano V3 · R07-009） |
| [r07-atmega328p-toolchain-010.md](./r07-atmega328p-toolchain-010.md) | 工具链命令 | atmega328p | Flash 读写与擦除：片选与总线共享 | ATmega328P 工具链命令速查表：片选与总线共享（ATmega328P-PU（DIP-28） · R07-010） |
| [r07-atmega328p-error-001.md](./r07-atmega328p-error-001.md) | 错误码 | atmega328p | 分区表与启动布局：分区标签命名 | ATmega328P 错误码速查表：分区标签命名（Pro Mini 3.3V/5V · R07-001） |
| [r07-atmega328p-error-002.md](./r07-atmega328p-error-002.md) | 错误码 | atmega328p | 文件系统与掉电一致性：磨损均衡与块分配 | ATmega328P 错误码速查表：磨损均衡与块分配（Arduino Uno R3 · R07-002） |
| [r07-atmega328p-error-003.md](./r07-atmega328p-error-003.md) | 错误码 | atmega328p | Flash 读写与擦除：容量识别与 0x9F 命令 | ATmega328P 错误码速查表：容量识别与 0x9F 命令（Arduino Nano V3 · R07-003） |
| [r07-atmega328p-error-004.md](./r07-atmega328p-error-004.md) | 错误码 | atmega328p | EEPROM/NVS 配置存储：配置版本迁移 | ATmega328P 错误码速查表：配置版本迁移（ATmega328P-PU（DIP-28） · R07-004） |
| [r07-atmega328p-error-005.md](./r07-atmega328p-error-005.md) | 错误码 | atmega328p | OTA/DFU/IAP 固件升级：升级前后配置保留 | ATmega328P 错误码速查表：升级前后配置保留（ATmega328P-AU（TQFP-32） · R07-005） |
| [r07-atmega328p-error-006.md](./r07-atmega328p-error-006.md) | 错误码 | atmega328p | 分区表与启动布局：分区容量计算 | ATmega328P 错误码速查表：分区容量计算（Pro Mini 3.3V/5V · R07-006） |
| [r07-atmega328p-error-007.md](./r07-atmega328p-error-007.md) | 错误码 | atmega328p | 文件系统与掉电一致性：文件系统块大小 | ATmega328P 错误码速查表：文件系统块大小（Arduino Uno R3 · R07-007） |
| [r07-atmega328p-api-001.md](./r07-atmega328p-api-001.md) | API 对照 | atmega328p | Flash 读写与擦除：Flash 寿命与数据保持 | ATmega328P API 对照速查表：Flash 寿命与数据保持（Arduino Uno R3 · R07-001） |
| [r07-atmega328p-api-002.md](./r07-atmega328p-api-002.md) | API 对照 | atmega328p | EEPROM/NVS 配置存储：配置区对齐与填充 | ATmega328P API 对照速查表：配置区对齐与填充（Arduino Nano V3 · R07-002） |
| [r07-atmega328p-api-003.md](./r07-atmega328p-api-003.md) | API 对照 | atmega328p | OTA/DFU/IAP 固件升级：升级日志与上报 | ATmega328P API 对照速查表：升级日志与上报（ATmega328P-PU（DIP-28） · R07-003） |
| [r07-atmega328p-api-004.md](./r07-atmega328p-api-004.md) | API 对照 | atmega328p | 分区表与启动布局：FATFS 分区对齐 | ATmega328P API 对照速查表：FATFS 分区对齐（ATmega328P-AU（TQFP-32） · R07-004） |
| [r07-atmega328p-api-005.md](./r07-atmega328p-api-005.md) | API 对照 | atmega328p | 文件系统与掉电一致性：文件系统日志模式 | ATmega328P API 对照速查表：文件系统日志模式（Pro Mini 3.3V/5V · R07-005） |
| [r07-atmega328p-api-006.md](./r07-atmega328p-api-006.md) | API 对照 | atmega328p | Flash 读写与擦除：外部 Flash 供电与去耦 | ATmega328P API 对照速查表：外部 Flash 供电与去耦（Arduino Uno R3 · R07-006） |
| [r07-atmega328p-api-007.md](./r07-atmega328p-api-007.md) | API 对照 | atmega328p | EEPROM/NVS 配置存储：熔丝位与锁定位 | ATmega328P API 对照速查表：熔丝位与锁定位（Arduino Nano V3 · R07-007） |
| [r07-atmega328p-porting-001.md](./r07-atmega328p-porting-001.md) | 移植/验证 | atmega328p | OTA/DFU/IAP 固件升级：密文固件与解密 | ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P——密文固件与解密（ATmega32U4 → ATmega328P · R07-001） |
| [r07-atmega328p-porting-002.md](./r07-atmega328p-porting-002.md) | 移植/验证 | atmega328p | 分区表与启动布局：链接脚本与段布局 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——链接脚本与段布局（ATmega2560 → ATmega328P · R07-002） |
| [r07-atmega328p-porting-003.md](./r07-atmega328p-porting-003.md) | 移植/验证 | atmega328p | 文件系统与掉电一致性：分区格式化 | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区格式化（STM32F1 → ATmega328P · R07-003） |
| [r07-atmega328p-porting-004.md](./r07-atmega328p-porting-004.md) | 移植/验证 | atmega328p | Flash 读写与擦除：量产烧录与校验 | ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——量产烧录与校验（其他 AVR → ATmega328P · R07-004） |
| [r07-atmega328p-porting-005.md](./r07-atmega328p-porting-005.md) | 移植/验证 | atmega328p | EEPROM/NVS 配置存储：配置回滚与默认值 | ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——配置回滚与默认值（AVR 工具链/熔丝/ISP → ATmega328P · R07-005） |
| [r07-atmega328p-porting-006.md](./r07-atmega328p-porting-006.md) | 移植/验证 | atmega328p | OTA/DFU/IAP 固件升级：升级失败自动回退 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——升级失败自动回退（ATmega2560 → ATmega328P · R07-006） |
| [r07-atmega328p-porting-007.md](./r07-atmega328p-porting-007.md) | 移植/验证 | atmega328p | 分区表与启动布局：外置 Flash 分区表 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——外置 Flash 分区表（ATmega2560 → ATmega328P · R07-007） |
| [r07-atmega32u4-pinout-001.md](./r07-atmega32u4-pinout-001.md) | 引脚映射 | atmega32u4 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ATmega32U4 引脚映射速查表：SPI NOR 读 JEDEC ID（Arduino Leonardo · R07-001） |
| [r07-atmega32u4-pinout-002.md](./r07-atmega32u4-pinout-002.md) | 引脚映射 | atmega32u4 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | ATmega32U4 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino Micro · R07-002） |
| [r07-atmega32u4-pinout-003.md](./r07-atmega32u4-pinout-003.md) | 引脚映射 | atmega32u4 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ATmega32U4 引脚映射速查表：A/B 双分区 OTA（Pro Micro 5V/16MHz · R07-003） |
| [r07-atmega32u4-pinout-004.md](./r07-atmega32u4-pinout-004.md) | 引脚映射 | atmega32u4 | 分区表与启动布局：Flash/Boot 区地址布局 | ATmega32U4 引脚映射速查表：Flash/Boot 区地址布局（ATmega32U4-AU（TQFP-44） · R07-004） |
| [r07-atmega32u4-pinout-005.md](./r07-atmega32u4-pinout-005.md) | 引脚映射 | atmega32u4 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ATmega32U4 引脚映射速查表：LittleFS 挂载与恢复（ATmega32U4-MU（QFN-44） · R07-005） |
| [r07-atmega32u4-pinout-006.md](./r07-atmega32u4-pinout-006.md) | 引脚映射 | atmega32u4 | Flash 读写与擦除：QSPI 四线模式与模式位 | ATmega32U4 引脚映射速查表：QSPI 四线模式与模式位（Arduino Leonardo · R07-006） |
| [r07-atmega32u4-pinout-007.md](./r07-atmega32u4-pinout-007.md) | 引脚映射 | atmega32u4 | EEPROM/NVS 配置存储：ACK 轮询与超时 | ATmega32U4 引脚映射速查表：ACK 轮询与超时（Arduino Micro · R07-007） |
| [r07-atmega32u4-pinout-008.md](./r07-atmega32u4-pinout-008.md) | 引脚映射 | atmega32u4 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ATmega32U4 引脚映射速查表：OTA 回滚与确认标志（Pro Micro 5V/16MHz · R07-008） |
| [r07-atmega32u4-pinout-009.md](./r07-atmega32u4-pinout-009.md) | 引脚映射 | atmega32u4 | 分区表与启动布局：应用/Boot/参数页布局 | ATmega32U4 引脚映射速查表：应用/Boot/参数页布局（ATmega32U4-AU（TQFP-44） · R07-009） |
| [r07-atmega32u4-periph-001.md](./r07-atmega32u4-periph-001.md) | 外设/寄存器 | atmega32u4 | OTA/DFU/IAP 固件升级：USB DFU 升级 | ATmega32U4 外设/寄存器速查表：USB DFU 升级（Arduino Micro · R07-001） |
| [r07-atmega32u4-periph-002.md](./r07-atmega32u4-periph-002.md) | 外设/寄存器 | atmega32u4 | 分区表与启动布局：复位向量与 Boot 标志 | ATmega32U4 外设/寄存器速查表：复位向量与 Boot 标志（Pro Micro 5V/16MHz · R07-002） |
| [r07-atmega32u4-periph-003.md](./r07-atmega32u4-periph-003.md) | 外设/寄存器 | atmega32u4 | 文件系统与掉电一致性：只读固件镜像 | ATmega32U4 外设/寄存器速查表：只读固件镜像（ATmega32U4-AU（TQFP-44） · R07-003） |
| [r07-atmega32u4-periph-004.md](./r07-atmega32u4-periph-004.md) | 外设/寄存器 | atmega32u4 | Flash 读写与擦除：写保护与状态寄存器 | ATmega32U4 外设/寄存器速查表：写保护与状态寄存器（ATmega32U4-MU（QFN-44） · R07-004） |
| [r07-atmega32u4-periph-005.md](./r07-atmega32u4-periph-005.md) | 外设/寄存器 | atmega32u4 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ATmega32U4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Leonardo · R07-005） |
| [r07-atmega32u4-periph-006.md](./r07-atmega32u4-periph-006.md) | 外设/寄存器 | atmega32u4 | OTA/DFU/IAP 固件升级：UART IAP 升级 | ATmega32U4 外设/寄存器速查表：UART IAP 升级（Arduino Micro · R07-006） |
| [r07-atmega32u4-periph-007.md](./r07-atmega32u4-periph-007.md) | 外设/寄存器 | atmega32u4 | 分区表与启动布局：A/B 应用分区 | ATmega32U4 外设/寄存器速查表：A/B 应用分区（Pro Micro 5V/16MHz · R07-007） |
| [r07-atmega32u4-periph-008.md](./r07-atmega32u4-periph-008.md) | 外设/寄存器 | atmega32u4 | 文件系统与掉电一致性：外置 Flash 坏块管理 | ATmega32U4 外设/寄存器速查表：外置 Flash 坏块管理（ATmega32U4-AU（TQFP-44） · R07-008） |
| [r07-atmega32u4-wiring-001.md](./r07-atmega32u4-wiring-001.md) | 模块接线 | atmega32u4 | 文件系统与掉电一致性：临时文件写后替换 | ATmega32U4 模块接线速查表：临时文件写后替换（Pro Micro 5V/16MHz · R07-001） |
| [r07-atmega32u4-wiring-002.md](./r07-atmega32u4-wiring-002.md) | 模块接线 | atmega32u4 | Flash 读写与擦除：双 Bank 交换与回滚 | ATmega32U4 模块接线速查表：双 Bank 交换与回滚（ATmega32U4-AU（TQFP-44） · R07-002） |
| [r07-atmega32u4-wiring-003.md](./r07-atmega32u4-wiring-003.md) | 模块接线 | atmega32u4 | EEPROM/NVS 配置存储：配置记录双备份与轮换 | ATmega32U4 模块接线速查表：配置记录双备份与轮换（ATmega32U4-MU（QFN-44） · R07-003） |
| [r07-atmega32u4-wiring-004.md](./r07-atmega32u4-wiring-004.md) | 模块接线 | atmega32u4 | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | ATmega32U4 模块接线速查表：串口 Bootloader 升级（Arduino Leonardo · R07-004） |
| [r07-atmega32u4-wiring-005.md](./r07-atmega32u4-wiring-005.md) | 模块接线 | atmega32u4 | 分区表与启动布局：链接脚本与 Flash 偏移 | ATmega32U4 模块接线速查表：链接脚本与 Flash 偏移（Arduino Micro · R07-005） |
| [r07-atmega32u4-toolchain-001.md](./r07-atmega32u4-toolchain-001.md) | 工具链命令 | atmega32u4 | EEPROM/NVS 配置存储：EEPROM 写前更新策略 | ATmega32U4 工具链命令速查表：EEPROM 写前更新策略（ATmega32U4-AU（TQFP-44） · R07-001） |
| [r07-atmega32u4-toolchain-002.md](./r07-atmega32u4-toolchain-002.md) | 工具链命令 | atmega32u4 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ATmega32U4 工具链命令速查表：Bootloader 自身升级（ATmega32U4-MU（QFN-44） · R07-002） |
| [r07-atmega32u4-toolchain-003.md](./r07-atmega32u4-toolchain-003.md) | 工具链命令 | atmega32u4 | 分区表与启动布局：参数页双备份 | ATmega32U4 工具链命令速查表：参数页双备份（Arduino Leonardo · R07-003） |
| [r07-atmega32u4-toolchain-004.md](./r07-atmega32u4-toolchain-004.md) | 工具链命令 | atmega32u4 | 文件系统与掉电一致性：外置存储初始化排查 | ATmega32U4 工具链命令速查表：外置存储初始化排查（Arduino Micro · R07-004） |
| [r07-atmega32u4-toolchain-005.md](./r07-atmega32u4-toolchain-005.md) | 工具链命令 | atmega32u4 | Flash 读写与擦除：SPI 时序与上拉 | ATmega32U4 工具链命令速查表：SPI 时序与上拉（Pro Micro 5V/16MHz · R07-005） |
| [r07-atmega32u4-toolchain-006.md](./r07-atmega32u4-toolchain-006.md) | 工具链命令 | atmega32u4 | EEPROM/NVS 配置存储：掉电配置原子写 | ATmega32U4 工具链命令速查表：掉电配置原子写（ATmega32U4-AU（TQFP-44） · R07-006） |
| [r07-atmega32u4-error-001.md](./r07-atmega32u4-error-001.md) | 错误码 | atmega32u4 | 分区表与启动布局：分区标签命名 | ATmega32U4 错误码速查表：分区标签命名（ATmega32U4-MU（QFN-44） · R07-001） |
| [r07-atmega32u4-error-002.md](./r07-atmega32u4-error-002.md) | 错误码 | atmega32u4 | 文件系统与掉电一致性：磨损均衡与块分配 | ATmega32U4 错误码速查表：磨损均衡与块分配（Arduino Leonardo · R07-002） |
| [r07-atmega32u4-error-003.md](./r07-atmega32u4-error-003.md) | 错误码 | atmega32u4 | Flash 读写与擦除：容量识别与 0x9F 命令 | ATmega32U4 错误码速查表：容量识别与 0x9F 命令（Arduino Micro · R07-003） |
| [r07-atmega32u4-error-004.md](./r07-atmega32u4-error-004.md) | 错误码 | atmega32u4 | EEPROM/NVS 配置存储：配置版本迁移 | ATmega32U4 错误码速查表：配置版本迁移（Pro Micro 5V/16MHz · R07-004） |
| [r07-atmega32u4-api-001.md](./r07-atmega32u4-api-001.md) | API 对照 | atmega32u4 | Flash 读写与擦除：Flash 寿命与数据保持 | ATmega32U4 API 对照速查表：Flash 寿命与数据保持（Arduino Leonardo · R07-001） |
| [r07-atmega32u4-api-002.md](./r07-atmega32u4-api-002.md) | API 对照 | atmega32u4 | EEPROM/NVS 配置存储：配置区对齐与填充 | ATmega32U4 API 对照速查表：配置区对齐与填充（Arduino Micro · R07-002） |
| [r07-atmega32u4-api-003.md](./r07-atmega32u4-api-003.md) | API 对照 | atmega32u4 | OTA/DFU/IAP 固件升级：升级日志与上报 | ATmega32U4 API 对照速查表：升级日志与上报（Pro Micro 5V/16MHz · R07-003） |
| [r07-atmega32u4-api-004.md](./r07-atmega32u4-api-004.md) | API 对照 | atmega32u4 | 分区表与启动布局：FATFS 分区对齐 | ATmega32U4 API 对照速查表：FATFS 分区对齐（ATmega32U4-AU（TQFP-44） · R07-004） |
| [r07-atmega32u4-porting-001.md](./r07-atmega32u4-porting-001.md) | 移植/验证 | atmega32u4 | OTA/DFU/IAP 固件升级：密文固件与解密 | ATmega32U4 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega32U4——密文固件与解密（AVR 工具链/熔丝/ISP → ATmega32U4 · R07-001） |
| [r07-atmega32u4-porting-002.md](./r07-atmega32u4-porting-002.md) | 移植/验证 | atmega32u4 | 分区表与启动布局：链接脚本与段布局 | ATmega32U4 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega32U4——链接脚本与段布局（AVR 工具链/熔丝/ISP → ATmega32U4 · R07-002） |
| [r07-atmega32u4-porting-003.md](./r07-atmega32u4-porting-003.md) | 移植/验证 | atmega32u4 | 文件系统与掉电一致性：分区格式化 | ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——分区格式化（ATmega328P → ATmega32U4 · R07-003） |
| [r07-atmega32u4-porting-004.md](./r07-atmega32u4-porting-004.md) | 移植/验证 | atmega32u4 | Flash 读写与擦除：量产烧录与校验 | ATmega32U4 移植/验证速查表：从 ATmega2560 迁到 ATmega32U4——量产烧录与校验（ATmega2560 → ATmega32U4 · R07-004） |
| [r07-attiny-pinout-001.md](./r07-attiny-pinout-001.md) | 引脚映射 | attiny | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ATtiny 引脚映射速查表：SPI NOR 读 JEDEC ID（ATtiny85-20PU · R07-001） |
| [r07-attiny-pinout-002.md](./r07-attiny-pinout-002.md) | 引脚映射 | attiny | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | ATtiny 引脚映射速查表：AT24C 外置 EEPROM 页写（ATtiny84A · R07-002） |
| [r07-attiny-pinout-003.md](./r07-attiny-pinout-003.md) | 引脚映射 | attiny | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ATtiny 引脚映射速查表：A/B 双分区 OTA（ATtiny25/45/85 · R07-003） |
| [r07-attiny-pinout-004.md](./r07-attiny-pinout-004.md) | 引脚映射 | attiny | 分区表与启动布局：Flash/Boot 区地址布局 | ATtiny 引脚映射速查表：Flash/Boot 区地址布局（ATtiny1616（tinyAVR 1-series） · R07-004） |
| [r07-attiny-pinout-005.md](./r07-attiny-pinout-005.md) | 引脚映射 | attiny | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ATtiny 引脚映射速查表：LittleFS 挂载与恢复（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-005） |
| [r07-attiny-pinout-006.md](./r07-attiny-pinout-006.md) | 引脚映射 | attiny | Flash 读写与擦除：QSPI 四线模式与模式位 | ATtiny 引脚映射速查表：QSPI 四线模式与模式位（ATtiny85-20PU · R07-006） |
| [r07-attiny-pinout-007.md](./r07-attiny-pinout-007.md) | 引脚映射 | attiny | EEPROM/NVS 配置存储：ACK 轮询与超时 | ATtiny 引脚映射速查表：ACK 轮询与超时（ATtiny84A · R07-007） |
| [r07-attiny-pinout-008.md](./r07-attiny-pinout-008.md) | 引脚映射 | attiny | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ATtiny 引脚映射速查表：OTA 回滚与确认标志（ATtiny25/45/85 · R07-008） |
| [r07-attiny-pinout-009.md](./r07-attiny-pinout-009.md) | 引脚映射 | attiny | 分区表与启动布局：应用/Boot/参数页布局 | ATtiny 引脚映射速查表：应用/Boot/参数页布局（ATtiny1616（tinyAVR 1-series） · R07-009） |
| [r07-attiny-pinout-010.md](./r07-attiny-pinout-010.md) | 引脚映射 | attiny | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | ATtiny 引脚映射速查表：Petit FatFs 与 LittleFS 选型（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-010） |
| [r07-attiny-pinout-011.md](./r07-attiny-pinout-011.md) | 引脚映射 | attiny | Flash 读写与擦除：擦除粒度与页编程 | ATtiny 引脚映射速查表：擦除粒度与页编程（ATtiny85-20PU · R07-011） |
| [r07-attiny-periph-001.md](./r07-attiny-periph-001.md) | 外设/寄存器 | attiny | OTA/DFU/IAP 固件升级：USB DFU 升级 | ATtiny 外设/寄存器速查表：USB DFU 升级（ATtiny84A · R07-001） |
| [r07-attiny-periph-002.md](./r07-attiny-periph-002.md) | 外设/寄存器 | attiny | 分区表与启动布局：复位向量与 Boot 标志 | ATtiny 外设/寄存器速查表：复位向量与 Boot 标志（ATtiny25/45/85 · R07-002） |
| [r07-attiny-periph-003.md](./r07-attiny-periph-003.md) | 外设/寄存器 | attiny | 文件系统与掉电一致性：只读固件镜像 | ATtiny 外设/寄存器速查表：只读固件镜像（ATtiny1616（tinyAVR 1-series） · R07-003） |
| [r07-attiny-periph-004.md](./r07-attiny-periph-004.md) | 外设/寄存器 | attiny | Flash 读写与擦除：写保护与状态寄存器 | ATtiny 外设/寄存器速查表：写保护与状态寄存器（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-004） |
| [r07-attiny-periph-005.md](./r07-attiny-periph-005.md) | 外设/寄存器 | attiny | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ATtiny 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ATtiny85-20PU · R07-005） |
| [r07-attiny-periph-006.md](./r07-attiny-periph-006.md) | 外设/寄存器 | attiny | OTA/DFU/IAP 固件升级：UART IAP 升级 | ATtiny 外设/寄存器速查表：UART IAP 升级（ATtiny84A · R07-006） |
| [r07-attiny-periph-007.md](./r07-attiny-periph-007.md) | 外设/寄存器 | attiny | 分区表与启动布局：A/B 应用分区 | ATtiny 外设/寄存器速查表：A/B 应用分区（ATtiny25/45/85 · R07-007） |
| [r07-attiny-periph-008.md](./r07-attiny-periph-008.md) | 外设/寄存器 | attiny | 文件系统与掉电一致性：外置 Flash 坏块管理 | ATtiny 外设/寄存器速查表：外置 Flash 坏块管理（ATtiny1616（tinyAVR 1-series） · R07-008） |
| [r07-attiny-periph-009.md](./r07-attiny-periph-009.md) | 外设/寄存器 | attiny | Flash 读写与擦除：XIP 与内存映射 | ATtiny 外设/寄存器速查表：XIP 与内存映射（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-009） |
| [r07-attiny-wiring-001.md](./r07-attiny-wiring-001.md) | 模块接线 | attiny | 文件系统与掉电一致性：临时文件写后替换 | ATtiny 模块接线速查表：临时文件写后替换（ATtiny25/45/85 · R07-001） |
| [r07-attiny-wiring-002.md](./r07-attiny-wiring-002.md) | 模块接线 | attiny | Flash 读写与擦除：双 Bank 交换与回滚 | ATtiny 模块接线速查表：双 Bank 交换与回滚（ATtiny1616（tinyAVR 1-series） · R07-002） |
| [r07-attiny-wiring-003.md](./r07-attiny-wiring-003.md) | 模块接线 | attiny | EEPROM/NVS 配置存储：配置记录双备份与轮换 | ATtiny 模块接线速查表：配置记录双备份与轮换（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-003） |
| [r07-attiny-wiring-004.md](./r07-attiny-wiring-004.md) | 模块接线 | attiny | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | ATtiny 模块接线速查表：串口 Bootloader 升级（ATtiny85-20PU · R07-004） |
| [r07-attiny-wiring-005.md](./r07-attiny-wiring-005.md) | 模块接线 | attiny | 分区表与启动布局：链接脚本与 Flash 偏移 | ATtiny 模块接线速查表：链接脚本与 Flash 偏移（ATtiny84A · R07-005） |
| [r07-attiny-toolchain-001.md](./r07-attiny-toolchain-001.md) | 工具链命令 | attiny | EEPROM/NVS 配置存储：EEPROM 写前更新策略 | ATtiny 工具链命令速查表：EEPROM 写前更新策略（ATtiny1616（tinyAVR 1-series） · R07-001） |
| [r07-attiny-toolchain-002.md](./r07-attiny-toolchain-002.md) | 工具链命令 | attiny | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ATtiny 工具链命令速查表：Bootloader 自身升级（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-002） |
| [r07-attiny-toolchain-003.md](./r07-attiny-toolchain-003.md) | 工具链命令 | attiny | 分区表与启动布局：参数页双备份 | ATtiny 工具链命令速查表：参数页双备份（ATtiny85-20PU · R07-003） |
| [r07-attiny-toolchain-004.md](./r07-attiny-toolchain-004.md) | 工具链命令 | attiny | 文件系统与掉电一致性：外置存储初始化排查 | ATtiny 工具链命令速查表：外置存储初始化排查（ATtiny84A · R07-004） |
| [r07-attiny-toolchain-005.md](./r07-attiny-toolchain-005.md) | 工具链命令 | attiny | Flash 读写与擦除：SPI 时序与上拉 | ATtiny 工具链命令速查表：SPI 时序与上拉（ATtiny25/45/85 · R07-005） |
| [r07-attiny-toolchain-006.md](./r07-attiny-toolchain-006.md) | 工具链命令 | attiny | EEPROM/NVS 配置存储：掉电配置原子写 | ATtiny 工具链命令速查表：掉电配置原子写（ATtiny1616（tinyAVR 1-series） · R07-006） |
| [r07-attiny-toolchain-007.md](./r07-attiny-toolchain-007.md) | 工具链命令 | attiny | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | ATtiny 工具链命令速查表：升级状态机与断电恢复（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-007） |
| [r07-attiny-error-001.md](./r07-attiny-error-001.md) | 错误码 | attiny | 分区表与启动布局：分区标签命名 | ATtiny 错误码速查表：分区标签命名（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-001） |
| [r07-attiny-error-002.md](./r07-attiny-error-002.md) | 错误码 | attiny | 文件系统与掉电一致性：磨损均衡与块分配 | ATtiny 错误码速查表：磨损均衡与块分配（ATtiny85-20PU · R07-002） |
| [r07-attiny-error-003.md](./r07-attiny-error-003.md) | 错误码 | attiny | Flash 读写与擦除：容量识别与 0x9F 命令 | ATtiny 错误码速查表：容量识别与 0x9F 命令（ATtiny84A · R07-003） |
| [r07-attiny-error-004.md](./r07-attiny-error-004.md) | 错误码 | attiny | EEPROM/NVS 配置存储：配置版本迁移 | ATtiny 错误码速查表：配置版本迁移（ATtiny25/45/85 · R07-004） |
| [r07-attiny-api-001.md](./r07-attiny-api-001.md) | API 对照 | attiny | Flash 读写与擦除：Flash 寿命与数据保持 | ATtiny API 对照速查表：Flash 寿命与数据保持（ATtiny85-20PU · R07-001） |
| [r07-attiny-api-002.md](./r07-attiny-api-002.md) | API 对照 | attiny | EEPROM/NVS 配置存储：配置区对齐与填充 | ATtiny API 对照速查表：配置区对齐与填充（ATtiny84A · R07-002） |
| [r07-attiny-api-003.md](./r07-attiny-api-003.md) | API 对照 | attiny | OTA/DFU/IAP 固件升级：升级日志与上报 | ATtiny API 对照速查表：升级日志与上报（ATtiny25/45/85 · R07-003） |
| [r07-attiny-api-004.md](./r07-attiny-api-004.md) | API 对照 | attiny | 分区表与启动布局：FATFS 分区对齐 | ATtiny API 对照速查表：FATFS 分区对齐（ATtiny1616（tinyAVR 1-series） · R07-004） |
| [r07-attiny-porting-001.md](./r07-attiny-porting-001.md) | 移植/验证 | attiny | OTA/DFU/IAP 固件升级：密文固件与解密 | ATtiny 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATtiny——密文固件与解密（AVR 工具链/熔丝/ISP → ATtiny · R07-001） |
| [r07-attiny-porting-002.md](./r07-attiny-porting-002.md) | 移植/验证 | attiny | 分区表与启动布局：链接脚本与段布局 | ATtiny 移植/验证速查表：从 ATmega2560 迁到 ATtiny——链接脚本与段布局（ATmega2560 → ATtiny · R07-002） |
| [r07-attiny-porting-003.md](./r07-attiny-porting-003.md) | 移植/验证 | attiny | 文件系统与掉电一致性：分区格式化 | ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——分区格式化（ATmega32U4 → ATtiny · R07-003） |
| [r07-attiny-porting-004.md](./r07-attiny-porting-004.md) | 移植/验证 | attiny | Flash 读写与擦除：量产烧录与校验 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——量产烧录与校验（ATmega328P → ATtiny · R07-004） |
| [r07-attiny-porting-005.md](./r07-attiny-porting-005.md) | 移植/验证 | attiny | EEPROM/NVS 配置存储：配置回滚与默认值 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——配置回滚与默认值（ATmega328P → ATtiny · R07-005） |
| [r07-avr-other-pinout-001.md](./r07-avr-other-pinout-001.md) | 引脚映射 | avr-other | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 其他 AVR 引脚映射速查表：SPI NOR 读 JEDEC ID（ATmega168PA · R07-001） |
| [r07-avr-other-pinout-002.md](./r07-avr-other-pinout-002.md) | 引脚映射 | avr-other | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 其他 AVR 引脚映射速查表：AT24C 外置 EEPROM 页写（ATmega1284P · R07-002） |
| [r07-avr-other-pinout-003.md](./r07-avr-other-pinout-003.md) | 引脚映射 | avr-other | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 其他 AVR 引脚映射速查表：A/B 双分区 OTA（ATmega4809（megaAVR 0-series） · R07-003） |
| [r07-avr-other-pinout-004.md](./r07-avr-other-pinout-004.md) | 引脚映射 | avr-other | 分区表与启动布局：Flash/Boot 区地址布局 | 其他 AVR 引脚映射速查表：Flash/Boot 区地址布局（AT90USB1286 · R07-004） |
| [r07-avr-other-pinout-005.md](./r07-avr-other-pinout-005.md) | 引脚映射 | avr-other | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 其他 AVR 引脚映射速查表：LittleFS 挂载与恢复（ATmega128A · R07-005） |
| [r07-avr-other-pinout-006.md](./r07-avr-other-pinout-006.md) | 引脚映射 | avr-other | Flash 读写与擦除：QSPI 四线模式与模式位 | 其他 AVR 引脚映射速查表：QSPI 四线模式与模式位（ATtiny412 · R07-006） |
| [r07-avr-other-pinout-007.md](./r07-avr-other-pinout-007.md) | 引脚映射 | avr-other | EEPROM/NVS 配置存储：ACK 轮询与超时 | 其他 AVR 引脚映射速查表：ACK 轮询与超时（ATmega168PA · R07-007） |
| [r07-avr-other-pinout-008.md](./r07-avr-other-pinout-008.md) | 引脚映射 | avr-other | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 其他 AVR 引脚映射速查表：OTA 回滚与确认标志（ATmega1284P · R07-008） |
| [r07-avr-other-pinout-009.md](./r07-avr-other-pinout-009.md) | 引脚映射 | avr-other | 分区表与启动布局：应用/Boot/参数页布局 | 其他 AVR 引脚映射速查表：应用/Boot/参数页布局（ATmega4809（megaAVR 0-series） · R07-009） |
| [r07-avr-other-pinout-010.md](./r07-avr-other-pinout-010.md) | 引脚映射 | avr-other | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | 其他 AVR 引脚映射速查表：Petit FatFs 与 LittleFS 选型（AT90USB1286 · R07-010） |
| [r07-avr-other-pinout-011.md](./r07-avr-other-pinout-011.md) | 引脚映射 | avr-other | Flash 读写与擦除：擦除粒度与页编程 | 其他 AVR 引脚映射速查表：擦除粒度与页编程（ATmega128A · R07-011） |
| [r07-avr-other-pinout-012.md](./r07-avr-other-pinout-012.md) | 引脚映射 | avr-other | EEPROM/NVS 配置存储：WP 写保护引脚 | 其他 AVR 引脚映射速查表：WP 写保护引脚（ATtiny412 · R07-012） |
| [r07-avr-other-pinout-013.md](./r07-avr-other-pinout-013.md) | 引脚映射 | avr-other | OTA/DFU/IAP 固件升级：固件签名验证 | 其他 AVR 引脚映射速查表：固件签名验证（ATmega168PA · R07-013） |
| [r07-avr-other-pinout-014.md](./r07-avr-other-pinout-014.md) | 引脚映射 | avr-other | 分区表与启动布局：参数页与校准区 | 其他 AVR 引脚映射速查表：参数页与校准区（ATmega1284P · R07-014） |
| [r07-avr-other-periph-001.md](./r07-avr-other-periph-001.md) | 外设/寄存器 | avr-other | OTA/DFU/IAP 固件升级：USB DFU 升级 | 其他 AVR 外设/寄存器速查表：USB DFU 升级（ATmega1284P · R07-001） |
| [r07-avr-other-periph-002.md](./r07-avr-other-periph-002.md) | 外设/寄存器 | avr-other | 分区表与启动布局：复位向量与 Boot 标志 | 其他 AVR 外设/寄存器速查表：复位向量与 Boot 标志（ATmega4809（megaAVR 0-series） · R07-002） |
| [r07-avr-other-periph-003.md](./r07-avr-other-periph-003.md) | 外设/寄存器 | avr-other | 文件系统与掉电一致性：只读固件镜像 | 其他 AVR 外设/寄存器速查表：只读固件镜像（AT90USB1286 · R07-003） |
| [r07-avr-other-periph-004.md](./r07-avr-other-periph-004.md) | 外设/寄存器 | avr-other | Flash 读写与擦除：写保护与状态寄存器 | 其他 AVR 外设/寄存器速查表：写保护与状态寄存器（ATmega128A · R07-004） |
| [r07-avr-other-periph-005.md](./r07-avr-other-periph-005.md) | 外设/寄存器 | avr-other | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 其他 AVR 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ATtiny412 · R07-005） |
| [r07-avr-other-periph-006.md](./r07-avr-other-periph-006.md) | 外设/寄存器 | avr-other | OTA/DFU/IAP 固件升级：UART IAP 升级 | 其他 AVR 外设/寄存器速查表：UART IAP 升级（ATmega168PA · R07-006） |
| [r07-avr-other-periph-007.md](./r07-avr-other-periph-007.md) | 外设/寄存器 | avr-other | 分区表与启动布局：A/B 应用分区 | 其他 AVR 外设/寄存器速查表：A/B 应用分区（ATmega1284P · R07-007） |
| [r07-avr-other-periph-008.md](./r07-avr-other-periph-008.md) | 外设/寄存器 | avr-other | 文件系统与掉电一致性：外置 Flash 坏块管理 | 其他 AVR 外设/寄存器速查表：外置 Flash 坏块管理（ATmega4809（megaAVR 0-series） · R07-008） |
| [r07-avr-other-periph-009.md](./r07-avr-other-periph-009.md) | 外设/寄存器 | avr-other | Flash 读写与擦除：XIP 与内存映射 | 其他 AVR 外设/寄存器速查表：XIP 与内存映射（AT90USB1286 · R07-009） |
| [r07-avr-other-periph-010.md](./r07-avr-other-periph-010.md) | 外设/寄存器 | avr-other | EEPROM/NVS 配置存储：EEPROM 键值与地址布局 | 其他 AVR 外设/寄存器速查表：EEPROM 键值与地址布局（ATmega128A · R07-010） |
| [r07-avr-other-periph-011.md](./r07-avr-other-periph-011.md) | 外设/寄存器 | avr-other | OTA/DFU/IAP 固件升级：Optiboot/DFU 双区 | 其他 AVR 外设/寄存器速查表：Optiboot/DFU 双区（ATtiny412 · R07-011） |
| [r07-avr-other-periph-012.md](./r07-avr-other-periph-012.md) | 外设/寄存器 | avr-other | 分区表与启动布局：存储数据分区 | 其他 AVR 外设/寄存器速查表：存储数据分区（ATmega168PA · R07-012） |
| [r07-avr-other-wiring-001.md](./r07-avr-other-wiring-001.md) | 模块接线 | avr-other | 文件系统与掉电一致性：临时文件写后替换 | 其他 AVR 模块接线速查表：临时文件写后替换（ATmega4809（megaAVR 0-series） · R07-001） |
| [r07-avr-other-wiring-002.md](./r07-avr-other-wiring-002.md) | 模块接线 | avr-other | Flash 读写与擦除：双 Bank 交换与回滚 | 其他 AVR 模块接线速查表：双 Bank 交换与回滚（AT90USB1286 · R07-002） |
| [r07-avr-other-wiring-003.md](./r07-avr-other-wiring-003.md) | 模块接线 | avr-other | EEPROM/NVS 配置存储：配置记录双备份与轮换 | 其他 AVR 模块接线速查表：配置记录双备份与轮换（ATmega128A · R07-003） |
| [r07-avr-other-wiring-004.md](./r07-avr-other-wiring-004.md) | 模块接线 | avr-other | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | 其他 AVR 模块接线速查表：串口 Bootloader 升级（ATtiny412 · R07-004） |
| [r07-avr-other-wiring-005.md](./r07-avr-other-wiring-005.md) | 模块接线 | avr-other | 分区表与启动布局：链接脚本与 Flash 偏移 | 其他 AVR 模块接线速查表：链接脚本与 Flash 偏移（ATmega168PA · R07-005） |
| [r07-avr-other-wiring-006.md](./r07-avr-other-wiring-006.md) | 模块接线 | avr-other | 文件系统与掉电一致性：目录项与掉电恢复 | 其他 AVR 模块接线速查表：目录项与掉电恢复（ATmega1284P · R07-006） |
| [r07-avr-other-wiring-007.md](./r07-avr-other-wiring-007.md) | 模块接线 | avr-other | Flash 读写与擦除：坏块与寿命管理 | 其他 AVR 模块接线速查表：坏块与寿命管理（ATmega4809（megaAVR 0-series） · R07-007） |
| [r07-avr-other-toolchain-001.md](./r07-avr-other-toolchain-001.md) | 工具链命令 | avr-other | EEPROM/NVS 配置存储：EEPROM 写前更新策略 | 其他 AVR 工具链命令速查表：EEPROM 写前更新策略（AT90USB1286 · R07-001） |
| [r07-avr-other-toolchain-002.md](./r07-avr-other-toolchain-002.md) | 工具链命令 | avr-other | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 其他 AVR 工具链命令速查表：Bootloader 自身升级（ATmega128A · R07-002） |
| [r07-avr-other-toolchain-003.md](./r07-avr-other-toolchain-003.md) | 工具链命令 | avr-other | 分区表与启动布局：参数页双备份 | 其他 AVR 工具链命令速查表：参数页双备份（ATtiny412 · R07-003） |
| [r07-avr-other-toolchain-004.md](./r07-avr-other-toolchain-004.md) | 工具链命令 | avr-other | 文件系统与掉电一致性：外置存储初始化排查 | 其他 AVR 工具链命令速查表：外置存储初始化排查（ATmega168PA · R07-004） |
| [r07-avr-other-toolchain-005.md](./r07-avr-other-toolchain-005.md) | 工具链命令 | avr-other | Flash 读写与擦除：SPI 时序与上拉 | 其他 AVR 工具链命令速查表：SPI 时序与上拉（ATmega1284P · R07-005） |
| [r07-avr-other-toolchain-006.md](./r07-avr-other-toolchain-006.md) | 工具链命令 | avr-other | EEPROM/NVS 配置存储：掉电配置原子写 | 其他 AVR 工具链命令速查表：掉电配置原子写（ATmega4809（megaAVR 0-series） · R07-006） |
| [r07-avr-other-toolchain-007.md](./r07-avr-other-toolchain-007.md) | 工具链命令 | avr-other | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 其他 AVR 工具链命令速查表：升级状态机与断电恢复（AT90USB1286 · R07-007） |
| [r07-avr-other-toolchain-008.md](./r07-avr-other-toolchain-008.md) | 工具链命令 | avr-other | 分区表与启动布局：扇区与分区边界对齐 | 其他 AVR 工具链命令速查表：扇区与分区边界对齐（ATmega128A · R07-008） |
| [r07-avr-other-toolchain-009.md](./r07-avr-other-toolchain-009.md) | 工具链命令 | avr-other | 文件系统与掉电一致性：空间不足与扩容 | 其他 AVR 工具链命令速查表：空间不足与扩容（ATtiny412 · R07-009） |
| [r07-avr-other-error-001.md](./r07-avr-other-error-001.md) | 错误码 | avr-other | 分区表与启动布局：分区标签命名 | 其他 AVR 错误码速查表：分区标签命名（ATmega128A · R07-001） |
| [r07-avr-other-error-002.md](./r07-avr-other-error-002.md) | 错误码 | avr-other | 文件系统与掉电一致性：磨损均衡与块分配 | 其他 AVR 错误码速查表：磨损均衡与块分配（ATtiny412 · R07-002） |
| [r07-avr-other-error-003.md](./r07-avr-other-error-003.md) | 错误码 | avr-other | Flash 读写与擦除：容量识别与 0x9F 命令 | 其他 AVR 错误码速查表：容量识别与 0x9F 命令（ATmega168PA · R07-003） |
| [r07-avr-other-error-004.md](./r07-avr-other-error-004.md) | 错误码 | avr-other | EEPROM/NVS 配置存储：配置版本迁移 | 其他 AVR 错误码速查表：配置版本迁移（ATmega1284P · R07-004） |
| [r07-avr-other-error-005.md](./r07-avr-other-error-005.md) | 错误码 | avr-other | OTA/DFU/IAP 固件升级：升级前后配置保留 | 其他 AVR 错误码速查表：升级前后配置保留（ATmega4809（megaAVR 0-series） · R07-005） |
| [r07-avr-other-error-006.md](./r07-avr-other-error-006.md) | 错误码 | avr-other | 分区表与启动布局：分区容量计算 | 其他 AVR 错误码速查表：分区容量计算（AT90USB1286 · R07-006） |
| [r07-avr-other-api-001.md](./r07-avr-other-api-001.md) | API 对照 | avr-other | Flash 读写与擦除：Flash 寿命与数据保持 | 其他 AVR API 对照速查表：Flash 寿命与数据保持（ATtiny412 · R07-001） |
| [r07-avr-other-api-002.md](./r07-avr-other-api-002.md) | API 对照 | avr-other | EEPROM/NVS 配置存储：配置区对齐与填充 | 其他 AVR API 对照速查表：配置区对齐与填充（ATmega168PA · R07-002） |
| [r07-avr-other-api-003.md](./r07-avr-other-api-003.md) | API 对照 | avr-other | OTA/DFU/IAP 固件升级：升级日志与上报 | 其他 AVR API 对照速查表：升级日志与上报（ATmega1284P · R07-003） |
| [r07-avr-other-api-004.md](./r07-avr-other-api-004.md) | API 对照 | avr-other | 分区表与启动布局：FATFS 分区对齐 | 其他 AVR API 对照速查表：FATFS 分区对齐（ATmega4809（megaAVR 0-series） · R07-004） |
| [r07-avr-other-api-005.md](./r07-avr-other-api-005.md) | API 对照 | avr-other | 文件系统与掉电一致性：文件系统日志模式 | 其他 AVR API 对照速查表：文件系统日志模式（AT90USB1286 · R07-005） |
| [r07-avr-other-api-006.md](./r07-avr-other-api-006.md) | API 对照 | avr-other | Flash 读写与擦除：外部 Flash 供电与去耦 | 其他 AVR API 对照速查表：外部 Flash 供电与去耦（ATmega128A · R07-006） |
| [r07-avr-other-porting-001.md](./r07-avr-other-porting-001.md) | 移植/验证 | avr-other | OTA/DFU/IAP 固件升级：密文固件与解密 | 其他 AVR 移植/验证速查表：从 STM32F1 迁到 其他 AVR——密文固件与解密（STM32F1 → 其他 AVR · R07-001） |
| [r07-avr-other-porting-002.md](./r07-avr-other-porting-002.md) | 移植/验证 | avr-other | 分区表与启动布局：链接脚本与段布局 | 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——链接脚本与段布局（ATmega32U4 → 其他 AVR · R07-002） |
| [r07-avr-other-porting-003.md](./r07-avr-other-porting-003.md) | 移植/验证 | avr-other | 文件系统与掉电一致性：分区格式化 | 其他 AVR 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 其他 AVR——分区格式化（AVR 工具链/熔丝/ISP → 其他 AVR · R07-003） |
| [r07-avr-other-porting-004.md](./r07-avr-other-porting-004.md) | 移植/验证 | avr-other | Flash 读写与擦除：量产烧录与校验 | 其他 AVR 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 其他 AVR——量产烧录与校验（AVR 工具链/熔丝/ISP → 其他 AVR · R07-004） |
| [r07-avr-other-porting-005.md](./r07-avr-other-porting-005.md) | 移植/验证 | avr-other | EEPROM/NVS 配置存储：配置回滚与默认值 | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——配置回滚与默认值（ATmega328P → 其他 AVR · R07-005） |
| [r07-avr-other-porting-006.md](./r07-avr-other-porting-006.md) | 移植/验证 | avr-other | OTA/DFU/IAP 固件升级：升级失败自动回退 | 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——升级失败自动回退（ATmega32U4 → 其他 AVR · R07-006） |
| [r07-avr-toolchain-pinout-001.md](./r07-avr-toolchain-pinout-001.md) | 引脚映射 | avr-toolchain | Flash 读写与擦除：SPI NOR 读 JEDEC ID | AVR 工具链/熔丝/ISP 引脚映射速查表：SPI NOR 读 JEDEC ID（avr-gcc 14.2 + avrdude 8.1 · R07-001） |
| [r07-avr-toolchain-pinout-002.md](./r07-avr-toolchain-pinout-002.md) | 引脚映射 | avr-toolchain | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | AVR 工具链/熔丝/ISP 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino CLI 1.2.x · R07-002） |
| [r07-avr-toolchain-pinout-003.md](./r07-avr-toolchain-pinout-003.md) | 引脚映射 | avr-toolchain | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | AVR 工具链/熔丝/ISP 引脚映射速查表：A/B 双分区 OTA（PlatformIO 6.x · R07-003） |
| [r07-avr-toolchain-pinout-004.md](./r07-avr-toolchain-pinout-004.md) | 引脚映射 | avr-toolchain | 分区表与启动布局：Flash/Boot 区地址布局 | AVR 工具链/熔丝/ISP 引脚映射速查表：Flash/Boot 区地址布局（USBasp / Arduino as ISP · R07-004） |
| [r07-avr-toolchain-pinout-005.md](./r07-avr-toolchain-pinout-005.md) | 引脚映射 | avr-toolchain | 文件系统与掉电一致性：LittleFS 挂载与恢复 | AVR 工具链/熔丝/ISP 引脚映射速查表：LittleFS 挂载与恢复（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-005） |
| [r07-avr-toolchain-pinout-006.md](./r07-avr-toolchain-pinout-006.md) | 引脚映射 | avr-toolchain | Flash 读写与擦除：QSPI 四线模式与模式位 | AVR 工具链/熔丝/ISP 引脚映射速查表：QSPI 四线模式与模式位（avr-gcc 14.2 + avrdude 8.1 · R07-006） |
| [r07-avr-toolchain-pinout-007.md](./r07-avr-toolchain-pinout-007.md) | 引脚映射 | avr-toolchain | EEPROM/NVS 配置存储：ACK 轮询与超时 | AVR 工具链/熔丝/ISP 引脚映射速查表：ACK 轮询与超时（Arduino CLI 1.2.x · R07-007） |
| [r07-avr-toolchain-pinout-008.md](./r07-avr-toolchain-pinout-008.md) | 引脚映射 | avr-toolchain | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | AVR 工具链/熔丝/ISP 引脚映射速查表：OTA 回滚与确认标志（PlatformIO 6.x · R07-008） |
| [r07-avr-toolchain-pinout-009.md](./r07-avr-toolchain-pinout-009.md) | 引脚映射 | avr-toolchain | 分区表与启动布局：应用/Boot/参数页布局 | AVR 工具链/熔丝/ISP 引脚映射速查表：应用/Boot/参数页布局（USBasp / Arduino as ISP · R07-009） |
| [r07-avr-toolchain-periph-001.md](./r07-avr-toolchain-periph-001.md) | 外设/寄存器 | avr-toolchain | OTA/DFU/IAP 固件升级：USB DFU 升级 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：USB DFU 升级（Arduino CLI 1.2.x · R07-001） |
| [r07-avr-toolchain-periph-002.md](./r07-avr-toolchain-periph-002.md) | 外设/寄存器 | avr-toolchain | 分区表与启动布局：复位向量与 Boot 标志 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：复位向量与 Boot 标志（PlatformIO 6.x · R07-002） |
| [r07-avr-toolchain-periph-003.md](./r07-avr-toolchain-periph-003.md) | 外设/寄存器 | avr-toolchain | 文件系统与掉电一致性：只读固件镜像 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：只读固件镜像（USBasp / Arduino as ISP · R07-003） |
| [r07-avr-toolchain-periph-004.md](./r07-avr-toolchain-periph-004.md) | 外设/寄存器 | avr-toolchain | Flash 读写与擦除：写保护与状态寄存器 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：写保护与状态寄存器（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-004） |
| [r07-avr-toolchain-periph-005.md](./r07-avr-toolchain-periph-005.md) | 外设/寄存器 | avr-toolchain | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：I2C 地址偏移与 A2-A0（avr-gcc 14.2 + avrdude 8.1 · R07-005） |
| [r07-avr-toolchain-periph-006.md](./r07-avr-toolchain-periph-006.md) | 外设/寄存器 | avr-toolchain | OTA/DFU/IAP 固件升级：UART IAP 升级 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：UART IAP 升级（Arduino CLI 1.2.x · R07-006） |
| [r07-avr-toolchain-periph-007.md](./r07-avr-toolchain-periph-007.md) | 外设/寄存器 | avr-toolchain | 分区表与启动布局：A/B 应用分区 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：A/B 应用分区（PlatformIO 6.x · R07-007） |
| [r07-avr-toolchain-periph-008.md](./r07-avr-toolchain-periph-008.md) | 外设/寄存器 | avr-toolchain | 文件系统与掉电一致性：外置 Flash 坏块管理 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：外置 Flash 坏块管理（USBasp / Arduino as ISP · R07-008） |
| [r07-avr-toolchain-wiring-001.md](./r07-avr-toolchain-wiring-001.md) | 模块接线 | avr-toolchain | 文件系统与掉电一致性：临时文件写后替换 | AVR 工具链/熔丝/ISP 模块接线速查表：临时文件写后替换（PlatformIO 6.x · R07-001） |
| [r07-avr-toolchain-wiring-002.md](./r07-avr-toolchain-wiring-002.md) | 模块接线 | avr-toolchain | Flash 读写与擦除：双 Bank 交换与回滚 | AVR 工具链/熔丝/ISP 模块接线速查表：双 Bank 交换与回滚（USBasp / Arduino as ISP · R07-002） |
| [r07-avr-toolchain-wiring-003.md](./r07-avr-toolchain-wiring-003.md) | 模块接线 | avr-toolchain | EEPROM/NVS 配置存储：配置记录双备份与轮换 | AVR 工具链/熔丝/ISP 模块接线速查表：配置记录双备份与轮换（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-003） |
| [r07-avr-toolchain-wiring-004.md](./r07-avr-toolchain-wiring-004.md) | 模块接线 | avr-toolchain | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | AVR 工具链/熔丝/ISP 模块接线速查表：串口 Bootloader 升级（avr-gcc 14.2 + avrdude 8.1 · R07-004） |
| [r07-avr-toolchain-wiring-005.md](./r07-avr-toolchain-wiring-005.md) | 模块接线 | avr-toolchain | 分区表与启动布局：链接脚本与 Flash 偏移 | AVR 工具链/熔丝/ISP 模块接线速查表：链接脚本与 Flash 偏移（Arduino CLI 1.2.x · R07-005） |
| [r07-avr-toolchain-toolchain-001.md](./r07-avr-toolchain-toolchain-001.md) | 工具链命令 | avr-toolchain | EEPROM/NVS 配置存储：EEPROM 写前更新策略 | AVR 工具链/熔丝/ISP 工具链命令速查表：EEPROM 写前更新策略（USBasp / Arduino as ISP · R07-001） |
| [r07-avr-toolchain-toolchain-002.md](./r07-avr-toolchain-toolchain-002.md) | 工具链命令 | avr-toolchain | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | AVR 工具链/熔丝/ISP 工具链命令速查表：Bootloader 自身升级（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-002） |
| [r07-avr-toolchain-toolchain-003.md](./r07-avr-toolchain-toolchain-003.md) | 工具链命令 | avr-toolchain | 分区表与启动布局：参数页双备份 | AVR 工具链/熔丝/ISP 工具链命令速查表：参数页双备份（avr-gcc 14.2 + avrdude 8.1 · R07-003） |
| [r07-avr-toolchain-toolchain-004.md](./r07-avr-toolchain-toolchain-004.md) | 工具链命令 | avr-toolchain | 文件系统与掉电一致性：外置存储初始化排查 | AVR 工具链/熔丝/ISP 工具链命令速查表：外置存储初始化排查（Arduino CLI 1.2.x · R07-004） |
| [r07-avr-toolchain-toolchain-005.md](./r07-avr-toolchain-toolchain-005.md) | 工具链命令 | avr-toolchain | Flash 读写与擦除：SPI 时序与上拉 | AVR 工具链/熔丝/ISP 工具链命令速查表：SPI 时序与上拉（PlatformIO 6.x · R07-005） |
| [r07-avr-toolchain-toolchain-006.md](./r07-avr-toolchain-toolchain-006.md) | 工具链命令 | avr-toolchain | EEPROM/NVS 配置存储：掉电配置原子写 | AVR 工具链/熔丝/ISP 工具链命令速查表：掉电配置原子写（USBasp / Arduino as ISP · R07-006） |
| [r07-avr-toolchain-error-001.md](./r07-avr-toolchain-error-001.md) | 错误码 | avr-toolchain | 分区表与启动布局：分区标签命名 | AVR 工具链/熔丝/ISP 错误码速查表：分区标签命名（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-001） |
| [r07-avr-toolchain-error-002.md](./r07-avr-toolchain-error-002.md) | 错误码 | avr-toolchain | 文件系统与掉电一致性：磨损均衡与块分配 | AVR 工具链/熔丝/ISP 错误码速查表：磨损均衡与块分配（avr-gcc 14.2 + avrdude 8.1 · R07-002） |
| [r07-avr-toolchain-error-003.md](./r07-avr-toolchain-error-003.md) | 错误码 | avr-toolchain | Flash 读写与擦除：容量识别与 0x9F 命令 | AVR 工具链/熔丝/ISP 错误码速查表：容量识别与 0x9F 命令（Arduino CLI 1.2.x · R07-003） |
| [r07-avr-toolchain-error-004.md](./r07-avr-toolchain-error-004.md) | 错误码 | avr-toolchain | EEPROM/NVS 配置存储：配置版本迁移 | AVR 工具链/熔丝/ISP 错误码速查表：配置版本迁移（PlatformIO 6.x · R07-004） |
| [r07-avr-toolchain-api-001.md](./r07-avr-toolchain-api-001.md) | API 对照 | avr-toolchain | Flash 读写与擦除：Flash 寿命与数据保持 | AVR 工具链/熔丝/ISP API 对照速查表：Flash 寿命与数据保持（avr-gcc 14.2 + avrdude 8.1 · R07-001） |
| [r07-avr-toolchain-api-002.md](./r07-avr-toolchain-api-002.md) | API 对照 | avr-toolchain | EEPROM/NVS 配置存储：配置区对齐与填充 | AVR 工具链/熔丝/ISP API 对照速查表：配置区对齐与填充（Arduino CLI 1.2.x · R07-002） |
| [r07-avr-toolchain-api-003.md](./r07-avr-toolchain-api-003.md) | API 对照 | avr-toolchain | OTA/DFU/IAP 固件升级：升级日志与上报 | AVR 工具链/熔丝/ISP API 对照速查表：升级日志与上报（PlatformIO 6.x · R07-003） |
| [r07-avr-toolchain-api-004.md](./r07-avr-toolchain-api-004.md) | API 对照 | avr-toolchain | 分区表与启动布局：FATFS 分区对齐 | AVR 工具链/熔丝/ISP API 对照速查表：FATFS 分区对齐（USBasp / Arduino as ISP · R07-004） |
| [r07-avr-toolchain-porting-001.md](./r07-avr-toolchain-porting-001.md) | 移植/验证 | avr-toolchain | OTA/DFU/IAP 固件升级：密文固件与解密 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——密文固件与解密（其他 AVR → AVR 工具链/熔丝/ISP · R07-001） |
| [r07-avr-toolchain-porting-002.md](./r07-avr-toolchain-porting-002.md) | 移植/验证 | avr-toolchain | 分区表与启动布局：链接脚本与段布局 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——链接脚本与段布局（其他 AVR → AVR 工具链/熔丝/ISP · R07-002） |
| [r07-avr-toolchain-porting-003.md](./r07-avr-toolchain-porting-003.md) | 移植/验证 | avr-toolchain | 文件系统与掉电一致性：分区格式化 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega2560 迁到 AVR 工具链/熔丝/ISP——分区格式化（ATmega2560 → AVR 工具链/熔丝/ISP · R07-003） |
| [r07-avr-toolchain-porting-004.md](./r07-avr-toolchain-porting-004.md) | 移植/验证 | avr-toolchain | Flash 读写与擦除：量产烧录与校验 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega2560 迁到 AVR 工具链/熔丝/ISP——量产烧录与校验（ATmega2560 → AVR 工具链/熔丝/ISP · R07-004） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 300 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 6 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 62 |
| 音频接口与采集（`i2s-audio`） | 58 |
| 摄像头采集与接口（`camera`） | 61 |
| 显示接口与图形（`display`） | 63 |
| 边缘 AI 推理与加速（`edge-ai`） | 56 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| atmega328p | 70 | 引脚映射 17、外设/寄存器 14、模块接线 8、工具链命令 10、错误码 7、API 对照 7、移植/验证 7 |
| atmega2560 | 45 | 引脚映射 10、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 5、API 对照 5、移植/验证 4 |
| atmega32u4 | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |
| attiny | 45 | 引脚映射 11、外设/寄存器 9、模块接线 5、工具链命令 7、错误码 4、API 对照 4、移植/验证 5 |
| avr-other | 60 | 引脚映射 14、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 6、API 对照 6、移植/验证 6 |
| avr-toolchain | 40 | 引脚映射 9、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 4、API 对照 4、移植/验证 4 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-atmega2560-pinout-001.md](./r08-atmega2560-pinout-001.md) | 引脚映射 | atmega2560 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ATmega2560 引脚映射速查表：SPI 屏片选与 DC 时序（Arduino Mega 2560 R3 · R08-001） |
| [r08-atmega2560-pinout-002.md](./r08-atmega2560-pinout-002.md) | 引脚映射 | atmega2560 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | ATmega2560 引脚映射速查表：定时器/PWM 音频时钟与采样率（Arduino Mega 2560 Pro · R08-002） |
| [r08-atmega2560-pinout-003.md](./r08-atmega2560-pinout-003.md) | 引脚映射 | atmega2560 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ATmega2560 引脚映射速查表：SPI/UART 摄像头模块时序（ATmega2560-16AU（TQFP-100） · R08-003） |
| [r08-atmega2560-pinout-004.md](./r08-atmega2560-pinout-004.md) | 引脚映射 | atmega2560 | 显示接口与图形：小尺寸 SPI 屏行场同步 | ATmega2560 引脚映射速查表：小尺寸 SPI 屏行场同步（ATmega2560-16CU · R08-004） |
| [r08-atmega2560-pinout-005.md](./r08-atmega2560-pinout-005.md) | 引脚映射 | atmega2560 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ATmega2560 引脚映射速查表：TinyML 模型量化 int8（RAMPS 1.4 控制板 · R08-005） |
| [r08-atmega2560-pinout-006.md](./r08-atmega2560-pinout-006.md) | 引脚映射 | atmega2560 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ATmega2560 引脚映射速查表：SPI 时钟频率与刷新率（Arduino Mega 2560 R3 · R08-006） |
| [r08-atmega2560-pinout-007.md](./r08-atmega2560-pinout-007.md) | 引脚映射 | atmega2560 | 音频接口与采集：PWM 音频位宽与占空比 | ATmega2560 引脚映射速查表：PWM 音频位宽与占空比（Arduino Mega 2560 Pro · R08-007） |
| [r08-atmega2560-pinout-008.md](./r08-atmega2560-pinout-008.md) | 引脚映射 | atmega2560 | 摄像头采集与接口：摄像头串口链路 通道与速率 | ATmega2560 引脚映射速查表：摄像头串口链路 通道与速率（ATmega2560-16AU（TQFP-100） · R08-008） |
| [r08-atmega2560-pinout-009.md](./r08-atmega2560-pinout-009.md) | 引脚映射 | atmega2560 | 显示接口与图形：SPI 屏初始化与通道核对 | ATmega2560 引脚映射速查表：SPI 屏初始化与通道核对（ATmega2560-16CU · R08-009） |
| [r08-atmega2560-pinout-010.md](./r08-atmega2560-pinout-010.md) | 引脚映射 | atmega2560 | 边缘 AI 推理与加速：模型算子与内存规划 | ATmega2560 引脚映射速查表：模型算子与内存规划（RAMPS 1.4 控制板 · R08-010） |
| [r08-atmega2560-periph-001.md](./r08-atmega2560-periph-001.md) | 外设/寄存器 | atmega2560 | 摄像头采集与接口：摄像头模块时钟与帧同步 | ATmega2560 外设/寄存器速查表：摄像头模块时钟与帧同步（Arduino Mega 2560 Pro · R08-001） |
| [r08-atmega2560-periph-002.md](./r08-atmega2560-periph-002.md) | 外设/寄存器 | atmega2560 | 显示接口与图形：小屏显示输出配置 | ATmega2560 外设/寄存器速查表：小屏显示输出配置（ATmega2560-16AU（TQFP-100） · R08-002） |
| [r08-atmega2560-periph-003.md](./r08-atmega2560-periph-003.md) | 外设/寄存器 | atmega2560 | 边缘 AI 推理与加速：推理时延测量 | ATmega2560 外设/寄存器速查表：推理时延测量（ATmega2560-16CU · R08-003） |
| [r08-atmega2560-periph-004.md](./r08-atmega2560-periph-004.md) | 外设/寄存器 | atmega2560 | SPI/I2C 屏与触摸：字库与位图存储布局 | ATmega2560 外设/寄存器速查表：字库与位图存储布局（RAMPS 1.4 控制板 · R08-004） |
| [r08-atmega2560-periph-005.md](./r08-atmega2560-periph-005.md) | 外设/寄存器 | atmega2560 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | ATmega2560 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（Arduino Mega 2560 R3 · R08-005） |
| [r08-atmega2560-periph-006.md](./r08-atmega2560-periph-006.md) | 外设/寄存器 | atmega2560 | 摄像头采集与接口：帧缓冲与缓冲读取 | ATmega2560 外设/寄存器速查表：帧缓冲与缓冲读取（Arduino Mega 2560 Pro · R08-006） |
| [r08-atmega2560-periph-007.md](./r08-atmega2560-periph-007.md) | 外设/寄存器 | atmega2560 | 显示接口与图形：显示图层与窗口裁剪 | ATmega2560 外设/寄存器速查表：显示图层与窗口裁剪（ATmega2560-16AU（TQFP-100） · R08-007） |
| [r08-atmega2560-periph-008.md](./r08-atmega2560-periph-008.md) | 外设/寄存器 | atmega2560 | 边缘 AI 推理与加速：摄像头推理流水线 | ATmega2560 外设/寄存器速查表：摄像头推理流水线（ATmega2560-16CU · R08-008） |
| [r08-atmega2560-periph-009.md](./r08-atmega2560-periph-009.md) | 外设/寄存器 | atmega2560 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ATmega2560 外设/寄存器速查表：LVGL 缓冲与刷新区域（RAMPS 1.4 控制板 · R08-009） |
| [r08-atmega2560-wiring-001.md](./r08-atmega2560-wiring-001.md) | 模块接线 | atmega2560 | 边缘 AI 推理与加速：CPU/TinyML 推理 | ATmega2560 模块接线速查表：CPU/TinyML 推理（ATmega2560-16AU（TQFP-100） · R08-001） |
| [r08-atmega2560-wiring-002.md](./r08-atmega2560-wiring-002.md) | 模块接线 | atmega2560 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ATmega2560 模块接线速查表：背光 PWM 调光频率（ATmega2560-16CU · R08-002） |
| [r08-atmega2560-wiring-003.md](./r08-atmega2560-wiring-003.md) | 模块接线 | atmega2560 | 音频接口与采集：ADC 麦克风采样与偏置 | ATmega2560 模块接线速查表：ADC 麦克风采样与偏置（RAMPS 1.4 控制板 · R08-003） |
| [r08-atmega2560-wiring-004.md](./r08-atmega2560-wiring-004.md) | 模块接线 | atmega2560 | 摄像头采集与接口：自动曝光与白平衡 | ATmega2560 模块接线速查表：自动曝光与白平衡（Arduino Mega 2560 R3 · R08-004） |
| [r08-atmega2560-wiring-005.md](./r08-atmega2560-wiring-005.md) | 模块接线 | atmega2560 | 显示接口与图形：帧缓冲双缓冲与撕裂 | ATmega2560 模块接线速查表：帧缓冲双缓冲与撕裂（Arduino Mega 2560 Pro · R08-005） |
| [r08-atmega2560-toolchain-001.md](./r08-atmega2560-toolchain-001.md) | 工具链命令 | atmega2560 | 音频接口与采集：音频采样率换算 | ATmega2560 工具链命令速查表：音频采样率换算（ATmega2560-16CU · R08-001） |
| [r08-atmega2560-toolchain-002.md](./r08-atmega2560-toolchain-002.md) | 工具链命令 | atmega2560 | 摄像头采集与接口：摄像头供电与去耦 | ATmega2560 工具链命令速查表：摄像头供电与去耦（RAMPS 1.4 控制板 · R08-002） |
| [r08-atmega2560-toolchain-003.md](./r08-atmega2560-toolchain-003.md) | 工具链命令 | atmega2560 | 显示接口与图形：显示电源上电时序 | ATmega2560 工具链命令速查表：显示电源上电时序（Arduino Mega 2560 R3 · R08-003） |
| [r08-atmega2560-toolchain-004.md](./r08-atmega2560-toolchain-004.md) | 工具链命令 | atmega2560 | 边缘 AI 推理与加速：关键词唤醒 KWS | ATmega2560 工具链命令速查表：关键词唤醒 KWS（Arduino Mega 2560 Pro · R08-004） |
| [r08-atmega2560-toolchain-005.md](./r08-atmega2560-toolchain-005.md) | 工具链命令 | atmega2560 | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | ATmega2560 工具链命令速查表：SPI 屏 单字节轮询刷新（ATmega2560-16AU（TQFP-100） · R08-005） |
| [r08-atmega2560-toolchain-006.md](./r08-atmega2560-toolchain-006.md) | 工具链命令 | atmega2560 | 音频接口与采集：音频缓冲欠载处理 | ATmega2560 工具链命令速查表：音频缓冲欠载处理（ATmega2560-16CU · R08-006） |
| [r08-atmega2560-toolchain-007.md](./r08-atmega2560-toolchain-007.md) | 工具链命令 | atmega2560 | 摄像头采集与接口：排线长度与信号完整性 | ATmega2560 工具链命令速查表：排线长度与信号完整性（RAMPS 1.4 控制板 · R08-007） |
| [r08-atmega2560-error-001.md](./r08-atmega2560-error-001.md) | 错误码 | atmega2560 | 显示接口与图形：窗口叠加与透明色 | ATmega2560 错误码速查表：窗口叠加与透明色（RAMPS 1.4 控制板 · R08-001） |
| [r08-atmega2560-error-002.md](./r08-atmega2560-error-002.md) | 错误码 | atmega2560 | 边缘 AI 推理与加速：内存带宽与推理 | ATmega2560 错误码速查表：内存带宽与推理（Arduino Mega 2560 R3 · R08-002） |
| [r08-atmega2560-error-003.md](./r08-atmega2560-error-003.md) | 错误码 | atmega2560 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ATmega2560 错误码速查表：RGB565 颜色格式转换（Arduino Mega 2560 Pro · R08-003） |
| [r08-atmega2560-error-004.md](./r08-atmega2560-error-004.md) | 错误码 | atmega2560 | 音频接口与采集：音频回环测试方法 | ATmega2560 错误码速查表：音频回环测试方法（ATmega2560-16AU（TQFP-100） · R08-004） |
| [r08-atmega2560-error-005.md](./r08-atmega2560-error-005.md) | 错误码 | atmega2560 | 摄像头采集与接口：摄像头帧丢弃排查 | ATmega2560 错误码速查表：摄像头帧丢弃排查（ATmega2560-16CU · R08-005） |
| [r08-atmega2560-api-001.md](./r08-atmega2560-api-001.md) | API 对照 | atmega2560 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ATmega2560 API 对照速查表：OLED 对比度与偏压设置（Arduino Mega 2560 R3 · R08-001） |
| [r08-atmega2560-api-002.md](./r08-atmega2560-api-002.md) | API 对照 | atmega2560 | 音频接口与采集：麦克风增益与高通滤波 | ATmega2560 API 对照速查表：麦克风增益与高通滤波（Arduino Mega 2560 Pro · R08-002） |
| [r08-atmega2560-api-003.md](./r08-atmega2560-api-003.md) | API 对照 | atmega2560 | 摄像头采集与接口：摄像头时钟干扰 | ATmega2560 API 对照速查表：摄像头时钟干扰（ATmega2560-16AU（TQFP-100） · R08-003） |
| [r08-atmega2560-api-004.md](./r08-atmega2560-api-004.md) | API 对照 | atmega2560 | 显示接口与图形：图形显示管线 | ATmega2560 API 对照速查表：图形显示管线（ATmega2560-16CU · R08-004） |
| [r08-atmega2560-api-005.md](./r08-atmega2560-api-005.md) | API 对照 | atmega2560 | 边缘 AI 推理与加速：推理功耗与散热 | ATmega2560 API 对照速查表：推理功耗与散热（RAMPS 1.4 控制板 · R08-005） |
| [r08-atmega2560-porting-001.md](./r08-atmega2560-porting-001.md) | 移植/验证 | atmega2560 | 摄像头采集与接口：摄像头待机功耗 | ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——摄像头待机功耗（ATtiny → ATmega2560 · R08-001） |
| [r08-atmega2560-porting-002.md](./r08-atmega2560-porting-002.md) | 移植/验证 | atmega2560 | 显示接口与图形：显示撕裂与刷新同步 | ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——显示撕裂与刷新同步（STM32F1 → ATmega2560 · R08-002） |
| [r08-atmega2560-porting-003.md](./r08-atmega2560-porting-003.md) | 移植/验证 | atmega2560 | 边缘 AI 推理与加速：边缘模型存储与加载 | ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——边缘模型存储与加载（ATmega32U4 → ATmega2560 · R08-003） |
| [r08-atmega2560-porting-004.md](./r08-atmega2560-porting-004.md) | 移植/验证 | atmega2560 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——低功耗显示刷新策略（ATmega32U4 → ATmega2560 · R08-004） |
| [r08-atmega328p-pinout-001.md](./r08-atmega328p-pinout-001.md) | 引脚映射 | atmega328p | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ATmega328P 引脚映射速查表：SPI 屏片选与 DC 时序（Arduino Uno R3 · R08-001） |
| [r08-atmega328p-pinout-002.md](./r08-atmega328p-pinout-002.md) | 引脚映射 | atmega328p | 音频接口与采集：定时器/PWM 音频时钟与采样率 | ATmega328P 引脚映射速查表：定时器/PWM 音频时钟与采样率（Arduino Nano V3 · R08-002） |
| [r08-atmega328p-pinout-003.md](./r08-atmega328p-pinout-003.md) | 引脚映射 | atmega328p | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ATmega328P 引脚映射速查表：SPI/UART 摄像头模块时序（ATmega328P-PU（DIP-28） · R08-003） |
| [r08-atmega328p-pinout-004.md](./r08-atmega328p-pinout-004.md) | 引脚映射 | atmega328p | 显示接口与图形：小尺寸 SPI 屏行场同步 | ATmega328P 引脚映射速查表：小尺寸 SPI 屏行场同步（ATmega328P-AU（TQFP-32） · R08-004） |
| [r08-atmega328p-pinout-005.md](./r08-atmega328p-pinout-005.md) | 引脚映射 | atmega328p | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ATmega328P 引脚映射速查表：TinyML 模型量化 int8（Pro Mini 3.3V/5V · R08-005） |
| [r08-atmega328p-pinout-006.md](./r08-atmega328p-pinout-006.md) | 引脚映射 | atmega328p | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ATmega328P 引脚映射速查表：SPI 时钟频率与刷新率（Arduino Uno R3 · R08-006） |
| [r08-atmega328p-pinout-007.md](./r08-atmega328p-pinout-007.md) | 引脚映射 | atmega328p | 音频接口与采集：PWM 音频位宽与占空比 | ATmega328P 引脚映射速查表：PWM 音频位宽与占空比（Arduino Nano V3 · R08-007） |
| [r08-atmega328p-pinout-008.md](./r08-atmega328p-pinout-008.md) | 引脚映射 | atmega328p | 摄像头采集与接口：摄像头串口链路 通道与速率 | ATmega328P 引脚映射速查表：摄像头串口链路 通道与速率（ATmega328P-PU（DIP-28） · R08-008） |
| [r08-atmega328p-pinout-009.md](./r08-atmega328p-pinout-009.md) | 引脚映射 | atmega328p | 显示接口与图形：SPI 屏初始化与通道核对 | ATmega328P 引脚映射速查表：SPI 屏初始化与通道核对（ATmega328P-AU（TQFP-32） · R08-009） |
| [r08-atmega328p-pinout-010.md](./r08-atmega328p-pinout-010.md) | 引脚映射 | atmega328p | 边缘 AI 推理与加速：模型算子与内存规划 | ATmega328P 引脚映射速查表：模型算子与内存规划（Pro Mini 3.3V/5V · R08-010） |
| [r08-atmega328p-pinout-011.md](./r08-atmega328p-pinout-011.md) | 引脚映射 | atmega328p | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | ATmega328P 引脚映射速查表：I2C OLED 地址与页刷新（Arduino Uno R3 · R08-011） |
| [r08-atmega328p-pinout-012.md](./r08-atmega328p-pinout-012.md) | 引脚映射 | atmega328p | 音频接口与采集：音频环形缓冲与更新 | ATmega328P 引脚映射速查表：音频环形缓冲与更新（Arduino Nano V3 · R08-012） |
| [r08-atmega328p-pinout-013.md](./r08-atmega328p-pinout-013.md) | 引脚映射 | atmega328p | 摄像头采集与接口：摄像头 I2C 配置寄存器 | ATmega328P 引脚映射速查表：摄像头 I2C 配置寄存器（ATmega328P-PU（DIP-28） · R08-013） |
| [r08-atmega328p-pinout-014.md](./r08-atmega328p-pinout-014.md) | 引脚映射 | atmega328p | 显示接口与图形：SPI 屏与排线 | ATmega328P 引脚映射速查表：SPI 屏与排线（ATmega328P-AU（TQFP-32） · R08-014） |
| [r08-atmega328p-pinout-015.md](./r08-atmega328p-pinout-015.md) | 引脚映射 | atmega328p | 边缘 AI 推理与加速：Tensor Arena 大小估算 | ATmega328P 引脚映射速查表：Tensor Arena 大小估算（Pro Mini 3.3V/5V · R08-015） |
| [r08-atmega328p-pinout-016.md](./r08-atmega328p-pinout-016.md) | 引脚映射 | atmega328p | SPI/I2C 屏与触摸：字库与位图存储布局 | ATmega328P 引脚映射速查表：字库与位图存储布局（Arduino Uno R3 · R08-016） |
| [r08-atmega328p-pinout-017.md](./r08-atmega328p-pinout-017.md) | 引脚映射 | atmega328p | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | ATmega328P 引脚映射速查表：数字麦克风 PWM/ADC 音频 采集（Arduino Nano V3 · R08-017） |
| [r08-atmega328p-periph-001.md](./r08-atmega328p-periph-001.md) | 外设/寄存器 | atmega328p | 摄像头采集与接口：摄像头模块时钟与帧同步 | ATmega328P 外设/寄存器速查表：摄像头模块时钟与帧同步（Arduino Nano V3 · R08-001） |
| [r08-atmega328p-periph-002.md](./r08-atmega328p-periph-002.md) | 外设/寄存器 | atmega328p | 显示接口与图形：小屏显示输出配置 | ATmega328P 外设/寄存器速查表：小屏显示输出配置（ATmega328P-PU（DIP-28） · R08-002） |
| [r08-atmega328p-periph-003.md](./r08-atmega328p-periph-003.md) | 外设/寄存器 | atmega328p | 边缘 AI 推理与加速：推理时延测量 | ATmega328P 外设/寄存器速查表：推理时延测量（ATmega328P-AU（TQFP-32） · R08-003） |
| [r08-atmega328p-periph-004.md](./r08-atmega328p-periph-004.md) | 外设/寄存器 | atmega328p | SPI/I2C 屏与触摸：字库与位图存储布局 | ATmega328P 外设/寄存器速查表：字库与位图存储布局（Pro Mini 3.3V/5V · R08-004） |
| [r08-atmega328p-periph-005.md](./r08-atmega328p-periph-005.md) | 外设/寄存器 | atmega328p | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | ATmega328P 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（Arduino Uno R3 · R08-005） |
| [r08-atmega328p-periph-006.md](./r08-atmega328p-periph-006.md) | 外设/寄存器 | atmega328p | 摄像头采集与接口：帧缓冲与缓冲读取 | ATmega328P 外设/寄存器速查表：帧缓冲与缓冲读取（Arduino Nano V3 · R08-006） |
| [r08-atmega328p-periph-007.md](./r08-atmega328p-periph-007.md) | 外设/寄存器 | atmega328p | 显示接口与图形：显示图层与窗口裁剪 | ATmega328P 外设/寄存器速查表：显示图层与窗口裁剪（ATmega328P-PU（DIP-28） · R08-007） |
| [r08-atmega328p-periph-008.md](./r08-atmega328p-periph-008.md) | 外设/寄存器 | atmega328p | 边缘 AI 推理与加速：摄像头推理流水线 | ATmega328P 外设/寄存器速查表：摄像头推理流水线（ATmega328P-AU（TQFP-32） · R08-008） |
| [r08-atmega328p-periph-009.md](./r08-atmega328p-periph-009.md) | 外设/寄存器 | atmega328p | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ATmega328P 外设/寄存器速查表：LVGL 缓冲与刷新区域（Pro Mini 3.3V/5V · R08-009） |
| [r08-atmega328p-periph-010.md](./r08-atmega328p-periph-010.md) | 外设/寄存器 | atmega328p | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | ATmega328P 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（Arduino Uno R3 · R08-010） |
| [r08-atmega328p-periph-011.md](./r08-atmega328p-periph-011.md) | 外设/寄存器 | atmega328p | 摄像头采集与接口：JPEG 帧获取与解码 | ATmega328P 外设/寄存器速查表：JPEG 帧获取与解码（Arduino Nano V3 · R08-011） |
| [r08-atmega328p-periph-012.md](./r08-atmega328p-periph-012.md) | 外设/寄存器 | atmega328p | 显示接口与图形：缓冲/CPU 图形填充 | ATmega328P 外设/寄存器速查表：缓冲/CPU 图形填充（ATmega328P-PU（DIP-28） · R08-012） |
| [r08-atmega328p-periph-013.md](./r08-atmega328p-periph-013.md) | 外设/寄存器 | atmega328p | 边缘 AI 推理与加速：TinyML 算子适配 | ATmega328P 外设/寄存器速查表：TinyML 算子适配（ATmega328P-AU（TQFP-32） · R08-013） |
| [r08-atmega328p-periph-014.md](./r08-atmega328p-periph-014.md) | 外设/寄存器 | atmega328p | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | ATmega328P 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Pro Mini 3.3V/5V · R08-014） |
| [r08-atmega328p-wiring-001.md](./r08-atmega328p-wiring-001.md) | 模块接线 | atmega328p | 边缘 AI 推理与加速：CPU/TinyML 推理 | ATmega328P 模块接线速查表：CPU/TinyML 推理（ATmega328P-PU（DIP-28） · R08-001） |
| [r08-atmega328p-wiring-002.md](./r08-atmega328p-wiring-002.md) | 模块接线 | atmega328p | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ATmega328P 模块接线速查表：背光 PWM 调光频率（ATmega328P-AU（TQFP-32） · R08-002） |
| [r08-atmega328p-wiring-003.md](./r08-atmega328p-wiring-003.md) | 模块接线 | atmega328p | 音频接口与采集：ADC 麦克风采样与偏置 | ATmega328P 模块接线速查表：ADC 麦克风采样与偏置（Pro Mini 3.3V/5V · R08-003） |
| [r08-atmega328p-wiring-004.md](./r08-atmega328p-wiring-004.md) | 模块接线 | atmega328p | 摄像头采集与接口：自动曝光与白平衡 | ATmega328P 模块接线速查表：自动曝光与白平衡（Arduino Uno R3 · R08-004） |
| [r08-atmega328p-wiring-005.md](./r08-atmega328p-wiring-005.md) | 模块接线 | atmega328p | 显示接口与图形：帧缓冲双缓冲与撕裂 | ATmega328P 模块接线速查表：帧缓冲双缓冲与撕裂（Arduino Nano V3 · R08-005） |
| [r08-atmega328p-wiring-006.md](./r08-atmega328p-wiring-006.md) | 模块接线 | atmega328p | 边缘 AI 推理与加速：模型转换与校准集 | ATmega328P 模块接线速查表：模型转换与校准集（ATmega328P-PU（DIP-28） · R08-006） |
| [r08-atmega328p-wiring-007.md](./r08-atmega328p-wiring-007.md) | 模块接线 | atmega328p | SPI/I2C 屏与触摸：SPI 屏初始化序列 | ATmega328P 模块接线速查表：SPI 屏初始化序列（ATmega328P-AU（TQFP-32） · R08-007） |
| [r08-atmega328p-wiring-008.md](./r08-atmega328p-wiring-008.md) | 模块接线 | atmega328p | 音频接口与采集：DAC 与功放使能时序 | ATmega328P 模块接线速查表：DAC 与功放使能时序（Pro Mini 3.3V/5V · R08-008） |
| [r08-atmega328p-toolchain-001.md](./r08-atmega328p-toolchain-001.md) | 工具链命令 | atmega328p | 音频接口与采集：音频采样率换算 | ATmega328P 工具链命令速查表：音频采样率换算（ATmega328P-AU（TQFP-32） · R08-001） |
| [r08-atmega328p-toolchain-002.md](./r08-atmega328p-toolchain-002.md) | 工具链命令 | atmega328p | 摄像头采集与接口：摄像头供电与去耦 | ATmega328P 工具链命令速查表：摄像头供电与去耦（Pro Mini 3.3V/5V · R08-002） |
| [r08-atmega328p-toolchain-003.md](./r08-atmega328p-toolchain-003.md) | 工具链命令 | atmega328p | 显示接口与图形：显示电源上电时序 | ATmega328P 工具链命令速查表：显示电源上电时序（Arduino Uno R3 · R08-003） |
| [r08-atmega328p-toolchain-004.md](./r08-atmega328p-toolchain-004.md) | 工具链命令 | atmega328p | 边缘 AI 推理与加速：关键词唤醒 KWS | ATmega328P 工具链命令速查表：关键词唤醒 KWS（Arduino Nano V3 · R08-004） |
| [r08-atmega328p-toolchain-005.md](./r08-atmega328p-toolchain-005.md) | 工具链命令 | atmega328p | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | ATmega328P 工具链命令速查表：SPI 屏 单字节轮询刷新（ATmega328P-PU（DIP-28） · R08-005） |
| [r08-atmega328p-toolchain-006.md](./r08-atmega328p-toolchain-006.md) | 工具链命令 | atmega328p | 音频接口与采集：音频缓冲欠载处理 | ATmega328P 工具链命令速查表：音频缓冲欠载处理（ATmega328P-AU（TQFP-32） · R08-006） |
| [r08-atmega328p-toolchain-007.md](./r08-atmega328p-toolchain-007.md) | 工具链命令 | atmega328p | 摄像头采集与接口：排线长度与信号完整性 | ATmega328P 工具链命令速查表：排线长度与信号完整性（Pro Mini 3.3V/5V · R08-007） |
| [r08-atmega328p-toolchain-008.md](./r08-atmega328p-toolchain-008.md) | 工具链命令 | atmega328p | 显示接口与图形：屏初始化命令序列 | ATmega328P 工具链命令速查表：屏初始化命令序列（Arduino Uno R3 · R08-008） |
| [r08-atmega328p-toolchain-009.md](./r08-atmega328p-toolchain-009.md) | 工具链命令 | atmega328p | 边缘 AI 推理与加速：视觉唤醒词 | ATmega328P 工具链命令速查表：视觉唤醒词（Arduino Nano V3 · R08-009） |
| [r08-atmega328p-toolchain-010.md](./r08-atmega328p-toolchain-010.md) | 工具链命令 | atmega328p | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | ATmega328P 工具链命令速查表：显示屏排线与电平匹配（ATmega328P-PU（DIP-28） · R08-010） |
| [r08-atmega328p-error-001.md](./r08-atmega328p-error-001.md) | 错误码 | atmega328p | 显示接口与图形：窗口叠加与透明色 | ATmega328P 错误码速查表：窗口叠加与透明色（Pro Mini 3.3V/5V · R08-001） |
| [r08-atmega328p-error-002.md](./r08-atmega328p-error-002.md) | 错误码 | atmega328p | 边缘 AI 推理与加速：内存带宽与推理 | ATmega328P 错误码速查表：内存带宽与推理（Arduino Uno R3 · R08-002） |
| [r08-atmega328p-error-003.md](./r08-atmega328p-error-003.md) | 错误码 | atmega328p | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ATmega328P 错误码速查表：RGB565 颜色格式转换（Arduino Nano V3 · R08-003） |
| [r08-atmega328p-error-004.md](./r08-atmega328p-error-004.md) | 错误码 | atmega328p | 音频接口与采集：音频回环测试方法 | ATmega328P 错误码速查表：音频回环测试方法（ATmega328P-PU（DIP-28） · R08-004） |
| [r08-atmega328p-error-005.md](./r08-atmega328p-error-005.md) | 错误码 | atmega328p | 摄像头采集与接口：摄像头帧丢弃排查 | ATmega328P 错误码速查表：摄像头帧丢弃排查（ATmega328P-AU（TQFP-32） · R08-005） |
| [r08-atmega328p-error-006.md](./r08-atmega328p-error-006.md) | 错误码 | atmega328p | 显示接口与图形：显示色彩格式与色深 | ATmega328P 错误码速查表：显示色彩格式与色深（Pro Mini 3.3V/5V · R08-006） |
| [r08-atmega328p-error-007.md](./r08-atmega328p-error-007.md) | 错误码 | atmega328p | 边缘 AI 推理与加速：双缓冲采集推理 | ATmega328P 错误码速查表：双缓冲采集推理（Arduino Uno R3 · R08-007） |
| [r08-atmega328p-api-001.md](./r08-atmega328p-api-001.md) | API 对照 | atmega328p | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ATmega328P API 对照速查表：OLED 对比度与偏压设置（Arduino Uno R3 · R08-001） |
| [r08-atmega328p-api-002.md](./r08-atmega328p-api-002.md) | API 对照 | atmega328p | 音频接口与采集：麦克风增益与高通滤波 | ATmega328P API 对照速查表：麦克风增益与高通滤波（Arduino Nano V3 · R08-002） |
| [r08-atmega328p-api-003.md](./r08-atmega328p-api-003.md) | API 对照 | atmega328p | 摄像头采集与接口：摄像头时钟干扰 | ATmega328P API 对照速查表：摄像头时钟干扰（ATmega328P-PU（DIP-28） · R08-003） |
| [r08-atmega328p-api-004.md](./r08-atmega328p-api-004.md) | API 对照 | atmega328p | 显示接口与图形：图形显示管线 | ATmega328P API 对照速查表：图形显示管线（ATmega328P-AU（TQFP-32） · R08-004） |
| [r08-atmega328p-api-005.md](./r08-atmega328p-api-005.md) | API 对照 | atmega328p | 边缘 AI 推理与加速：推理功耗与散热 | ATmega328P API 对照速查表：推理功耗与散热（Pro Mini 3.3V/5V · R08-005） |
| [r08-atmega328p-api-006.md](./r08-atmega328p-api-006.md) | API 对照 | atmega328p | SPI/I2C 屏与触摸：TFT 复位与上电时序 | ATmega328P API 对照速查表：TFT 复位与上电时序（Arduino Uno R3 · R08-006） |
| [r08-atmega328p-api-007.md](./r08-atmega328p-api-007.md) | API 对照 | atmega328p | 音频接口与采集：麦克风偏置与隔直电容 | ATmega328P API 对照速查表：麦克风偏置与隔直电容（Arduino Nano V3 · R08-007） |
| [r08-atmega328p-porting-001.md](./r08-atmega328p-porting-001.md) | 移植/验证 | atmega328p | 摄像头采集与接口：摄像头待机功耗 | ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——摄像头待机功耗（AVR 工具链/熔丝/ISP → ATmega328P · R08-001） |
| [r08-atmega328p-porting-002.md](./r08-atmega328p-porting-002.md) | 移植/验证 | atmega328p | 显示接口与图形：显示撕裂与刷新同步 | ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——显示撕裂与刷新同步（ATmega2560 → ATmega328P · R08-002） |
| [r08-atmega328p-porting-003.md](./r08-atmega328p-porting-003.md) | 移植/验证 | atmega328p | 边缘 AI 推理与加速：边缘模型存储与加载 | ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——边缘模型存储与加载（AVR 工具链/熔丝/ISP → ATmega328P · R08-003） |
| [r08-atmega328p-porting-004.md](./r08-atmega328p-porting-004.md) | 移植/验证 | atmega328p | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——低功耗显示刷新策略（STM32F1 → ATmega328P · R08-004） |
| [r08-atmega328p-porting-005.md](./r08-atmega328p-porting-005.md) | 移植/验证 | atmega328p | 音频接口与采集：音频 THD 测量 | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——音频 THD 测量（STM32F1 → ATmega328P · R08-005） |
| [r08-atmega328p-porting-006.md](./r08-atmega328p-porting-006.md) | 移植/验证 | atmega328p | 摄像头采集与接口：图像校验与坏帧 | ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——图像校验与坏帧（其他 AVR → ATmega328P · R08-006） |
| [r08-atmega328p-porting-007.md](./r08-atmega328p-porting-007.md) | 移植/验证 | atmega328p | 显示接口与图形：屏初始化参数读取 | ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——屏初始化参数读取（STM32F1 → ATmega328P · R08-007） |
| [r08-atmega32u4-pinout-001.md](./r08-atmega32u4-pinout-001.md) | 引脚映射 | atmega32u4 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ATmega32U4 引脚映射速查表：SPI 屏片选与 DC 时序（Arduino Leonardo · R08-001） |
| [r08-atmega32u4-pinout-002.md](./r08-atmega32u4-pinout-002.md) | 引脚映射 | atmega32u4 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | ATmega32U4 引脚映射速查表：定时器/PWM 音频时钟与采样率（Arduino Micro · R08-002） |
| [r08-atmega32u4-pinout-003.md](./r08-atmega32u4-pinout-003.md) | 引脚映射 | atmega32u4 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ATmega32U4 引脚映射速查表：SPI/UART 摄像头模块时序（Pro Micro 5V/16MHz · R08-003） |
| [r08-atmega32u4-pinout-004.md](./r08-atmega32u4-pinout-004.md) | 引脚映射 | atmega32u4 | 显示接口与图形：小尺寸 SPI 屏行场同步 | ATmega32U4 引脚映射速查表：小尺寸 SPI 屏行场同步（ATmega32U4-AU（TQFP-44） · R08-004） |
| [r08-atmega32u4-pinout-005.md](./r08-atmega32u4-pinout-005.md) | 引脚映射 | atmega32u4 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ATmega32U4 引脚映射速查表：TinyML 模型量化 int8（ATmega32U4-MU（QFN-44） · R08-005） |
| [r08-atmega32u4-pinout-006.md](./r08-atmega32u4-pinout-006.md) | 引脚映射 | atmega32u4 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ATmega32U4 引脚映射速查表：SPI 时钟频率与刷新率（Arduino Leonardo · R08-006） |
| [r08-atmega32u4-pinout-007.md](./r08-atmega32u4-pinout-007.md) | 引脚映射 | atmega32u4 | 音频接口与采集：PWM 音频位宽与占空比 | ATmega32U4 引脚映射速查表：PWM 音频位宽与占空比（Arduino Micro · R08-007） |
| [r08-atmega32u4-pinout-008.md](./r08-atmega32u4-pinout-008.md) | 引脚映射 | atmega32u4 | 摄像头采集与接口：摄像头串口链路 通道与速率 | ATmega32U4 引脚映射速查表：摄像头串口链路 通道与速率（Pro Micro 5V/16MHz · R08-008） |
| [r08-atmega32u4-pinout-009.md](./r08-atmega32u4-pinout-009.md) | 引脚映射 | atmega32u4 | 显示接口与图形：SPI 屏初始化与通道核对 | ATmega32U4 引脚映射速查表：SPI 屏初始化与通道核对（ATmega32U4-AU（TQFP-44） · R08-009） |
| [r08-atmega32u4-periph-001.md](./r08-atmega32u4-periph-001.md) | 外设/寄存器 | atmega32u4 | 摄像头采集与接口：摄像头模块时钟与帧同步 | ATmega32U4 外设/寄存器速查表：摄像头模块时钟与帧同步（Arduino Micro · R08-001） |
| [r08-atmega32u4-periph-002.md](./r08-atmega32u4-periph-002.md) | 外设/寄存器 | atmega32u4 | 显示接口与图形：小屏显示输出配置 | ATmega32U4 外设/寄存器速查表：小屏显示输出配置（Pro Micro 5V/16MHz · R08-002） |
| [r08-atmega32u4-periph-003.md](./r08-atmega32u4-periph-003.md) | 外设/寄存器 | atmega32u4 | 边缘 AI 推理与加速：推理时延测量 | ATmega32U4 外设/寄存器速查表：推理时延测量（ATmega32U4-AU（TQFP-44） · R08-003） |
| [r08-atmega32u4-periph-004.md](./r08-atmega32u4-periph-004.md) | 外设/寄存器 | atmega32u4 | SPI/I2C 屏与触摸：字库与位图存储布局 | ATmega32U4 外设/寄存器速查表：字库与位图存储布局（ATmega32U4-MU（QFN-44） · R08-004） |
| [r08-atmega32u4-periph-005.md](./r08-atmega32u4-periph-005.md) | 外设/寄存器 | atmega32u4 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | ATmega32U4 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（Arduino Leonardo · R08-005） |
| [r08-atmega32u4-periph-006.md](./r08-atmega32u4-periph-006.md) | 外设/寄存器 | atmega32u4 | 摄像头采集与接口：帧缓冲与缓冲读取 | ATmega32U4 外设/寄存器速查表：帧缓冲与缓冲读取（Arduino Micro · R08-006） |
| [r08-atmega32u4-periph-007.md](./r08-atmega32u4-periph-007.md) | 外设/寄存器 | atmega32u4 | 显示接口与图形：显示图层与窗口裁剪 | ATmega32U4 外设/寄存器速查表：显示图层与窗口裁剪（Pro Micro 5V/16MHz · R08-007） |
| [r08-atmega32u4-periph-008.md](./r08-atmega32u4-periph-008.md) | 外设/寄存器 | atmega32u4 | 边缘 AI 推理与加速：摄像头推理流水线 | ATmega32U4 外设/寄存器速查表：摄像头推理流水线（ATmega32U4-AU（TQFP-44） · R08-008） |
| [r08-atmega32u4-wiring-001.md](./r08-atmega32u4-wiring-001.md) | 模块接线 | atmega32u4 | 边缘 AI 推理与加速：CPU/TinyML 推理 | ATmega32U4 模块接线速查表：CPU/TinyML 推理（Pro Micro 5V/16MHz · R08-001） |
| [r08-atmega32u4-wiring-002.md](./r08-atmega32u4-wiring-002.md) | 模块接线 | atmega32u4 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ATmega32U4 模块接线速查表：背光 PWM 调光频率（ATmega32U4-AU（TQFP-44） · R08-002） |
| [r08-atmega32u4-wiring-003.md](./r08-atmega32u4-wiring-003.md) | 模块接线 | atmega32u4 | 音频接口与采集：ADC 麦克风采样与偏置 | ATmega32U4 模块接线速查表：ADC 麦克风采样与偏置（ATmega32U4-MU（QFN-44） · R08-003） |
| [r08-atmega32u4-wiring-004.md](./r08-atmega32u4-wiring-004.md) | 模块接线 | atmega32u4 | 摄像头采集与接口：自动曝光与白平衡 | ATmega32U4 模块接线速查表：自动曝光与白平衡（Arduino Leonardo · R08-004） |
| [r08-atmega32u4-wiring-005.md](./r08-atmega32u4-wiring-005.md) | 模块接线 | atmega32u4 | 显示接口与图形：帧缓冲双缓冲与撕裂 | ATmega32U4 模块接线速查表：帧缓冲双缓冲与撕裂（Arduino Micro · R08-005） |
| [r08-atmega32u4-toolchain-001.md](./r08-atmega32u4-toolchain-001.md) | 工具链命令 | atmega32u4 | 音频接口与采集：音频采样率换算 | ATmega32U4 工具链命令速查表：音频采样率换算（ATmega32U4-AU（TQFP-44） · R08-001） |
| [r08-atmega32u4-toolchain-002.md](./r08-atmega32u4-toolchain-002.md) | 工具链命令 | atmega32u4 | 摄像头采集与接口：摄像头供电与去耦 | ATmega32U4 工具链命令速查表：摄像头供电与去耦（ATmega32U4-MU（QFN-44） · R08-002） |
| [r08-atmega32u4-toolchain-003.md](./r08-atmega32u4-toolchain-003.md) | 工具链命令 | atmega32u4 | 显示接口与图形：显示电源上电时序 | ATmega32U4 工具链命令速查表：显示电源上电时序（Arduino Leonardo · R08-003） |
| [r08-atmega32u4-toolchain-004.md](./r08-atmega32u4-toolchain-004.md) | 工具链命令 | atmega32u4 | 边缘 AI 推理与加速：关键词唤醒 KWS | ATmega32U4 工具链命令速查表：关键词唤醒 KWS（Arduino Micro · R08-004） |
| [r08-atmega32u4-toolchain-005.md](./r08-atmega32u4-toolchain-005.md) | 工具链命令 | atmega32u4 | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | ATmega32U4 工具链命令速查表：SPI 屏 单字节轮询刷新（Pro Micro 5V/16MHz · R08-005） |
| [r08-atmega32u4-toolchain-006.md](./r08-atmega32u4-toolchain-006.md) | 工具链命令 | atmega32u4 | 音频接口与采集：音频缓冲欠载处理 | ATmega32U4 工具链命令速查表：音频缓冲欠载处理（ATmega32U4-AU（TQFP-44） · R08-006） |
| [r08-atmega32u4-error-001.md](./r08-atmega32u4-error-001.md) | 错误码 | atmega32u4 | 显示接口与图形：窗口叠加与透明色 | ATmega32U4 错误码速查表：窗口叠加与透明色（ATmega32U4-MU（QFN-44） · R08-001） |
| [r08-atmega32u4-error-002.md](./r08-atmega32u4-error-002.md) | 错误码 | atmega32u4 | 边缘 AI 推理与加速：内存带宽与推理 | ATmega32U4 错误码速查表：内存带宽与推理（Arduino Leonardo · R08-002） |
| [r08-atmega32u4-error-003.md](./r08-atmega32u4-error-003.md) | 错误码 | atmega32u4 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ATmega32U4 错误码速查表：RGB565 颜色格式转换（Arduino Micro · R08-003） |
| [r08-atmega32u4-error-004.md](./r08-atmega32u4-error-004.md) | 错误码 | atmega32u4 | 音频接口与采集：音频回环测试方法 | ATmega32U4 错误码速查表：音频回环测试方法（Pro Micro 5V/16MHz · R08-004） |
| [r08-atmega32u4-api-001.md](./r08-atmega32u4-api-001.md) | API 对照 | atmega32u4 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ATmega32U4 API 对照速查表：OLED 对比度与偏压设置（Arduino Leonardo · R08-001） |
| [r08-atmega32u4-api-002.md](./r08-atmega32u4-api-002.md) | API 对照 | atmega32u4 | 音频接口与采集：麦克风增益与高通滤波 | ATmega32U4 API 对照速查表：麦克风增益与高通滤波（Arduino Micro · R08-002） |
| [r08-atmega32u4-api-003.md](./r08-atmega32u4-api-003.md) | API 对照 | atmega32u4 | 摄像头采集与接口：摄像头时钟干扰 | ATmega32U4 API 对照速查表：摄像头时钟干扰（Pro Micro 5V/16MHz · R08-003） |
| [r08-atmega32u4-api-004.md](./r08-atmega32u4-api-004.md) | API 对照 | atmega32u4 | 显示接口与图形：图形显示管线 | ATmega32U4 API 对照速查表：图形显示管线（ATmega32U4-AU（TQFP-44） · R08-004） |
| [r08-atmega32u4-porting-001.md](./r08-atmega32u4-porting-001.md) | 移植/验证 | atmega32u4 | 摄像头采集与接口：摄像头待机功耗 | ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——摄像头待机功耗（STM32F1 → ATmega32U4 · R08-001） |
| [r08-atmega32u4-porting-002.md](./r08-atmega32u4-porting-002.md) | 移植/验证 | atmega32u4 | 显示接口与图形：显示撕裂与刷新同步 | ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——显示撕裂与刷新同步（其他 AVR → ATmega32U4 · R08-002） |
| [r08-atmega32u4-porting-003.md](./r08-atmega32u4-porting-003.md) | 移植/验证 | atmega32u4 | 边缘 AI 推理与加速：边缘模型存储与加载 | ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——边缘模型存储与加载（其他 AVR → ATmega32U4 · R08-003） |
| [r08-atmega32u4-porting-004.md](./r08-atmega32u4-porting-004.md) | 移植/验证 | atmega32u4 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——低功耗显示刷新策略（STM32F1 → ATmega32U4 · R08-004） |
| [r08-attiny-pinout-001.md](./r08-attiny-pinout-001.md) | 引脚映射 | attiny | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ATtiny 引脚映射速查表：SPI 屏片选与 DC 时序（ATtiny85-20PU · R08-001） |
| [r08-attiny-pinout-002.md](./r08-attiny-pinout-002.md) | 引脚映射 | attiny | 音频接口与采集：定时器/PWM 音频时钟与采样率 | ATtiny 引脚映射速查表：定时器/PWM 音频时钟与采样率（ATtiny84A · R08-002） |
| [r08-attiny-pinout-003.md](./r08-attiny-pinout-003.md) | 引脚映射 | attiny | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ATtiny 引脚映射速查表：SPI/UART 摄像头模块时序（ATtiny25/45/85 · R08-003） |
| [r08-attiny-pinout-004.md](./r08-attiny-pinout-004.md) | 引脚映射 | attiny | 显示接口与图形：小尺寸 SPI 屏行场同步 | ATtiny 引脚映射速查表：小尺寸 SPI 屏行场同步（ATtiny1616（tinyAVR 1-series） · R08-004） |
| [r08-attiny-pinout-005.md](./r08-attiny-pinout-005.md) | 引脚映射 | attiny | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ATtiny 引脚映射速查表：TinyML 模型量化 int8（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-005） |
| [r08-attiny-pinout-006.md](./r08-attiny-pinout-006.md) | 引脚映射 | attiny | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ATtiny 引脚映射速查表：SPI 时钟频率与刷新率（ATtiny85-20PU · R08-006） |
| [r08-attiny-pinout-007.md](./r08-attiny-pinout-007.md) | 引脚映射 | attiny | 音频接口与采集：PWM 音频位宽与占空比 | ATtiny 引脚映射速查表：PWM 音频位宽与占空比（ATtiny84A · R08-007） |
| [r08-attiny-pinout-008.md](./r08-attiny-pinout-008.md) | 引脚映射 | attiny | 摄像头采集与接口：摄像头串口链路 通道与速率 | ATtiny 引脚映射速查表：摄像头串口链路 通道与速率（ATtiny25/45/85 · R08-008） |
| [r08-attiny-pinout-009.md](./r08-attiny-pinout-009.md) | 引脚映射 | attiny | 显示接口与图形：SPI 屏初始化与通道核对 | ATtiny 引脚映射速查表：SPI 屏初始化与通道核对（ATtiny1616（tinyAVR 1-series） · R08-009） |
| [r08-attiny-pinout-010.md](./r08-attiny-pinout-010.md) | 引脚映射 | attiny | 边缘 AI 推理与加速：模型算子与内存规划 | ATtiny 引脚映射速查表：模型算子与内存规划（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-010） |
| [r08-attiny-pinout-011.md](./r08-attiny-pinout-011.md) | 引脚映射 | attiny | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | ATtiny 引脚映射速查表：I2C OLED 地址与页刷新（ATtiny85-20PU · R08-011） |
| [r08-attiny-periph-001.md](./r08-attiny-periph-001.md) | 外设/寄存器 | attiny | 摄像头采集与接口：摄像头模块时钟与帧同步 | ATtiny 外设/寄存器速查表：摄像头模块时钟与帧同步（ATtiny84A · R08-001） |
| [r08-attiny-periph-002.md](./r08-attiny-periph-002.md) | 外设/寄存器 | attiny | 显示接口与图形：小屏显示输出配置 | ATtiny 外设/寄存器速查表：小屏显示输出配置（ATtiny25/45/85 · R08-002） |
| [r08-attiny-periph-003.md](./r08-attiny-periph-003.md) | 外设/寄存器 | attiny | 边缘 AI 推理与加速：推理时延测量 | ATtiny 外设/寄存器速查表：推理时延测量（ATtiny1616（tinyAVR 1-series） · R08-003） |
| [r08-attiny-periph-004.md](./r08-attiny-periph-004.md) | 外设/寄存器 | attiny | SPI/I2C 屏与触摸：字库与位图存储布局 | ATtiny 外设/寄存器速查表：字库与位图存储布局（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-004） |
| [r08-attiny-periph-005.md](./r08-attiny-periph-005.md) | 外设/寄存器 | attiny | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | ATtiny 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（ATtiny85-20PU · R08-005） |
| [r08-attiny-periph-006.md](./r08-attiny-periph-006.md) | 外设/寄存器 | attiny | 摄像头采集与接口：帧缓冲与缓冲读取 | ATtiny 外设/寄存器速查表：帧缓冲与缓冲读取（ATtiny84A · R08-006） |
| [r08-attiny-periph-007.md](./r08-attiny-periph-007.md) | 外设/寄存器 | attiny | 显示接口与图形：显示图层与窗口裁剪 | ATtiny 外设/寄存器速查表：显示图层与窗口裁剪（ATtiny25/45/85 · R08-007） |
| [r08-attiny-periph-008.md](./r08-attiny-periph-008.md) | 外设/寄存器 | attiny | 边缘 AI 推理与加速：摄像头推理流水线 | ATtiny 外设/寄存器速查表：摄像头推理流水线（ATtiny1616（tinyAVR 1-series） · R08-008） |
| [r08-attiny-periph-009.md](./r08-attiny-periph-009.md) | 外设/寄存器 | attiny | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ATtiny 外设/寄存器速查表：LVGL 缓冲与刷新区域（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-009） |
| [r08-attiny-wiring-001.md](./r08-attiny-wiring-001.md) | 模块接线 | attiny | 边缘 AI 推理与加速：CPU/TinyML 推理 | ATtiny 模块接线速查表：CPU/TinyML 推理（ATtiny25/45/85 · R08-001） |
| [r08-attiny-wiring-002.md](./r08-attiny-wiring-002.md) | 模块接线 | attiny | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ATtiny 模块接线速查表：背光 PWM 调光频率（ATtiny1616（tinyAVR 1-series） · R08-002） |
| [r08-attiny-wiring-003.md](./r08-attiny-wiring-003.md) | 模块接线 | attiny | 音频接口与采集：ADC 麦克风采样与偏置 | ATtiny 模块接线速查表：ADC 麦克风采样与偏置（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-003） |
| [r08-attiny-wiring-004.md](./r08-attiny-wiring-004.md) | 模块接线 | attiny | 摄像头采集与接口：自动曝光与白平衡 | ATtiny 模块接线速查表：自动曝光与白平衡（ATtiny85-20PU · R08-004） |
| [r08-attiny-wiring-005.md](./r08-attiny-wiring-005.md) | 模块接线 | attiny | 显示接口与图形：帧缓冲双缓冲与撕裂 | ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂（ATtiny84A · R08-005） |
| [r08-attiny-toolchain-001.md](./r08-attiny-toolchain-001.md) | 工具链命令 | attiny | 音频接口与采集：音频采样率换算 | ATtiny 工具链命令速查表：音频采样率换算（ATtiny1616（tinyAVR 1-series） · R08-001） |
| [r08-attiny-toolchain-002.md](./r08-attiny-toolchain-002.md) | 工具链命令 | attiny | 摄像头采集与接口：摄像头供电与去耦 | ATtiny 工具链命令速查表：摄像头供电与去耦（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-002） |
| [r08-attiny-toolchain-003.md](./r08-attiny-toolchain-003.md) | 工具链命令 | attiny | 显示接口与图形：显示电源上电时序 | ATtiny 工具链命令速查表：显示电源上电时序（ATtiny85-20PU · R08-003） |
| [r08-attiny-toolchain-004.md](./r08-attiny-toolchain-004.md) | 工具链命令 | attiny | 边缘 AI 推理与加速：关键词唤醒 KWS | ATtiny 工具链命令速查表：关键词唤醒 KWS（ATtiny84A · R08-004） |
| [r08-attiny-toolchain-005.md](./r08-attiny-toolchain-005.md) | 工具链命令 | attiny | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | ATtiny 工具链命令速查表：SPI 屏 单字节轮询刷新（ATtiny25/45/85 · R08-005） |
| [r08-attiny-toolchain-006.md](./r08-attiny-toolchain-006.md) | 工具链命令 | attiny | 音频接口与采集：音频缓冲欠载处理 | ATtiny 工具链命令速查表：音频缓冲欠载处理（ATtiny1616（tinyAVR 1-series） · R08-006） |
| [r08-attiny-toolchain-007.md](./r08-attiny-toolchain-007.md) | 工具链命令 | attiny | 摄像头采集与接口：排线长度与信号完整性 | ATtiny 工具链命令速查表：排线长度与信号完整性（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-007） |
| [r08-attiny-error-001.md](./r08-attiny-error-001.md) | 错误码 | attiny | 显示接口与图形：窗口叠加与透明色 | ATtiny 错误码速查表：窗口叠加与透明色（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-001） |
| [r08-attiny-error-002.md](./r08-attiny-error-002.md) | 错误码 | attiny | 边缘 AI 推理与加速：内存带宽与推理 | ATtiny 错误码速查表：内存带宽与推理（ATtiny85-20PU · R08-002） |
| [r08-attiny-error-003.md](./r08-attiny-error-003.md) | 错误码 | attiny | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ATtiny 错误码速查表：RGB565 颜色格式转换（ATtiny84A · R08-003） |
| [r08-attiny-error-004.md](./r08-attiny-error-004.md) | 错误码 | attiny | 音频接口与采集：音频回环测试方法 | ATtiny 错误码速查表：音频回环测试方法（ATtiny25/45/85 · R08-004） |
| [r08-attiny-api-001.md](./r08-attiny-api-001.md) | API 对照 | attiny | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ATtiny API 对照速查表：OLED 对比度与偏压设置（ATtiny85-20PU · R08-001） |
| [r08-attiny-api-002.md](./r08-attiny-api-002.md) | API 对照 | attiny | 音频接口与采集：麦克风增益与高通滤波 | ATtiny API 对照速查表：麦克风增益与高通滤波（ATtiny84A · R08-002） |
| [r08-attiny-api-003.md](./r08-attiny-api-003.md) | API 对照 | attiny | 摄像头采集与接口：摄像头时钟干扰 | ATtiny API 对照速查表：摄像头时钟干扰（ATtiny25/45/85 · R08-003） |
| [r08-attiny-api-004.md](./r08-attiny-api-004.md) | API 对照 | attiny | 显示接口与图形：图形显示管线 | ATtiny API 对照速查表：图形显示管线（ATtiny1616（tinyAVR 1-series） · R08-004） |
| [r08-attiny-porting-001.md](./r08-attiny-porting-001.md) | 移植/验证 | attiny | 摄像头采集与接口：摄像头待机功耗 | ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——摄像头待机功耗（ATmega32U4 → ATtiny · R08-001） |
| [r08-attiny-porting-002.md](./r08-attiny-porting-002.md) | 移植/验证 | attiny | 显示接口与图形：显示撕裂与刷新同步 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——显示撕裂与刷新同步（ATmega328P → ATtiny · R08-002） |
| [r08-attiny-porting-003.md](./r08-attiny-porting-003.md) | 移植/验证 | attiny | 边缘 AI 推理与加速：边缘模型存储与加载 | ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——边缘模型存储与加载（STM32F1 → ATtiny · R08-003） |
| [r08-attiny-porting-004.md](./r08-attiny-porting-004.md) | 移植/验证 | attiny | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ATtiny 移植/验证速查表：从 其他 AVR 迁到 ATtiny——低功耗显示刷新策略（其他 AVR → ATtiny · R08-004） |
| [r08-attiny-porting-005.md](./r08-attiny-porting-005.md) | 移植/验证 | attiny | 音频接口与采集：音频 THD 测量 | ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——音频 THD 测量（ATmega328P → ATtiny · R08-005） |
| [r08-avr-other-pinout-001.md](./r08-avr-other-pinout-001.md) | 引脚映射 | avr-other | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 其他 AVR 引脚映射速查表：SPI 屏片选与 DC 时序（ATmega168PA · R08-001） |
| [r08-avr-other-pinout-002.md](./r08-avr-other-pinout-002.md) | 引脚映射 | avr-other | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 其他 AVR 引脚映射速查表：定时器/PWM 音频时钟与采样率（ATmega1284P · R08-002） |
| [r08-avr-other-pinout-003.md](./r08-avr-other-pinout-003.md) | 引脚映射 | avr-other | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 其他 AVR 引脚映射速查表：SPI/UART 摄像头模块时序（ATmega4809（megaAVR 0-series） · R08-003） |
| [r08-avr-other-pinout-004.md](./r08-avr-other-pinout-004.md) | 引脚映射 | avr-other | 显示接口与图形：小尺寸 SPI 屏行场同步 | 其他 AVR 引脚映射速查表：小尺寸 SPI 屏行场同步（AT90USB1286 · R08-004） |
| [r08-avr-other-pinout-005.md](./r08-avr-other-pinout-005.md) | 引脚映射 | avr-other | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 其他 AVR 引脚映射速查表：TinyML 模型量化 int8（ATmega128A · R08-005） |
| [r08-avr-other-pinout-006.md](./r08-avr-other-pinout-006.md) | 引脚映射 | avr-other | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 其他 AVR 引脚映射速查表：SPI 时钟频率与刷新率（ATtiny412 · R08-006） |
| [r08-avr-other-pinout-007.md](./r08-avr-other-pinout-007.md) | 引脚映射 | avr-other | 音频接口与采集：PWM 音频位宽与占空比 | 其他 AVR 引脚映射速查表：PWM 音频位宽与占空比（ATmega168PA · R08-007） |
| [r08-avr-other-pinout-008.md](./r08-avr-other-pinout-008.md) | 引脚映射 | avr-other | 摄像头采集与接口：摄像头串口链路 通道与速率 | 其他 AVR 引脚映射速查表：摄像头串口链路 通道与速率（ATmega1284P · R08-008） |
| [r08-avr-other-pinout-009.md](./r08-avr-other-pinout-009.md) | 引脚映射 | avr-other | 显示接口与图形：SPI 屏初始化与通道核对 | 其他 AVR 引脚映射速查表：SPI 屏初始化与通道核对（ATmega4809（megaAVR 0-series） · R08-009） |
| [r08-avr-other-pinout-010.md](./r08-avr-other-pinout-010.md) | 引脚映射 | avr-other | 边缘 AI 推理与加速：模型算子与内存规划 | 其他 AVR 引脚映射速查表：模型算子与内存规划（AT90USB1286 · R08-010） |
| [r08-avr-other-pinout-011.md](./r08-avr-other-pinout-011.md) | 引脚映射 | avr-other | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 其他 AVR 引脚映射速查表：I2C OLED 地址与页刷新（ATmega128A · R08-011） |
| [r08-avr-other-pinout-012.md](./r08-avr-other-pinout-012.md) | 引脚映射 | avr-other | 音频接口与采集：音频环形缓冲与更新 | 其他 AVR 引脚映射速查表：音频环形缓冲与更新（ATtiny412 · R08-012） |
| [r08-avr-other-pinout-013.md](./r08-avr-other-pinout-013.md) | 引脚映射 | avr-other | 摄像头采集与接口：摄像头 I2C 配置寄存器 | 其他 AVR 引脚映射速查表：摄像头 I2C 配置寄存器（ATmega168PA · R08-013） |
| [r08-avr-other-pinout-014.md](./r08-avr-other-pinout-014.md) | 引脚映射 | avr-other | 显示接口与图形：SPI 屏与排线 | 其他 AVR 引脚映射速查表：SPI 屏与排线（ATmega1284P · R08-014） |
| [r08-avr-other-periph-001.md](./r08-avr-other-periph-001.md) | 外设/寄存器 | avr-other | 摄像头采集与接口：摄像头模块时钟与帧同步 | 其他 AVR 外设/寄存器速查表：摄像头模块时钟与帧同步（ATmega1284P · R08-001） |
| [r08-avr-other-periph-002.md](./r08-avr-other-periph-002.md) | 外设/寄存器 | avr-other | 显示接口与图形：小屏显示输出配置 | 其他 AVR 外设/寄存器速查表：小屏显示输出配置（ATmega4809（megaAVR 0-series） · R08-002） |
| [r08-avr-other-periph-003.md](./r08-avr-other-periph-003.md) | 外设/寄存器 | avr-other | 边缘 AI 推理与加速：推理时延测量 | 其他 AVR 外设/寄存器速查表：推理时延测量（AT90USB1286 · R08-003） |
| [r08-avr-other-periph-004.md](./r08-avr-other-periph-004.md) | 外设/寄存器 | avr-other | SPI/I2C 屏与触摸：字库与位图存储布局 | 其他 AVR 外设/寄存器速查表：字库与位图存储布局（ATmega128A · R08-004） |
| [r08-avr-other-periph-005.md](./r08-avr-other-periph-005.md) | 外设/寄存器 | avr-other | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 其他 AVR 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（ATtiny412 · R08-005） |
| [r08-avr-other-periph-006.md](./r08-avr-other-periph-006.md) | 外设/寄存器 | avr-other | 摄像头采集与接口：帧缓冲与缓冲读取 | 其他 AVR 外设/寄存器速查表：帧缓冲与缓冲读取（ATmega168PA · R08-006） |
| [r08-avr-other-periph-007.md](./r08-avr-other-periph-007.md) | 外设/寄存器 | avr-other | 显示接口与图形：显示图层与窗口裁剪 | 其他 AVR 外设/寄存器速查表：显示图层与窗口裁剪（ATmega1284P · R08-007） |
| [r08-avr-other-periph-008.md](./r08-avr-other-periph-008.md) | 外设/寄存器 | avr-other | 边缘 AI 推理与加速：摄像头推理流水线 | 其他 AVR 外设/寄存器速查表：摄像头推理流水线（ATmega4809（megaAVR 0-series） · R08-008） |
| [r08-avr-other-periph-009.md](./r08-avr-other-periph-009.md) | 外设/寄存器 | avr-other | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 其他 AVR 外设/寄存器速查表：LVGL 缓冲与刷新区域（AT90USB1286 · R08-009） |
| [r08-avr-other-periph-010.md](./r08-avr-other-periph-010.md) | 外设/寄存器 | avr-other | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 其他 AVR 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（ATmega128A · R08-010） |
| [r08-avr-other-periph-011.md](./r08-avr-other-periph-011.md) | 外设/寄存器 | avr-other | 摄像头采集与接口：JPEG 帧获取与解码 | 其他 AVR 外设/寄存器速查表：JPEG 帧获取与解码（ATtiny412 · R08-011） |
| [r08-avr-other-periph-012.md](./r08-avr-other-periph-012.md) | 外设/寄存器 | avr-other | 显示接口与图形：缓冲/CPU 图形填充 | 其他 AVR 外设/寄存器速查表：缓冲/CPU 图形填充（ATmega168PA · R08-012） |
| [r08-avr-other-wiring-001.md](./r08-avr-other-wiring-001.md) | 模块接线 | avr-other | 边缘 AI 推理与加速：CPU/TinyML 推理 | 其他 AVR 模块接线速查表：CPU/TinyML 推理（ATmega4809（megaAVR 0-series） · R08-001） |
| [r08-avr-other-wiring-002.md](./r08-avr-other-wiring-002.md) | 模块接线 | avr-other | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 其他 AVR 模块接线速查表：背光 PWM 调光频率（AT90USB1286 · R08-002） |
| [r08-avr-other-wiring-003.md](./r08-avr-other-wiring-003.md) | 模块接线 | avr-other | 音频接口与采集：ADC 麦克风采样与偏置 | 其他 AVR 模块接线速查表：ADC 麦克风采样与偏置（ATmega128A · R08-003） |
| [r08-avr-other-wiring-004.md](./r08-avr-other-wiring-004.md) | 模块接线 | avr-other | 摄像头采集与接口：自动曝光与白平衡 | 其他 AVR 模块接线速查表：自动曝光与白平衡（ATtiny412 · R08-004） |
| [r08-avr-other-wiring-005.md](./r08-avr-other-wiring-005.md) | 模块接线 | avr-other | 显示接口与图形：帧缓冲双缓冲与撕裂 | 其他 AVR 模块接线速查表：帧缓冲双缓冲与撕裂（ATmega168PA · R08-005） |
| [r08-avr-other-wiring-006.md](./r08-avr-other-wiring-006.md) | 模块接线 | avr-other | 边缘 AI 推理与加速：模型转换与校准集 | 其他 AVR 模块接线速查表：模型转换与校准集（ATmega1284P · R08-006） |
| [r08-avr-other-wiring-007.md](./r08-avr-other-wiring-007.md) | 模块接线 | avr-other | SPI/I2C 屏与触摸：SPI 屏初始化序列 | 其他 AVR 模块接线速查表：SPI 屏初始化序列（ATmega4809（megaAVR 0-series） · R08-007） |
| [r08-avr-other-toolchain-001.md](./r08-avr-other-toolchain-001.md) | 工具链命令 | avr-other | 音频接口与采集：音频采样率换算 | 其他 AVR 工具链命令速查表：音频采样率换算（AT90USB1286 · R08-001） |
| [r08-avr-other-toolchain-002.md](./r08-avr-other-toolchain-002.md) | 工具链命令 | avr-other | 摄像头采集与接口：摄像头供电与去耦 | 其他 AVR 工具链命令速查表：摄像头供电与去耦（ATmega128A · R08-002） |
| [r08-avr-other-toolchain-003.md](./r08-avr-other-toolchain-003.md) | 工具链命令 | avr-other | 显示接口与图形：显示电源上电时序 | 其他 AVR 工具链命令速查表：显示电源上电时序（ATtiny412 · R08-003） |
| [r08-avr-other-toolchain-004.md](./r08-avr-other-toolchain-004.md) | 工具链命令 | avr-other | 边缘 AI 推理与加速：关键词唤醒 KWS | 其他 AVR 工具链命令速查表：关键词唤醒 KWS（ATmega168PA · R08-004） |
| [r08-avr-other-toolchain-005.md](./r08-avr-other-toolchain-005.md) | 工具链命令 | avr-other | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | 其他 AVR 工具链命令速查表：SPI 屏 单字节轮询刷新（ATmega1284P · R08-005） |
| [r08-avr-other-toolchain-006.md](./r08-avr-other-toolchain-006.md) | 工具链命令 | avr-other | 音频接口与采集：音频缓冲欠载处理 | 其他 AVR 工具链命令速查表：音频缓冲欠载处理（ATmega4809（megaAVR 0-series） · R08-006） |
| [r08-avr-other-toolchain-007.md](./r08-avr-other-toolchain-007.md) | 工具链命令 | avr-other | 摄像头采集与接口：排线长度与信号完整性 | 其他 AVR 工具链命令速查表：排线长度与信号完整性（AT90USB1286 · R08-007） |
| [r08-avr-other-toolchain-008.md](./r08-avr-other-toolchain-008.md) | 工具链命令 | avr-other | 显示接口与图形：屏初始化命令序列 | 其他 AVR 工具链命令速查表：屏初始化命令序列（ATmega128A · R08-008） |
| [r08-avr-other-toolchain-009.md](./r08-avr-other-toolchain-009.md) | 工具链命令 | avr-other | 边缘 AI 推理与加速：视觉唤醒词 | 其他 AVR 工具链命令速查表：视觉唤醒词（ATtiny412 · R08-009） |
| [r08-avr-other-error-001.md](./r08-avr-other-error-001.md) | 错误码 | avr-other | 显示接口与图形：窗口叠加与透明色 | 其他 AVR 错误码速查表：窗口叠加与透明色（ATmega128A · R08-001） |
| [r08-avr-other-error-002.md](./r08-avr-other-error-002.md) | 错误码 | avr-other | 边缘 AI 推理与加速：内存带宽与推理 | 其他 AVR 错误码速查表：内存带宽与推理（ATtiny412 · R08-002） |
| [r08-avr-other-error-003.md](./r08-avr-other-error-003.md) | 错误码 | avr-other | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 其他 AVR 错误码速查表：RGB565 颜色格式转换（ATmega168PA · R08-003） |
| [r08-avr-other-error-004.md](./r08-avr-other-error-004.md) | 错误码 | avr-other | 音频接口与采集：音频回环测试方法 | 其他 AVR 错误码速查表：音频回环测试方法（ATmega1284P · R08-004） |
| [r08-avr-other-error-005.md](./r08-avr-other-error-005.md) | 错误码 | avr-other | 摄像头采集与接口：摄像头帧丢弃排查 | 其他 AVR 错误码速查表：摄像头帧丢弃排查（ATmega4809（megaAVR 0-series） · R08-005） |
| [r08-avr-other-error-006.md](./r08-avr-other-error-006.md) | 错误码 | avr-other | 显示接口与图形：显示色彩格式与色深 | 其他 AVR 错误码速查表：显示色彩格式与色深（AT90USB1286 · R08-006） |
| [r08-avr-other-api-001.md](./r08-avr-other-api-001.md) | API 对照 | avr-other | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 其他 AVR API 对照速查表：OLED 对比度与偏压设置（ATtiny412 · R08-001） |
| [r08-avr-other-api-002.md](./r08-avr-other-api-002.md) | API 对照 | avr-other | 音频接口与采集：麦克风增益与高通滤波 | 其他 AVR API 对照速查表：麦克风增益与高通滤波（ATmega168PA · R08-002） |
| [r08-avr-other-api-003.md](./r08-avr-other-api-003.md) | API 对照 | avr-other | 摄像头采集与接口：摄像头时钟干扰 | 其他 AVR API 对照速查表：摄像头时钟干扰（ATmega1284P · R08-003） |
| [r08-avr-other-api-004.md](./r08-avr-other-api-004.md) | API 对照 | avr-other | 显示接口与图形：图形显示管线 | 其他 AVR API 对照速查表：图形显示管线（ATmega4809（megaAVR 0-series） · R08-004） |
| [r08-avr-other-api-005.md](./r08-avr-other-api-005.md) | API 对照 | avr-other | 边缘 AI 推理与加速：推理功耗与散热 | 其他 AVR API 对照速查表：推理功耗与散热（AT90USB1286 · R08-005） |
| [r08-avr-other-api-006.md](./r08-avr-other-api-006.md) | API 对照 | avr-other | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 其他 AVR API 对照速查表：TFT 复位与上电时序（ATmega128A · R08-006） |
| [r08-avr-other-porting-001.md](./r08-avr-other-porting-001.md) | 移植/验证 | avr-other | 摄像头采集与接口：摄像头待机功耗 | 其他 AVR 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 其他 AVR——摄像头待机功耗（AVR 工具链/熔丝/ISP → 其他 AVR · R08-001） |
| [r08-avr-other-porting-002.md](./r08-avr-other-porting-002.md) | 移植/验证 | avr-other | 显示接口与图形：显示撕裂与刷新同步 | 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——显示撕裂与刷新同步（ATtiny → 其他 AVR · R08-002） |
| [r08-avr-other-porting-003.md](./r08-avr-other-porting-003.md) | 移植/验证 | avr-other | 边缘 AI 推理与加速：边缘模型存储与加载 | 其他 AVR 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 其他 AVR——边缘模型存储与加载（AVR 工具链/熔丝/ISP → 其他 AVR · R08-003） |
| [r08-avr-other-porting-004.md](./r08-avr-other-porting-004.md) | 移植/验证 | avr-other | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——低功耗显示刷新策略（ATmega328P → 其他 AVR · R08-004） |
| [r08-avr-other-porting-005.md](./r08-avr-other-porting-005.md) | 移植/验证 | avr-other | 音频接口与采集：音频 THD 测量 | 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——音频 THD 测量（ATmega32U4 → 其他 AVR · R08-005） |
| [r08-avr-other-porting-006.md](./r08-avr-other-porting-006.md) | 移植/验证 | avr-other | 摄像头采集与接口：图像校验与坏帧 | 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——图像校验与坏帧（ATmega328P → 其他 AVR · R08-006） |
| [r08-avr-toolchain-pinout-001.md](./r08-avr-toolchain-pinout-001.md) | 引脚映射 | avr-toolchain | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | AVR 工具链/熔丝/ISP 引脚映射速查表：SPI 屏片选与 DC 时序（avr-gcc 14.2 + avrdude 8.1 · R08-001） |
| [r08-avr-toolchain-pinout-002.md](./r08-avr-toolchain-pinout-002.md) | 引脚映射 | avr-toolchain | 音频接口与采集：定时器/PWM 音频时钟与采样率 | AVR 工具链/熔丝/ISP 引脚映射速查表：定时器/PWM 音频时钟与采样率（Arduino CLI 1.2.x · R08-002） |
| [r08-avr-toolchain-pinout-003.md](./r08-avr-toolchain-pinout-003.md) | 引脚映射 | avr-toolchain | 摄像头采集与接口：SPI/UART 摄像头模块时序 | AVR 工具链/熔丝/ISP 引脚映射速查表：SPI/UART 摄像头模块时序（PlatformIO 6.x · R08-003） |
| [r08-avr-toolchain-pinout-004.md](./r08-avr-toolchain-pinout-004.md) | 引脚映射 | avr-toolchain | 显示接口与图形：小尺寸 SPI 屏行场同步 | AVR 工具链/熔丝/ISP 引脚映射速查表：小尺寸 SPI 屏行场同步（USBasp / Arduino as ISP · R08-004） |
| [r08-avr-toolchain-pinout-005.md](./r08-avr-toolchain-pinout-005.md) | 引脚映射 | avr-toolchain | 边缘 AI 推理与加速：TinyML 模型量化 int8 | AVR 工具链/熔丝/ISP 引脚映射速查表：TinyML 模型量化 int8（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R08-005） |
| [r08-avr-toolchain-pinout-006.md](./r08-avr-toolchain-pinout-006.md) | 引脚映射 | avr-toolchain | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | AVR 工具链/熔丝/ISP 引脚映射速查表：SPI 时钟频率与刷新率（avr-gcc 14.2 + avrdude 8.1 · R08-006） |
| [r08-avr-toolchain-pinout-007.md](./r08-avr-toolchain-pinout-007.md) | 引脚映射 | avr-toolchain | 音频接口与采集：PWM 音频位宽与占空比 | AVR 工具链/熔丝/ISP 引脚映射速查表：PWM 音频位宽与占空比（Arduino CLI 1.2.x · R08-007） |
| [r08-avr-toolchain-pinout-008.md](./r08-avr-toolchain-pinout-008.md) | 引脚映射 | avr-toolchain | 摄像头采集与接口：摄像头串口链路 通道与速率 | AVR 工具链/熔丝/ISP 引脚映射速查表：摄像头串口链路 通道与速率（PlatformIO 6.x · R08-008） |
| [r08-avr-toolchain-pinout-009.md](./r08-avr-toolchain-pinout-009.md) | 引脚映射 | avr-toolchain | 显示接口与图形：SPI 屏初始化与通道核对 | AVR 工具链/熔丝/ISP 引脚映射速查表：SPI 屏初始化与通道核对（USBasp / Arduino as ISP · R08-009） |
| [r08-avr-toolchain-periph-001.md](./r08-avr-toolchain-periph-001.md) | 外设/寄存器 | avr-toolchain | 摄像头采集与接口：摄像头模块时钟与帧同步 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：摄像头模块时钟与帧同步（Arduino CLI 1.2.x · R08-001） |
| [r08-avr-toolchain-periph-002.md](./r08-avr-toolchain-periph-002.md) | 外设/寄存器 | avr-toolchain | 显示接口与图形：小屏显示输出配置 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：小屏显示输出配置（PlatformIO 6.x · R08-002） |
| [r08-avr-toolchain-periph-003.md](./r08-avr-toolchain-periph-003.md) | 外设/寄存器 | avr-toolchain | 边缘 AI 推理与加速：推理时延测量 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：推理时延测量（USBasp / Arduino as ISP · R08-003） |
| [r08-avr-toolchain-periph-004.md](./r08-avr-toolchain-periph-004.md) | 外设/寄存器 | avr-toolchain | SPI/I2C 屏与触摸：字库与位图存储布局 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：字库与位图存储布局（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R08-004） |
| [r08-avr-toolchain-periph-005.md](./r08-avr-toolchain-periph-005.md) | 外设/寄存器 | avr-toolchain | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（avr-gcc 14.2 + avrdude 8.1 · R08-005） |
| [r08-avr-toolchain-periph-006.md](./r08-avr-toolchain-periph-006.md) | 外设/寄存器 | avr-toolchain | 摄像头采集与接口：帧缓冲与缓冲读取 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：帧缓冲与缓冲读取（Arduino CLI 1.2.x · R08-006） |
| [r08-avr-toolchain-periph-007.md](./r08-avr-toolchain-periph-007.md) | 外设/寄存器 | avr-toolchain | 显示接口与图形：显示图层与窗口裁剪 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：显示图层与窗口裁剪（PlatformIO 6.x · R08-007） |
| [r08-avr-toolchain-periph-008.md](./r08-avr-toolchain-periph-008.md) | 外设/寄存器 | avr-toolchain | 边缘 AI 推理与加速：摄像头推理流水线 | AVR 工具链/熔丝/ISP 外设/寄存器速查表：摄像头推理流水线（USBasp / Arduino as ISP · R08-008） |
| [r08-avr-toolchain-wiring-001.md](./r08-avr-toolchain-wiring-001.md) | 模块接线 | avr-toolchain | 边缘 AI 推理与加速：CPU/TinyML 推理 | AVR 工具链/熔丝/ISP 模块接线速查表：CPU/TinyML 推理（PlatformIO 6.x · R08-001） |
| [r08-avr-toolchain-wiring-002.md](./r08-avr-toolchain-wiring-002.md) | 模块接线 | avr-toolchain | SPI/I2C 屏与触摸：背光 PWM 调光频率 | AVR 工具链/熔丝/ISP 模块接线速查表：背光 PWM 调光频率（USBasp / Arduino as ISP · R08-002） |
| [r08-avr-toolchain-wiring-003.md](./r08-avr-toolchain-wiring-003.md) | 模块接线 | avr-toolchain | 音频接口与采集：ADC 麦克风采样与偏置 | AVR 工具链/熔丝/ISP 模块接线速查表：ADC 麦克风采样与偏置（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R08-003） |
| [r08-avr-toolchain-wiring-004.md](./r08-avr-toolchain-wiring-004.md) | 模块接线 | avr-toolchain | 摄像头采集与接口：自动曝光与白平衡 | AVR 工具链/熔丝/ISP 模块接线速查表：自动曝光与白平衡（avr-gcc 14.2 + avrdude 8.1 · R08-004） |
| [r08-avr-toolchain-wiring-005.md](./r08-avr-toolchain-wiring-005.md) | 模块接线 | avr-toolchain | 显示接口与图形：帧缓冲双缓冲与撕裂 | AVR 工具链/熔丝/ISP 模块接线速查表：帧缓冲双缓冲与撕裂（Arduino CLI 1.2.x · R08-005） |
| [r08-avr-toolchain-toolchain-001.md](./r08-avr-toolchain-toolchain-001.md) | 工具链命令 | avr-toolchain | 音频接口与采集：音频采样率换算 | AVR 工具链/熔丝/ISP 工具链命令速查表：音频采样率换算（USBasp / Arduino as ISP · R08-001） |
| [r08-avr-toolchain-toolchain-002.md](./r08-avr-toolchain-toolchain-002.md) | 工具链命令 | avr-toolchain | 摄像头采集与接口：摄像头供电与去耦 | AVR 工具链/熔丝/ISP 工具链命令速查表：摄像头供电与去耦（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R08-002） |
| [r08-avr-toolchain-toolchain-003.md](./r08-avr-toolchain-toolchain-003.md) | 工具链命令 | avr-toolchain | 显示接口与图形：显示电源上电时序 | AVR 工具链/熔丝/ISP 工具链命令速查表：显示电源上电时序（avr-gcc 14.2 + avrdude 8.1 · R08-003） |
| [r08-avr-toolchain-toolchain-004.md](./r08-avr-toolchain-toolchain-004.md) | 工具链命令 | avr-toolchain | 边缘 AI 推理与加速：关键词唤醒 KWS | AVR 工具链/熔丝/ISP 工具链命令速查表：关键词唤醒 KWS（Arduino CLI 1.2.x · R08-004） |
| [r08-avr-toolchain-toolchain-005.md](./r08-avr-toolchain-toolchain-005.md) | 工具链命令 | avr-toolchain | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | AVR 工具链/熔丝/ISP 工具链命令速查表：SPI 屏 单字节轮询刷新（PlatformIO 6.x · R08-005） |
| [r08-avr-toolchain-toolchain-006.md](./r08-avr-toolchain-toolchain-006.md) | 工具链命令 | avr-toolchain | 音频接口与采集：音频缓冲欠载处理 | AVR 工具链/熔丝/ISP 工具链命令速查表：音频缓冲欠载处理（USBasp / Arduino as ISP · R08-006） |
| [r08-avr-toolchain-error-001.md](./r08-avr-toolchain-error-001.md) | 错误码 | avr-toolchain | 显示接口与图形：窗口叠加与透明色 | AVR 工具链/熔丝/ISP 错误码速查表：窗口叠加与透明色（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R08-001） |
| [r08-avr-toolchain-error-002.md](./r08-avr-toolchain-error-002.md) | 错误码 | avr-toolchain | 边缘 AI 推理与加速：内存带宽与推理 | AVR 工具链/熔丝/ISP 错误码速查表：内存带宽与推理（avr-gcc 14.2 + avrdude 8.1 · R08-002） |
| [r08-avr-toolchain-error-003.md](./r08-avr-toolchain-error-003.md) | 错误码 | avr-toolchain | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | AVR 工具链/熔丝/ISP 错误码速查表：RGB565 颜色格式转换（Arduino CLI 1.2.x · R08-003） |
| [r08-avr-toolchain-error-004.md](./r08-avr-toolchain-error-004.md) | 错误码 | avr-toolchain | 音频接口与采集：音频回环测试方法 | AVR 工具链/熔丝/ISP 错误码速查表：音频回环测试方法（PlatformIO 6.x · R08-004） |
| [r08-avr-toolchain-api-001.md](./r08-avr-toolchain-api-001.md) | API 对照 | avr-toolchain | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | AVR 工具链/熔丝/ISP API 对照速查表：OLED 对比度与偏压设置（avr-gcc 14.2 + avrdude 8.1 · R08-001） |
| [r08-avr-toolchain-api-002.md](./r08-avr-toolchain-api-002.md) | API 对照 | avr-toolchain | 音频接口与采集：麦克风增益与高通滤波 | AVR 工具链/熔丝/ISP API 对照速查表：麦克风增益与高通滤波（Arduino CLI 1.2.x · R08-002） |
| [r08-avr-toolchain-api-003.md](./r08-avr-toolchain-api-003.md) | API 对照 | avr-toolchain | 摄像头采集与接口：摄像头时钟干扰 | AVR 工具链/熔丝/ISP API 对照速查表：摄像头时钟干扰（PlatformIO 6.x · R08-003） |
| [r08-avr-toolchain-api-004.md](./r08-avr-toolchain-api-004.md) | API 对照 | avr-toolchain | 显示接口与图形：图形显示管线 | AVR 工具链/熔丝/ISP API 对照速查表：图形显示管线（USBasp / Arduino as ISP · R08-004） |
| [r08-avr-toolchain-porting-001.md](./r08-avr-toolchain-porting-001.md) | 移植/验证 | avr-toolchain | 摄像头采集与接口：摄像头待机功耗 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——摄像头待机功耗（其他 AVR → AVR 工具链/熔丝/ISP · R08-001） |
| [r08-avr-toolchain-porting-002.md](./r08-avr-toolchain-porting-002.md) | 移植/验证 | avr-toolchain | 显示接口与图形：显示撕裂与刷新同步 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——显示撕裂与刷新同步（ATtiny → AVR 工具链/熔丝/ISP · R08-002） |
| [r08-avr-toolchain-porting-003.md](./r08-avr-toolchain-porting-003.md) | 移植/验证 | avr-toolchain | 边缘 AI 推理与加速：边缘模型存储与加载 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega32U4 迁到 AVR 工具链/熔丝/ISP——边缘模型存储与加载（ATmega32U4 → AVR 工具链/熔丝/ISP · R08-003） |
| [r08-avr-toolchain-porting-004.md](./r08-avr-toolchain-porting-004.md) | 移植/验证 | avr-toolchain | SPI/I2C 屏与触摸：低功耗显示刷新策略 | AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——低功耗显示刷新策略（ATmega328P → AVR 工具链/熔丝/ISP · R08-004） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
