---
title: "STM32 各系列 硬件速查表（R01）"
sidebar_label: "STM32 各系列"
---

# STM32 各系列 硬件速查表（R01）

> 本组共 700 张速查表，覆盖 18 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| stm32-f0（STM32F0） | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f1（STM32F1） | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 6、API 对照 7、移植/验证 4 |
| stm32-f2（STM32F2） | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-f3（STM32F3） | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f4（STM32F4） | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 8、移植/验证 5 |
| stm32-f7（STM32F7） | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-g0（STM32G0） | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |
| stm32-g4（STM32G4） | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 7、API 对照 6、移植/验证 4 |
| stm32-h5（STM32H5） | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-h7（STM32H7） | 55 | 引脚映射 11、外设/寄存器 11、模块接线 6、工具链命令 8、错误码 7、API 对照 7、移植/验证 5 |
| stm32-l0（STM32L0） | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-l1（STM32L1） | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-l4（STM32L4/L4+） | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-l5（STM32L5） | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-u0-u5（STM32U0/U5） | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-wb-wl（STM32WB/WL） | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 6、错误码 4、API 对照 4、移植/验证 3 |
| stm32-mp1（STM32MP1） | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 4、错误码 3、API 对照 3、移植/验证 2 |
| stm32-cross（STM32 跨系列） | 30 | 引脚映射 6、外设/寄存器 6、模块接线 4、工具链命令 4、错误码 4、API 对照 4、移植/验证 2 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-stm32-cross-api-001.md](./r01-stm32-cross-api-001.md) | API 对照 | STM32 跨系列 | STM32 跨系列 API 对照速查表：PWM 输出（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-001） |
| [r01-stm32-cross-api-002.md](./r01-stm32-cross-api-002.md) | API 对照 | STM32 跨系列 | STM32 跨系列 API 对照速查表：IWDG 看门狗（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-002） |
| [r01-stm32-cross-api-003.md](./r01-stm32-cross-api-003.md) | API 对照 | STM32 跨系列 | STM32 跨系列 API 对照速查表：UART 初始化发送（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-003） |
| [r01-stm32-cross-api-004.md](./r01-stm32-cross-api-004.md) | API 对照 | STM32 跨系列 | STM32 跨系列 API 对照速查表：GPIO 初始化/输出（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-004） |
| [r01-stm32-cross-error-001.md](./r01-stm32-cross-error-001.md) | 错误码 | STM32 跨系列 | STM32 跨系列 错误码速查表：USB 设备无法枚举 / Unknown device（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-001） |
| [r01-stm32-cross-error-002.md](./r01-stm32-cross-error-002.md) | 错误码 | STM32 跨系列 | STM32 跨系列 错误码速查表：PWM 无输出 / 占空比不对（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-002） |
| [r01-stm32-cross-error-003.md](./r01-stm32-cross-error-003.md) | 错误码 | STM32 跨系列 | STM32 跨系列 错误码速查表：region 'FLASH' overflowed by N byt…（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-003） |
| [r01-stm32-cross-error-004.md](./r01-stm32-cross-error-004.md) | 错误码 | STM32 跨系列 | STM32 跨系列 错误码速查表：HAL_I2C_Master_Transmit() returns …（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-004） |
| [r01-stm32-cross-periph-001.md](./r01-stm32-cross-periph-001.md) | 外设/寄存器 | STM32 跨系列 | STM32 跨系列 外设/寄存器速查表：EXTI / SYSCFG（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-001） |
| [r01-stm32-cross-periph-002.md](./r01-stm32-cross-periph-002.md) | 外设/寄存器 | STM32 跨系列 | STM32 跨系列 外设/寄存器速查表：RNG / CRYP / HASH / PKA（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-002） |
| [r01-stm32-cross-periph-003.md](./r01-stm32-cross-periph-003.md) | 外设/寄存器 | STM32 跨系列 | STM32 跨系列 外设/寄存器速查表：Flash 与启动（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-003） |
| [r01-stm32-cross-periph-004.md](./r01-stm32-cross-periph-004.md) | 外设/寄存器 | STM32 跨系列 | STM32 跨系列 外设/寄存器速查表：LCD / FMC / DCMI / 以太网（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-004） |
| [r01-stm32-cross-periph-005.md](./r01-stm32-cross-periph-005.md) | 外设/寄存器 | STM32 跨系列 | STM32 跨系列 外设/寄存器速查表：EXTI / SYSCFG（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-005） |
| [r01-stm32-cross-periph-006.md](./r01-stm32-cross-periph-006.md) | 外设/寄存器 | STM32 跨系列 | STM32 跨系列 外设/寄存器速查表：RTC / 备份域（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-006） |
| [r01-stm32-cross-pinout-001.md](./r01-stm32-cross-pinout-001.md) | 引脚映射 | STM32 跨系列 | STM32 跨系列 引脚映射速查表：PA1（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-001） |
| [r01-stm32-cross-pinout-002.md](./r01-stm32-cross-pinout-002.md) | 引脚映射 | STM32 跨系列 | STM32 跨系列 引脚映射速查表：PA1（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-002） |
| [r01-stm32-cross-pinout-003.md](./r01-stm32-cross-pinout-003.md) | 引脚映射 | STM32 跨系列 | STM32 跨系列 引脚映射速查表：下载与调试接口（STM32 跨系列）（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-003） |
| [r01-stm32-cross-pinout-004.md](./r01-stm32-cross-pinout-004.md) | 引脚映射 | STM32 跨系列 | STM32 跨系列 引脚映射速查表：3V3 / VDDA / VREF+ / GND（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-004） |
| [r01-stm32-cross-pinout-005.md](./r01-stm32-cross-pinout-005.md) | 引脚映射 | STM32 跨系列 | STM32 跨系列 引脚映射速查表：ADC/模拟输入（STM32 跨系列）（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-005） |
| [r01-stm32-cross-pinout-006.md](./r01-stm32-cross-pinout-006.md) | 引脚映射 | STM32 跨系列 | STM32 跨系列 引脚映射速查表：PC13（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-006） |
| [r01-stm32-cross-porting-001.md](./r01-stm32-cross-porting-001.md) | 移植/验证 | STM32 跨系列 | STM32 跨系列 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-001） |
| [r01-stm32-cross-porting-002.md](./r01-stm32-cross-porting-002.md) | 移植/验证 | STM32 跨系列 | STM32 跨系列 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-002） |
| [r01-stm32-cross-toolchain-001.md](./r01-stm32-cross-toolchain-001.md) | 工具链命令 | STM32 跨系列 | STM32 跨系列 工具链命令速查表：probe-rs 烧录（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-001） |
| [r01-stm32-cross-toolchain-002.md](./r01-stm32-cross-toolchain-002.md) | 工具链命令 | STM32 跨系列 | STM32 跨系列 工具链命令速查表：OpenOCD 烧录（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-002） |
| [r01-stm32-cross-toolchain-003.md](./r01-stm32-cross-toolchain-003.md) | 工具链命令 | STM32 跨系列 | STM32 跨系列 工具链命令速查表：生成 bin/hex（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-003） |
| [r01-stm32-cross-toolchain-004.md](./r01-stm32-cross-toolchain-004.md) | 工具链命令 | STM32 跨系列 | STM32 跨系列 工具链命令速查表：查看尺寸/段（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-004） |
| [r01-stm32-cross-wiring-001.md](./r01-stm32-cross-wiring-001.md) | 模块接线 | STM32 跨系列 | STM32 跨系列 模块接线速查表：SX1278 LoRa（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-001） |
| [r01-stm32-cross-wiring-002.md](./r01-stm32-cross-wiring-002.md) | 模块接线 | STM32 跨系列 | STM32 跨系列 模块接线速查表：INA219 / ADS1115（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-002） |
| [r01-stm32-cross-wiring-003.md](./r01-stm32-cross-wiring-003.md) | 模块接线 | STM32 跨系列 | STM32 跨系列 模块接线速查表：WS2812B 灯带（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-003） |
| [r01-stm32-cross-wiring-004.md](./r01-stm32-cross-wiring-004.md) | 模块接线 | STM32 跨系列 | STM32 跨系列 模块接线速查表：ST7789 SPI TFT（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 · R01-004） |
| [r01-stm32-f0-api-001.md](./r01-stm32-f0-api-001.md) | API 对照 | STM32F0 | STM32F0 API 对照速查表：UART DMA + 空闲中断（STM32F030F4P6 · R01-001） |
| [r01-stm32-f0-api-002.md](./r01-stm32-f0-api-002.md) | API 对照 | STM32F0 | STM32F0 API 对照速查表：UART DMA + 空闲中断（STM32F072C8T6 · R01-002） |
| [r01-stm32-f0-api-003.md](./r01-stm32-f0-api-003.md) | API 对照 | STM32F0 | STM32F0 API 对照速查表：RCC 时钟配置（STM32F030R8T6 · R01-003） |
| [r01-stm32-f0-api-004.md](./r01-stm32-f0-api-004.md) | API 对照 | STM32F0 | STM32F0 API 对照速查表：UART 初始化发送（Nucleo-F072RB · R01-004） |
| [r01-stm32-f0-error-001.md](./r01-stm32-f0-error-001.md) | 错误码 | STM32F0 | STM32F0 错误码速查表：LINK: multiple definition of ...（STM32F030F4P6 · R01-001） |
| [r01-stm32-f0-error-002.md](./r01-stm32-f0-error-002.md) | 错误码 | STM32F0 | STM32F0 错误码速查表：region 'FLASH' overflowed by N byt…（STM32F072C8T6 · R01-002） |
| [r01-stm32-f0-error-003.md](./r01-stm32-f0-error-003.md) | 错误码 | STM32F0 | STM32F0 错误码速查表：Flash 编程失败 / HAL_FLASH_Program 返回错…（STM32F030R8T6 · R01-003） |
| [r01-stm32-f0-error-004.md](./r01-stm32-f0-error-004.md) | 错误码 | STM32F0 | STM32F0 错误码速查表：undefined reference to HAL_GPIO_In…（Nucleo-F072RB · R01-004） |
| [r01-stm32-f0-error-005.md](./r01-stm32-f0-error-005.md) | 错误码 | STM32F0 | STM32F0 错误码速查表：STM32 HAL_Delay 卡死 / SysTick 不工作（STM32F030F4P6 · R01-005） |
| [r01-stm32-f0-periph-001.md](./r01-stm32-f0-periph-001.md) | 外设/寄存器 | STM32F0 | STM32F0 外设/寄存器速查表：EXTI / SYSCFG（STM32F030F4P6 · R01-001） |
| [r01-stm32-f0-periph-002.md](./r01-stm32-f0-periph-002.md) | 外设/寄存器 | STM32F0 | STM32F0 外设/寄存器速查表：系列专属外设/特性（STM32F072C8T6 · R01-002） |
| [r01-stm32-f0-periph-003.md](./r01-stm32-f0-periph-003.md) | 外设/寄存器 | STM32F0 | STM32F0 外设/寄存器速查表：RTC / 备份域（STM32F030R8T6 · R01-003） |
| [r01-stm32-f0-periph-004.md](./r01-stm32-f0-periph-004.md) | 外设/寄存器 | STM32F0 | STM32F0 外设/寄存器速查表：EXTI / SYSCFG（Nucleo-F072RB · R01-004） |
| [r01-stm32-f0-periph-005.md](./r01-stm32-f0-periph-005.md) | 外设/寄存器 | STM32F0 | STM32F0 外设/寄存器速查表：Flash 与启动（STM32F030F4P6 · R01-005） |
| [r01-stm32-f0-periph-006.md](./r01-stm32-f0-periph-006.md) | 外设/寄存器 | STM32F0 | STM32F0 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32F072C8T6 · R01-006） |
| [r01-stm32-f0-periph-007.md](./r01-stm32-f0-periph-007.md) | 外设/寄存器 | STM32F0 | STM32F0 外设/寄存器速查表：DMA / DMAMUX（STM32F030R8T6 · R01-007） |
| [r01-stm32-f0-pinout-001.md](./r01-stm32-f0-pinout-001.md) | 引脚映射 | STM32F0 | STM32F0 引脚映射速查表：PA4（STM32F030F4P6 · R01-001） |
| [r01-stm32-f0-pinout-002.md](./r01-stm32-f0-pinout-002.md) | 引脚映射 | STM32F0 | STM32F0 引脚映射速查表：PA3（STM32F072C8T6 · R01-002） |
| [r01-stm32-f0-pinout-003.md](./r01-stm32-f0-pinout-003.md) | 引脚映射 | STM32F0 | STM32F0 引脚映射速查表：PA9（STM32F030R8T6 · R01-003） |
| [r01-stm32-f0-pinout-004.md](./r01-stm32-f0-pinout-004.md) | 引脚映射 | STM32F0 | STM32F0 引脚映射速查表：PB1（Nucleo-F072RB · R01-004） |
| [r01-stm32-f0-pinout-005.md](./r01-stm32-f0-pinout-005.md) | 引脚映射 | STM32F0 | STM32F0 引脚映射速查表：PA14（STM32F030F4P6 · R01-005） |
| [r01-stm32-f0-pinout-006.md](./r01-stm32-f0-pinout-006.md) | 引脚映射 | STM32F0 | STM32F0 引脚映射速查表：PA1（STM32F072C8T6 · R01-006） |
| [r01-stm32-f0-pinout-007.md](./r01-stm32-f0-pinout-007.md) | 引脚映射 | STM32F0 | STM32F0 引脚映射速查表：PC14 / PC15（STM32F030R8T6 · R01-007） |
| [r01-stm32-f0-porting-001.md](./r01-stm32-f0-porting-001.md) | 移植/验证 | STM32F0 | STM32F0 移植/验证速查表：从 STM32F0 迁到 STM32G0：GPIO 与引脚映射（STM32F030F4P6 · R01-001） |
| [r01-stm32-f0-porting-002.md](./r01-stm32-f0-porting-002.md) | 移植/验证 | STM32F0 | STM32F0 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32F072C8T6 · R01-002） |
| [r01-stm32-f0-porting-003.md](./r01-stm32-f0-porting-003.md) | 移植/验证 | STM32F0 | STM32F0 移植/验证速查表：从 STM32F0 迁到 STM32G0：UART/I2C/SPI 外设（STM32F030R8T6 · R01-003） |
| [r01-stm32-f0-toolchain-001.md](./r01-stm32-f0-toolchain-001.md) | 工具链命令 | STM32F0 | STM32F0 工具链命令速查表：生成 bin/hex（STM32F030F4P6 · R01-001） |
| [r01-stm32-f0-toolchain-002.md](./r01-stm32-f0-toolchain-002.md) | 工具链命令 | STM32F0 | STM32F0 工具链命令速查表：OpenOCD 连接诊断（STM32F072C8T6 · R01-002） |
| [r01-stm32-f0-toolchain-003.md](./r01-stm32-f0-toolchain-003.md) | 工具链命令 | STM32F0 | STM32F0 工具链命令速查表：pyocd 烧录（STM32F030R8T6 · R01-003） |
| [r01-stm32-f0-toolchain-004.md](./r01-stm32-f0-toolchain-004.md) | 工具链命令 | STM32F0 | STM32F0 工具链命令速查表：CMake 配置构建（Nucleo-F072RB · R01-004） |
| [r01-stm32-f0-toolchain-005.md](./r01-stm32-f0-toolchain-005.md) | 工具链命令 | STM32F0 | STM32F0 工具链命令速查表：工具链版本（STM32F030F4P6 · R01-005） |
| [r01-stm32-f0-wiring-001.md](./r01-stm32-f0-wiring-001.md) | 模块接线 | STM32F0 | STM32F0 模块接线速查表：DS18B20（STM32F030F4P6 · R01-001） |
| [r01-stm32-f0-wiring-002.md](./r01-stm32-f0-wiring-002.md) | 模块接线 | STM32F0 | STM32F0 模块接线速查表：ST7789 SPI TFT（STM32F072C8T6 · R01-002） |
| [r01-stm32-f0-wiring-003.md](./r01-stm32-f0-wiring-003.md) | 模块接线 | STM32F0 | STM32F0 模块接线速查表：BME280/BMP280（STM32F030R8T6 · R01-003） |
| [r01-stm32-f0-wiring-004.md](./r01-stm32-f0-wiring-004.md) | 模块接线 | STM32F0 | STM32F0 模块接线速查表：DS18B20（Nucleo-F072RB · R01-004） |
| [r01-stm32-f1-api-001.md](./r01-stm32-f1-api-001.md) | API 对照 | STM32F1 | STM32F1 API 对照速查表：USB CDC/设备（STM32F103C8T6 (BluePill) · R01-001） |
| [r01-stm32-f1-api-002.md](./r01-stm32-f1-api-002.md) | API 对照 | STM32F1 | STM32F1 API 对照速查表：I2C 读写（STM32F103RCT6 · R01-002） |
| [r01-stm32-f1-api-003.md](./r01-stm32-f1-api-003.md) | API 对照 | STM32F1 | STM32F1 API 对照速查表：低功耗进入/唤醒（STM32F103ZET6 · R01-003） |
| [r01-stm32-f1-api-004.md](./r01-stm32-f1-api-004.md) | API 对照 | STM32F1 | STM32F1 API 对照速查表：定时器中断/延时（Nucleo-F103RB · R01-004） |
| [r01-stm32-f1-api-005.md](./r01-stm32-f1-api-005.md) | API 对照 | STM32F1 | STM32F1 API 对照速查表：Flash 读写/选项字节（STM32F103C8T6 (BluePill) · R01-005） |
| [r01-stm32-f1-api-006.md](./r01-stm32-f1-api-006.md) | API 对照 | STM32F1 | STM32F1 API 对照速查表：低功耗进入/唤醒（STM32F103RCT6 · R01-006） |
| [r01-stm32-f1-api-007.md](./r01-stm32-f1-api-007.md) | API 对照 | STM32F1 | STM32F1 API 对照速查表：STM32duino/Arduino 兼容（STM32F103ZET6 · R01-007） |
| [r01-stm32-f1-error-001.md](./r01-stm32-f1-error-001.md) | 错误码 | STM32F1 | STM32F1 错误码速查表：HAL_UART_Receive() overrun / 串口乱码或…（STM32F103C8T6 (BluePill) · R01-001） |
| [r01-stm32-f1-error-002.md](./r01-stm32-f1-error-002.md) | 错误码 | STM32F1 | STM32F1 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32F103RCT6 · R01-002） |
| [r01-stm32-f1-error-003.md](./r01-stm32-f1-error-003.md) | 错误码 | STM32F1 | STM32F1 错误码速查表：CAN 无法收发 / bus-off（STM32F103ZET6 · R01-003） |
| [r01-stm32-f1-error-004.md](./r01-stm32-f1-error-004.md) | 错误码 | STM32F1 | STM32F1 错误码速查表：HAL_I2C_Master_Transmit() returns …（Nucleo-F103RB · R01-004） |
| [r01-stm32-f1-error-005.md](./r01-stm32-f1-error-005.md) | 错误码 | STM32F1 | STM32F1 错误码速查表：LINK: multiple definition of ...（STM32F103C8T6 (BluePill) · R01-005） |
| [r01-stm32-f1-error-006.md](./r01-stm32-f1-error-006.md) | 错误码 | STM32F1 | STM32F1 错误码速查表：STM32 HAL_Delay 卡死 / SysTick 不工作（STM32F103RCT6 · R01-006） |
| [r01-stm32-f1-periph-001.md](./r01-stm32-f1-periph-001.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：USB（STM32F103C8T6 (BluePill) · R01-001） |
| [r01-stm32-f1-periph-002.md](./r01-stm32-f1-periph-002.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：GPIO 复用与电气（STM32F103RCT6 · R01-002） |
| [r01-stm32-f1-periph-003.md](./r01-stm32-f1-periph-003.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：Flash / 选项字节（STM32F103ZET6 · R01-003） |
| [r01-stm32-f1-periph-004.md](./r01-stm32-f1-periph-004.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：GPIO（Nucleo-F103RB · R01-004） |
| [r01-stm32-f1-periph-005.md](./r01-stm32-f1-periph-005.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：Flash / 选项字节（STM32F103C8T6 (BluePill) · R01-005） |
| [r01-stm32-f1-periph-006.md](./r01-stm32-f1-periph-006.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：SYSCFG / AFIO / 封装（STM32F103RCT6 · R01-006） |
| [r01-stm32-f1-periph-007.md](./r01-stm32-f1-periph-007.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：I2C（STM32F103ZET6 · R01-007） |
| [r01-stm32-f1-periph-008.md](./r01-stm32-f1-periph-008.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：IWDG / WWDG（Nucleo-F103RB · R01-008） |
| [r01-stm32-f1-periph-009.md](./r01-stm32-f1-periph-009.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：Flash 与启动（STM32F103C8T6 (BluePill) · R01-009） |
| [r01-stm32-f1-periph-010.md](./r01-stm32-f1-periph-010.md) | 外设/寄存器 | STM32F1 | STM32F1 外设/寄存器速查表：I2C（STM32F103RCT6 · R01-010） |
| [r01-stm32-f1-pinout-001.md](./r01-stm32-f1-pinout-001.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：PA14（STM32F103C8T6 (BluePill) · R01-001） |
| [r01-stm32-f1-pinout-002.md](./r01-stm32-f1-pinout-002.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：PA14（STM32F103RCT6 · R01-002） |
| [r01-stm32-f1-pinout-003.md](./r01-stm32-f1-pinout-003.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：PA8（STM32F103ZET6 · R01-003） |
| [r01-stm32-f1-pinout-004.md](./r01-stm32-f1-pinout-004.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：PA15（Nucleo-F103RB · R01-004） |
| [r01-stm32-f1-pinout-005.md](./r01-stm32-f1-pinout-005.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：引脚分配与 strapping 检查（STM32F1）（STM32F103C8T6 (BluePill) · R01-005） |
| [r01-stm32-f1-pinout-006.md](./r01-stm32-f1-pinout-006.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：电气与驱动能力（STM32F1）（STM32F103RCT6 · R01-006） |
| [r01-stm32-f1-pinout-007.md](./r01-stm32-f1-pinout-007.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：PC13（STM32F103ZET6 · R01-007） |
| [r01-stm32-f1-pinout-008.md](./r01-stm32-f1-pinout-008.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：ADC/模拟输入（STM32F1）（Nucleo-F103RB · R01-008） |
| [r01-stm32-f1-pinout-009.md](./r01-stm32-f1-pinout-009.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：PB12–PB15（STM32F103C8T6 (BluePill) · R01-009） |
| [r01-stm32-f1-pinout-010.md](./r01-stm32-f1-pinout-010.md) | 引脚映射 | STM32F1 | STM32F1 引脚映射速查表：PB8（STM32F103RCT6 · R01-010） |
| [r01-stm32-f1-porting-001.md](./r01-stm32-f1-porting-001.md) | 移植/验证 | STM32F1 | STM32F1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32F103C8T6 (BluePill) · R01-001） |
| [r01-stm32-f1-porting-002.md](./r01-stm32-f1-porting-002.md) | 移植/验证 | STM32F1 | STM32F1 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32F103RCT6 · R01-002） |
| [r01-stm32-f1-porting-003.md](./r01-stm32-f1-porting-003.md) | 移植/验证 | STM32F1 | STM32F1 移植/验证速查表：从 STM32F1 迁到 STM32F4：UART/I2C/SPI 外设（STM32F103ZET6 · R01-003） |
| [r01-stm32-f1-porting-004.md](./r01-stm32-f1-porting-004.md) | 移植/验证 | STM32F1 | STM32F1 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（Nucleo-F103RB · R01-004） |
| [r01-stm32-f1-toolchain-001.md](./r01-stm32-f1-toolchain-001.md) | 工具链命令 | STM32F1 | STM32F1 工具链命令速查表：OpenOCD 烧录（STM32F103C8T6 (BluePill) · R01-001） |
| [r01-stm32-f1-toolchain-002.md](./r01-stm32-f1-toolchain-002.md) | 工具链命令 | STM32F1 | STM32F1 工具链命令速查表：GDB 调试（STM32F103RCT6 · R01-002） |
| [r01-stm32-f1-toolchain-003.md](./r01-stm32-f1-toolchain-003.md) | 工具链命令 | STM32F1 | STM32F1 工具链命令速查表：st-flash 烧录（STM32F103ZET6 · R01-003） |
| [r01-stm32-f1-toolchain-004.md](./r01-stm32-f1-toolchain-004.md) | 工具链命令 | STM32F1 | STM32F1 工具链命令速查表：STM32CubeProgrammer CLI（Nucleo-F103RB · R01-004） |
| [r01-stm32-f1-toolchain-005.md](./r01-stm32-f1-toolchain-005.md) | 工具链命令 | STM32F1 | STM32F1 工具链命令速查表：probe-rs 烧录（STM32F103C8T6 (BluePill) · R01-005） |
| [r01-stm32-f1-toolchain-006.md](./r01-stm32-f1-toolchain-006.md) | 工具链命令 | STM32F1 | STM32F1 工具链命令速查表：生成 bin/hex（STM32F103RCT6 · R01-006） |
| [r01-stm32-f1-toolchain-007.md](./r01-stm32-f1-toolchain-007.md) | 工具链命令 | STM32F1 | STM32F1 工具链命令速查表：读保护/选项字节（STM32F103ZET6 · R01-007） |
| [r01-stm32-f1-wiring-001.md](./r01-stm32-f1-wiring-001.md) | 模块接线 | STM32F1 | STM32F1 模块接线速查表：DHT22/DHT11（STM32F103C8T6 (BluePill) · R01-001） |
| [r01-stm32-f1-wiring-002.md](./r01-stm32-f1-wiring-002.md) | 模块接线 | STM32F1 | STM32F1 模块接线速查表：MPU6050（STM32F103RCT6 · R01-002） |
| [r01-stm32-f1-wiring-003.md](./r01-stm32-f1-wiring-003.md) | 模块接线 | STM32F1 | STM32F1 模块接线速查表：SX1278 LoRa（STM32F103ZET6 · R01-003） |
| [r01-stm32-f1-wiring-004.md](./r01-stm32-f1-wiring-004.md) | 模块接线 | STM32F1 | STM32F1 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（Nucleo-F103RB · R01-004） |
| [r01-stm32-f1-wiring-005.md](./r01-stm32-f1-wiring-005.md) | 模块接线 | STM32F1 | STM32F1 模块接线速查表：ST7789 SPI TFT（STM32F103C8T6 (BluePill) · R01-005） |
| [r01-stm32-f1-wiring-006.md](./r01-stm32-f1-wiring-006.md) | 模块接线 | STM32F1 | STM32F1 模块接线速查表：DHT22/DHT11（STM32F103RCT6 · R01-006） |
| [r01-stm32-f2-api-001.md](./r01-stm32-f2-api-001.md) | API 对照 | STM32F2 | STM32F2 API 对照速查表：DMA 配置（STM32F205RET6 · R01-001） |
| [r01-stm32-f2-api-002.md](./r01-stm32-f2-api-002.md) | API 对照 | STM32F2 | STM32F2 API 对照速查表：STM32duino/Arduino 兼容（STM32F207ZGT6 · R01-002） |
| [r01-stm32-f2-api-003.md](./r01-stm32-f2-api-003.md) | API 对照 | STM32F2 | STM32F2 API 对照速查表：STM32duino/Arduino 兼容（STM32F217ZGT6 · R01-003） |
| [r01-stm32-f2-api-004.md](./r01-stm32-f2-api-004.md) | API 对照 | STM32F2 | STM32F2 API 对照速查表：FreeRTOS/RTOS 集成（STM32F205RGT6 · R01-004） |
| [r01-stm32-f2-error-001.md](./r01-stm32-f2-error-001.md) | 错误码 | STM32F2 | STM32F2 错误码速查表：HAL_UART_Receive() overrun / 串口乱码或…（STM32F205RET6 · R01-001） |
| [r01-stm32-f2-error-002.md](./r01-stm32-f2-error-002.md) | 错误码 | STM32F2 | STM32F2 错误码速查表：No ST-LINK detected / ST-LINK conn…（STM32F207ZGT6 · R01-002） |
| [r01-stm32-f2-error-003.md](./r01-stm32-f2-error-003.md) | 错误码 | STM32F2 | STM32F2 错误码速查表：Error: Flash Download failed - Tar…（STM32F217ZGT6 · R01-003） |
| [r01-stm32-f2-error-004.md](./r01-stm32-f2-error-004.md) | 错误码 | STM32F2 | STM32F2 错误码速查表：HSE not ready / RCC 时钟初始化超时（STM32F205RGT6 · R01-004） |
| [r01-stm32-f2-periph-001.md](./r01-stm32-f2-periph-001.md) | 外设/寄存器 | STM32F2 | STM32F2 外设/寄存器速查表：Flash / 选项字节（STM32F205RET6 · R01-001） |
| [r01-stm32-f2-periph-002.md](./r01-stm32-f2-periph-002.md) | 外设/寄存器 | STM32F2 | STM32F2 外设/寄存器速查表：RTC / 备份域（STM32F207ZGT6 · R01-002） |
| [r01-stm32-f2-periph-003.md](./r01-stm32-f2-periph-003.md) | 外设/寄存器 | STM32F2 | STM32F2 外设/寄存器速查表：定时器/PWM（STM32F217ZGT6 · R01-003） |
| [r01-stm32-f2-periph-004.md](./r01-stm32-f2-periph-004.md) | 外设/寄存器 | STM32F2 | STM32F2 外设/寄存器速查表：低功耗模式（STM32F205RGT6 · R01-004） |
| [r01-stm32-f2-periph-005.md](./r01-stm32-f2-periph-005.md) | 外设/寄存器 | STM32F2 | STM32F2 外设/寄存器速查表：PWR 低功耗（STM32F205RET6 · R01-005） |
| [r01-stm32-f2-periph-006.md](./r01-stm32-f2-periph-006.md) | 外设/寄存器 | STM32F2 | STM32F2 外设/寄存器速查表：I2C（STM32F207ZGT6 · R01-006） |
| [r01-stm32-f2-pinout-001.md](./r01-stm32-f2-pinout-001.md) | 引脚映射 | STM32F2 | STM32F2 引脚映射速查表：PA14（STM32F205RET6 · R01-001） |
| [r01-stm32-f2-pinout-002.md](./r01-stm32-f2-pinout-002.md) | 引脚映射 | STM32F2 | STM32F2 引脚映射速查表：PA11（STM32F207ZGT6 · R01-002） |
| [r01-stm32-f2-pinout-003.md](./r01-stm32-f2-pinout-003.md) | 引脚映射 | STM32F2 | STM32F2 引脚映射速查表：引脚分配与 strapping 检查（STM32F2）（STM32F217ZGT6 · R01-003） |
| [r01-stm32-f2-pinout-004.md](./r01-stm32-f2-pinout-004.md) | 引脚映射 | STM32F2 | STM32F2 引脚映射速查表：PA7（STM32F205RGT6 · R01-004） |
| [r01-stm32-f2-pinout-005.md](./r01-stm32-f2-pinout-005.md) | 引脚映射 | STM32F2 | STM32F2 引脚映射速查表：电气与驱动能力（STM32F2）（STM32F205RET6 · R01-005） |
| [r01-stm32-f2-pinout-006.md](./r01-stm32-f2-pinout-006.md) | 引脚映射 | STM32F2 | STM32F2 引脚映射速查表：PB12–PB15（STM32F207ZGT6 · R01-006） |
| [r01-stm32-f2-porting-001.md](./r01-stm32-f2-porting-001.md) | 移植/验证 | STM32F2 | STM32F2 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32F205RET6 · R01-001） |
| [r01-stm32-f2-porting-002.md](./r01-stm32-f2-porting-002.md) | 移植/验证 | STM32F2 | STM32F2 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32F207ZGT6 · R01-002） |
| [r01-stm32-f2-porting-003.md](./r01-stm32-f2-porting-003.md) | 移植/验证 | STM32F2 | STM32F2 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32F217ZGT6 · R01-003） |
| [r01-stm32-f2-toolchain-001.md](./r01-stm32-f2-toolchain-001.md) | 工具链命令 | STM32F2 | STM32F2 工具链命令速查表：OpenOCD 连接诊断（STM32F205RET6 · R01-001） |
| [r01-stm32-f2-toolchain-002.md](./r01-stm32-f2-toolchain-002.md) | 工具链命令 | STM32F2 | STM32F2 工具链命令速查表：CMake 配置构建（STM32F207ZGT6 · R01-002） |
| [r01-stm32-f2-toolchain-003.md](./r01-stm32-f2-toolchain-003.md) | 工具链命令 | STM32F2 | STM32F2 工具链命令速查表：查看尺寸/段（STM32F217ZGT6 · R01-003） |
| [r01-stm32-f2-toolchain-004.md](./r01-stm32-f2-toolchain-004.md) | 工具链命令 | STM32F2 | STM32F2 工具链命令速查表：OpenOCD 烧录（STM32F205RGT6 · R01-004） |
| [r01-stm32-f2-wiring-001.md](./r01-stm32-f2-wiring-001.md) | 模块接线 | STM32F2 | STM32F2 模块接线速查表：W25Q64 SPI Flash（STM32F205RET6 · R01-001） |
| [r01-stm32-f2-wiring-002.md](./r01-stm32-f2-wiring-002.md) | 模块接线 | STM32F2 | STM32F2 模块接线速查表：ST7789 SPI TFT（STM32F207ZGT6 · R01-002） |
| [r01-stm32-f2-wiring-003.md](./r01-stm32-f2-wiring-003.md) | 模块接线 | STM32F2 | STM32F2 模块接线速查表：ILI9341 SPI TFT（STM32F217ZGT6 · R01-003） |
| [r01-stm32-f3-api-001.md](./r01-stm32-f3-api-001.md) | API 对照 | STM32F3 | STM32F3 API 对照速查表：SPI 收发（STM32F303CCT6 · R01-001） |
| [r01-stm32-f3-api-002.md](./r01-stm32-f3-api-002.md) | API 对照 | STM32F3 | STM32F3 API 对照速查表：I2C 读写（STM32F302R8T6 · R01-002） |
| [r01-stm32-f3-api-003.md](./r01-stm32-f3-api-003.md) | API 对照 | STM32F3 | STM32F3 API 对照速查表：GPIO 初始化/输出（STM32F334C8T6 · R01-003） |
| [r01-stm32-f3-api-004.md](./r01-stm32-f3-api-004.md) | API 对照 | STM32F3 | STM32F3 API 对照速查表：FreeRTOS/RTOS 集成（Nucleo-F303RE · R01-004） |
| [r01-stm32-f3-error-001.md](./r01-stm32-f3-error-001.md) | 错误码 | STM32F3 | STM32F3 错误码速查表：PWM 无输出 / 占空比不对（STM32F303CCT6 · R01-001） |
| [r01-stm32-f3-error-002.md](./r01-stm32-f3-error-002.md) | 错误码 | STM32F3 | STM32F3 错误码速查表：No ST-LINK detected / ST-LINK conn…（STM32F302R8T6 · R01-002） |
| [r01-stm32-f3-error-003.md](./r01-stm32-f3-error-003.md) | 错误码 | STM32F3 | STM32F3 错误码速查表：STM32 HAL_Delay 卡死 / SysTick 不工作（STM32F334C8T6 · R01-003） |
| [r01-stm32-f3-error-004.md](./r01-stm32-f3-error-004.md) | 错误码 | STM32F3 | STM32F3 错误码速查表：OpenOCD: init mode failed / target…（Nucleo-F303RE · R01-004） |
| [r01-stm32-f3-error-005.md](./r01-stm32-f3-error-005.md) | 错误码 | STM32F3 | STM32F3 错误码速查表：独立看门狗 IWDG 反复复位（STM32F303CCT6 · R01-005） |
| [r01-stm32-f3-periph-001.md](./r01-stm32-f3-periph-001.md) | 外设/寄存器 | STM32F3 | STM32F3 外设/寄存器速查表：SYSCFG / AFIO / 封装（STM32F303CCT6 · R01-001） |
| [r01-stm32-f3-periph-002.md](./r01-stm32-f3-periph-002.md) | 外设/寄存器 | STM32F3 | STM32F3 外设/寄存器速查表：GPIO 复用与电气（STM32F302R8T6 · R01-002） |
| [r01-stm32-f3-periph-003.md](./r01-stm32-f3-periph-003.md) | 外设/寄存器 | STM32F3 | STM32F3 外设/寄存器速查表：ADC（STM32F334C8T6 · R01-003） |
| [r01-stm32-f3-periph-004.md](./r01-stm32-f3-periph-004.md) | 外设/寄存器 | STM32F3 | STM32F3 外设/寄存器速查表：PWR 低功耗（Nucleo-F303RE · R01-004） |
| [r01-stm32-f3-periph-005.md](./r01-stm32-f3-periph-005.md) | 外设/寄存器 | STM32F3 | STM32F3 外设/寄存器速查表：CAN / FDCAN（STM32F303CCT6 · R01-005） |
| [r01-stm32-f3-periph-006.md](./r01-stm32-f3-periph-006.md) | 外设/寄存器 | STM32F3 | STM32F3 外设/寄存器速查表：DMA / DMAMUX（STM32F302R8T6 · R01-006） |
| [r01-stm32-f3-periph-007.md](./r01-stm32-f3-periph-007.md) | 外设/寄存器 | STM32F3 | STM32F3 外设/寄存器速查表：GPIO 复用与电气（STM32F334C8T6 · R01-007） |
| [r01-stm32-f3-pinout-001.md](./r01-stm32-f3-pinout-001.md) | 引脚映射 | STM32F3 | STM32F3 引脚映射速查表：低功耗/唤醒（STM32F3）（STM32F303CCT6 · R01-001） |
| [r01-stm32-f3-pinout-002.md](./r01-stm32-f3-pinout-002.md) | 引脚映射 | STM32F3 | STM32F3 引脚映射速查表：PA1（STM32F302R8T6 · R01-002） |
| [r01-stm32-f3-pinout-003.md](./r01-stm32-f3-pinout-003.md) | 引脚映射 | STM32F3 | STM32F3 引脚映射速查表：PA5（STM32F334C8T6 · R01-003） |
| [r01-stm32-f3-pinout-004.md](./r01-stm32-f3-pinout-004.md) | 引脚映射 | STM32F3 | STM32F3 引脚映射速查表：PB7（Nucleo-F303RE · R01-004） |
| [r01-stm32-f3-pinout-005.md](./r01-stm32-f3-pinout-005.md) | 引脚映射 | STM32F3 | STM32F3 引脚映射速查表：PC13（STM32F303CCT6 · R01-005） |
| [r01-stm32-f3-pinout-006.md](./r01-stm32-f3-pinout-006.md) | 引脚映射 | STM32F3 | STM32F3 引脚映射速查表：低功耗/唤醒（STM32F3）（STM32F302R8T6 · R01-006） |
| [r01-stm32-f3-pinout-007.md](./r01-stm32-f3-pinout-007.md) | 引脚映射 | STM32F3 | STM32F3 引脚映射速查表：PB12–PB15（STM32F334C8T6 · R01-007） |
| [r01-stm32-f3-porting-001.md](./r01-stm32-f3-porting-001.md) | 移植/验证 | STM32F3 | STM32F3 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32F303CCT6 · R01-001） |
| [r01-stm32-f3-porting-002.md](./r01-stm32-f3-porting-002.md) | 移植/验证 | STM32F3 | STM32F3 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32F302R8T6 · R01-002） |
| [r01-stm32-f3-porting-003.md](./r01-stm32-f3-porting-003.md) | 移植/验证 | STM32F3 | STM32F3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32F334C8T6 · R01-003） |
| [r01-stm32-f3-toolchain-001.md](./r01-stm32-f3-toolchain-001.md) | 工具链命令 | STM32F3 | STM32F3 工具链命令速查表：CubeIDE 无头构建（STM32F303CCT6 · R01-001） |
| [r01-stm32-f3-toolchain-002.md](./r01-stm32-f3-toolchain-002.md) | 工具链命令 | STM32F3 | STM32F3 工具链命令速查表：OpenOCD 连接诊断（STM32F302R8T6 · R01-002） |
| [r01-stm32-f3-toolchain-003.md](./r01-stm32-f3-toolchain-003.md) | 工具链命令 | STM32F3 | STM32F3 工具链命令速查表：STM32CubeProgrammer CLI（STM32F334C8T6 · R01-003） |
| [r01-stm32-f3-toolchain-004.md](./r01-stm32-f3-toolchain-004.md) | 工具链命令 | STM32F3 | STM32F3 工具链命令速查表：st-info 探测（Nucleo-F303RE · R01-004） |
| [r01-stm32-f3-toolchain-005.md](./r01-stm32-f3-toolchain-005.md) | 工具链命令 | STM32F3 | STM32F3 工具链命令速查表：CMake 配置构建（STM32F303CCT6 · R01-005） |
| [r01-stm32-f3-wiring-001.md](./r01-stm32-f3-wiring-001.md) | 模块接线 | STM32F3 | STM32F3 模块接线速查表：HC-SR04（STM32F303CCT6 · R01-001） |
| [r01-stm32-f3-wiring-002.md](./r01-stm32-f3-wiring-002.md) | 模块接线 | STM32F3 | STM32F3 模块接线速查表：MAX485 RS485（STM32F302R8T6 · R01-002） |
| [r01-stm32-f3-wiring-003.md](./r01-stm32-f3-wiring-003.md) | 模块接线 | STM32F3 | STM32F3 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32F334C8T6 · R01-003） |
| [r01-stm32-f3-wiring-004.md](./r01-stm32-f3-wiring-004.md) | 模块接线 | STM32F3 | STM32F3 模块接线速查表：WS2812B 灯带（Nucleo-F303RE · R01-004） |
| [r01-stm32-f4-api-001.md](./r01-stm32-f4-api-001.md) | API 对照 | STM32F4 | STM32F4 API 对照速查表：外部中断（STM32F407VGT6 · R01-001） |
| [r01-stm32-f4-api-002.md](./r01-stm32-f4-api-002.md) | API 对照 | STM32F4 | STM32F4 API 对照速查表：USB CDC/设备（STM32F411CEU6 (BlackPill) · R01-002） |
| [r01-stm32-f4-api-003.md](./r01-stm32-f4-api-003.md) | API 对照 | STM32F4 | STM32F4 API 对照速查表：DCMI 摄像头（STM32F429ZIT6 · R01-003） |
| [r01-stm32-f4-api-004.md](./r01-stm32-f4-api-004.md) | API 对照 | STM32F4 | STM32F4 API 对照速查表：STM32duino/Arduino 兼容（STM32F446RET6 · R01-004） |
| [r01-stm32-f4-api-005.md](./r01-stm32-f4-api-005.md) | API 对照 | STM32F4 | STM32F4 API 对照速查表：GPIO 读取/上下拉（Nucleo-F401RE · R01-005） |
| [r01-stm32-f4-api-006.md](./r01-stm32-f4-api-006.md) | API 对照 | STM32F4 | STM32F4 API 对照速查表：Flash 读写/选项字节（STM32F407VGT6 · R01-006） |
| [r01-stm32-f4-api-007.md](./r01-stm32-f4-api-007.md) | API 对照 | STM32F4 | STM32F4 API 对照速查表：FMC/FSMC 外部存储器（STM32F411CEU6 (BlackPill) · R01-007） |
| [r01-stm32-f4-api-008.md](./r01-stm32-f4-api-008.md) | API 对照 | STM32F4 | STM32F4 API 对照速查表：DMA 配置（STM32F429ZIT6 · R01-008） |
| [r01-stm32-f4-error-001.md](./r01-stm32-f4-error-001.md) | 错误码 | STM32F4 | STM32F4 错误码速查表：USB 设备无法枚举 / Unknown device（STM32F407VGT6 · R01-001） |
| [r01-stm32-f4-error-002.md](./r01-stm32-f4-error-002.md) | 错误码 | STM32F4 | STM32F4 错误码速查表：undefined reference to HAL_GPIO_In…（STM32F411CEU6 (BlackPill) · R01-002） |
| [r01-stm32-f4-error-003.md](./r01-stm32-f4-error-003.md) | 错误码 | STM32F4 | STM32F4 错误码速查表：st-flash: Unknown memory region / …（STM32F429ZIT6 · R01-003） |
| [r01-stm32-f4-error-004.md](./r01-stm32-f4-error-004.md) | 错误码 | STM32F4 | STM32F4 错误码速查表：USB 设备无法枚举 / Unknown device（STM32F446RET6 · R01-004） |
| [r01-stm32-f4-error-005.md](./r01-stm32-f4-error-005.md) | 错误码 | STM32F4 | STM32F4 错误码速查表：HSE not ready / RCC 时钟初始化超时（Nucleo-F401RE · R01-005） |
| [r01-stm32-f4-error-006.md](./r01-stm32-f4-error-006.md) | 错误码 | STM32F4 | STM32F4 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32F407VGT6 · R01-006） |
| [r01-stm32-f4-error-007.md](./r01-stm32-f4-error-007.md) | 错误码 | STM32F4 | STM32F4 错误码速查表：st-flash: Unknown memory region / …（STM32F411CEU6 (BlackPill) · R01-007） |
| [r01-stm32-f4-periph-001.md](./r01-stm32-f4-periph-001.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32F407VGT6 · R01-001） |
| [r01-stm32-f4-periph-002.md](./r01-stm32-f4-periph-002.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：定时器/PWM（STM32F411CEU6 (BlackPill) · R01-002） |
| [r01-stm32-f4-periph-003.md](./r01-stm32-f4-periph-003.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：GPIO 复用与电气（STM32F429ZIT6 · R01-003） |
| [r01-stm32-f4-periph-004.md](./r01-stm32-f4-periph-004.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：GPIO 复用与电气（STM32F446RET6 · R01-004） |
| [r01-stm32-f4-periph-005.md](./r01-stm32-f4-periph-005.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：RTC / 备份域（Nucleo-F401RE · R01-005） |
| [r01-stm32-f4-periph-006.md](./r01-stm32-f4-periph-006.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：EXTI / SYSCFG（STM32F407VGT6 · R01-006） |
| [r01-stm32-f4-periph-007.md](./r01-stm32-f4-periph-007.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：系列专属外设/特性（STM32F411CEU6 (BlackPill) · R01-007） |
| [r01-stm32-f4-periph-008.md](./r01-stm32-f4-periph-008.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：定时器/PWM（STM32F429ZIT6 · R01-008） |
| [r01-stm32-f4-periph-009.md](./r01-stm32-f4-periph-009.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：ADC（STM32F446RET6 · R01-009） |
| [r01-stm32-f4-periph-010.md](./r01-stm32-f4-periph-010.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：GPIO 复用与电气（Nucleo-F401RE · R01-010） |
| [r01-stm32-f4-periph-011.md](./r01-stm32-f4-periph-011.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：Flash 与启动（STM32F407VGT6 · R01-011） |
| [r01-stm32-f4-periph-012.md](./r01-stm32-f4-periph-012.md) | 外设/寄存器 | STM32F4 | STM32F4 外设/寄存器速查表：定时器/PWM（STM32F411CEU6 (BlackPill) · R01-012） |
| [r01-stm32-f4-pinout-001.md](./r01-stm32-f4-pinout-001.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PA11（STM32F407VGT6 · R01-001） |
| [r01-stm32-f4-pinout-002.md](./r01-stm32-f4-pinout-002.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：引脚分配与 strapping 检查（STM32F4）（STM32F411CEU6 (BlackPill) · R01-002） |
| [r01-stm32-f4-pinout-003.md](./r01-stm32-f4-pinout-003.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PA8（STM32F429ZIT6 · R01-003） |
| [r01-stm32-f4-pinout-004.md](./r01-stm32-f4-pinout-004.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：下载与调试接口（STM32F4）（STM32F446RET6 · R01-004） |
| [r01-stm32-f4-pinout-005.md](./r01-stm32-f4-pinout-005.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PB7（Nucleo-F401RE · R01-005） |
| [r01-stm32-f4-pinout-006.md](./r01-stm32-f4-pinout-006.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：Flash/PSRAM/存储占用（STM32F4）（STM32F407VGT6 · R01-006） |
| [r01-stm32-f4-pinout-007.md](./r01-stm32-f4-pinout-007.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PB6（STM32F411CEU6 (BlackPill) · R01-007） |
| [r01-stm32-f4-pinout-008.md](./r01-stm32-f4-pinout-008.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PA7（STM32F429ZIT6 · R01-008） |
| [r01-stm32-f4-pinout-009.md](./r01-stm32-f4-pinout-009.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PA4（STM32F446RET6 · R01-009） |
| [r01-stm32-f4-pinout-010.md](./r01-stm32-f4-pinout-010.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PA2（Nucleo-F401RE · R01-010） |
| [r01-stm32-f4-pinout-011.md](./r01-stm32-f4-pinout-011.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PA4（STM32F407VGT6 · R01-011） |
| [r01-stm32-f4-pinout-012.md](./r01-stm32-f4-pinout-012.md) | 引脚映射 | STM32F4 | STM32F4 引脚映射速查表：PWM/定时器资源（STM32F4）（STM32F411CEU6 (BlackPill) · R01-012） |
| [r01-stm32-f4-porting-001.md](./r01-stm32-f4-porting-001.md) | 移植/验证 | STM32F4 | STM32F4 移植/验证速查表：从 STM32F4 迁到 STM32G4：GPIO 与引脚映射（STM32F407VGT6 · R01-001） |
| [r01-stm32-f4-porting-002.md](./r01-stm32-f4-porting-002.md) | 移植/验证 | STM32F4 | STM32F4 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32F411CEU6 (BlackPill) · R01-002） |
| [r01-stm32-f4-porting-003.md](./r01-stm32-f4-porting-003.md) | 移植/验证 | STM32F4 | STM32F4 移植/验证速查表：从 STM32F4 迁到 RP2040：UART/I2C/SPI 外设（STM32F429ZIT6 · R01-003） |
| [r01-stm32-f4-porting-004.md](./r01-stm32-f4-porting-004.md) | 移植/验证 | STM32F4 | STM32F4 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（STM32F446RET6 · R01-004） |
| [r01-stm32-f4-porting-005.md](./r01-stm32-f4-porting-005.md) | 移植/验证 | STM32F4 | STM32F4 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：ADC/PWM 模拟外设（Nucleo-F401RE · R01-005） |
| [r01-stm32-f4-toolchain-001.md](./r01-stm32-f4-toolchain-001.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：外设寄存器查看（STM32F407VGT6 · R01-001） |
| [r01-stm32-f4-toolchain-002.md](./r01-stm32-f4-toolchain-002.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：BlackPill DFU（STM32F411CEU6 (BlackPill) · R01-002） |
| [r01-stm32-f4-toolchain-003.md](./r01-stm32-f4-toolchain-003.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：外设寄存器查看（STM32F429ZIT6 · R01-003） |
| [r01-stm32-f4-toolchain-004.md](./r01-stm32-f4-toolchain-004.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：OpenOCD 烧录（STM32F446RET6 · R01-004） |
| [r01-stm32-f4-toolchain-005.md](./r01-stm32-f4-toolchain-005.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：probe-rs 烧录（Nucleo-F401RE · R01-005） |
| [r01-stm32-f4-toolchain-006.md](./r01-stm32-f4-toolchain-006.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：BlackPill DFU（STM32F407VGT6 · R01-006） |
| [r01-stm32-f4-toolchain-007.md](./r01-stm32-f4-toolchain-007.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32F411CEU6 (BlackPill) · R01-007） |
| [r01-stm32-f4-toolchain-008.md](./r01-stm32-f4-toolchain-008.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：USB DFU 烧录（STM32F429ZIT6 · R01-008） |
| [r01-stm32-f4-toolchain-009.md](./r01-stm32-f4-toolchain-009.md) | 工具链命令 | STM32F4 | STM32F4 工具链命令速查表：STM32CubeMX 生成（STM32F446RET6 · R01-009） |
| [r01-stm32-f4-wiring-001.md](./r01-stm32-f4-wiring-001.md) | 模块接线 | STM32F4 | STM32F4 模块接线速查表：旋转编码器/按键（STM32F407VGT6 · R01-001） |
| [r01-stm32-f4-wiring-002.md](./r01-stm32-f4-wiring-002.md) | 模块接线 | STM32F4 | STM32F4 模块接线速查表：BME280/BMP280（STM32F411CEU6 (BlackPill) · R01-002） |
| [r01-stm32-f4-wiring-003.md](./r01-stm32-f4-wiring-003.md) | 模块接线 | STM32F4 | STM32F4 模块接线速查表：DS18B20（STM32F429ZIT6 · R01-003） |
| [r01-stm32-f4-wiring-004.md](./r01-stm32-f4-wiring-004.md) | 模块接线 | STM32F4 | STM32F4 模块接线速查表：SN65HVD230 CAN（STM32F446RET6 · R01-004） |
| [r01-stm32-f4-wiring-005.md](./r01-stm32-f4-wiring-005.md) | 模块接线 | STM32F4 | STM32F4 模块接线速查表：SG90/MG996R 舵机（Nucleo-F401RE · R01-005） |
| [r01-stm32-f4-wiring-006.md](./r01-stm32-f4-wiring-006.md) | 模块接线 | STM32F4 | STM32F4 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32F407VGT6 · R01-006） |
| [r01-stm32-f4-wiring-007.md](./r01-stm32-f4-wiring-007.md) | 模块接线 | STM32F4 | STM32F4 模块接线速查表：SX1278 LoRa（STM32F411CEU6 (BlackPill) · R01-007） |
| [r01-stm32-f7-api-001.md](./r01-stm32-f7-api-001.md) | API 对照 | STM32F7 | STM32F7 API 对照速查表：低功耗进入/唤醒（STM32F746NGH6 · R01-001） |
| [r01-stm32-f7-api-002.md](./r01-stm32-f7-api-002.md) | API 对照 | STM32F7 | STM32F7 API 对照速查表：IWDG 看门狗（STM32F767ZIT6 · R01-002） |
| [r01-stm32-f7-api-003.md](./r01-stm32-f7-api-003.md) | API 对照 | STM32F7 | STM32F7 API 对照速查表：GPIO 初始化/输出（STM32F722RET6 · R01-003） |
| [r01-stm32-f7-api-004.md](./r01-stm32-f7-api-004.md) | API 对照 | STM32F7 | STM32F7 API 对照速查表：GPIO 初始化/输出（Nucleo-F767ZI · R01-004） |
| [r01-stm32-f7-api-005.md](./r01-stm32-f7-api-005.md) | API 对照 | STM32F7 | STM32F7 API 对照速查表：DMA 配置（STM32F746NGH6 · R01-005） |
| [r01-stm32-f7-api-006.md](./r01-stm32-f7-api-006.md) | API 对照 | STM32F7 | STM32F7 API 对照速查表：RTC 时间/闹钟（STM32F767ZIT6 · R01-006） |
| [r01-stm32-f7-error-001.md](./r01-stm32-f7-error-001.md) | 错误码 | STM32F7 | STM32F7 错误码速查表：HAL_UART_Receive() overrun / 串口乱码或…（STM32F746NGH6 · R01-001） |
| [r01-stm32-f7-error-002.md](./r01-stm32-f7-error-002.md) | 错误码 | STM32F7 | STM32F7 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32F767ZIT6 · R01-002） |
| [r01-stm32-f7-error-003.md](./r01-stm32-f7-error-003.md) | 错误码 | STM32F7 | STM32F7 错误码速查表：Error: Flash Download failed - Tar…（STM32F722RET6 · R01-003） |
| [r01-stm32-f7-error-004.md](./r01-stm32-f7-error-004.md) | 错误码 | STM32F7 | STM32F7 错误码速查表：HardFault_Handler 死循环 / HardFault（Nucleo-F767ZI · R01-004） |
| [r01-stm32-f7-error-005.md](./r01-stm32-f7-error-005.md) | 错误码 | STM32F7 | STM32F7 错误码速查表：HAL_UART_Receive() overrun / 串口乱码或…（STM32F746NGH6 · R01-005） |
| [r01-stm32-f7-error-006.md](./r01-stm32-f7-error-006.md) | 错误码 | STM32F7 | STM32F7 错误码速查表：HardFault_Handler 死循环 / HardFault（STM32F767ZIT6 · R01-006） |
| [r01-stm32-f7-periph-001.md](./r01-stm32-f7-periph-001.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：Flash / 选项字节（STM32F746NGH6 · R01-001） |
| [r01-stm32-f7-periph-002.md](./r01-stm32-f7-periph-002.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：USB（STM32F767ZIT6 · R01-002） |
| [r01-stm32-f7-periph-003.md](./r01-stm32-f7-periph-003.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：定时器/PWM（STM32F722RET6 · R01-003） |
| [r01-stm32-f7-periph-004.md](./r01-stm32-f7-periph-004.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（Nucleo-F767ZI · R01-004） |
| [r01-stm32-f7-periph-005.md](./r01-stm32-f7-periph-005.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：Flash / 选项字节（STM32F746NGH6 · R01-005） |
| [r01-stm32-f7-periph-006.md](./r01-stm32-f7-periph-006.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：GPIO（STM32F767ZIT6 · R01-006） |
| [r01-stm32-f7-periph-007.md](./r01-stm32-f7-periph-007.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32F722RET6 · R01-007） |
| [r01-stm32-f7-periph-008.md](./r01-stm32-f7-periph-008.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：LCD / FMC / DCMI / 以太网（Nucleo-F767ZI · R01-008） |
| [r01-stm32-f7-periph-009.md](./r01-stm32-f7-periph-009.md) | 外设/寄存器 | STM32F7 | STM32F7 外设/寄存器速查表：USART / UART（STM32F746NGH6 · R01-009） |
| [r01-stm32-f7-pinout-001.md](./r01-stm32-f7-pinout-001.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：PA2（STM32F746NGH6 · R01-001） |
| [r01-stm32-f7-pinout-002.md](./r01-stm32-f7-pinout-002.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：PB9（STM32F767ZIT6 · R01-002） |
| [r01-stm32-f7-pinout-003.md](./r01-stm32-f7-pinout-003.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：PA4（STM32F722RET6 · R01-003） |
| [r01-stm32-f7-pinout-004.md](./r01-stm32-f7-pinout-004.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：PB9（Nucleo-F767ZI · R01-004） |
| [r01-stm32-f7-pinout-005.md](./r01-stm32-f7-pinout-005.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：3V3 / VDDA / VREF+ / GND（STM32F746NGH6 · R01-005） |
| [r01-stm32-f7-pinout-006.md](./r01-stm32-f7-pinout-006.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：PA5（STM32F767ZIT6 · R01-006） |
| [r01-stm32-f7-pinout-007.md](./r01-stm32-f7-pinout-007.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：串口/总线默认引脚（STM32F7）（STM32F722RET6 · R01-007） |
| [r01-stm32-f7-pinout-008.md](./r01-stm32-f7-pinout-008.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：PA9（Nucleo-F767ZI · R01-008） |
| [r01-stm32-f7-pinout-009.md](./r01-stm32-f7-pinout-009.md) | 引脚映射 | STM32F7 | STM32F7 引脚映射速查表：PB0（STM32F746NGH6 · R01-009） |
| [r01-stm32-f7-porting-001.md](./r01-stm32-f7-porting-001.md) | 移植/验证 | STM32F7 | STM32F7 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32F746NGH6 · R01-001） |
| [r01-stm32-f7-porting-002.md](./r01-stm32-f7-porting-002.md) | 移植/验证 | STM32F7 | STM32F7 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32F767ZIT6 · R01-002） |
| [r01-stm32-f7-porting-003.md](./r01-stm32-f7-porting-003.md) | 移植/验证 | STM32F7 | STM32F7 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32F722RET6 · R01-003） |
| [r01-stm32-f7-porting-004.md](./r01-stm32-f7-porting-004.md) | 移植/验证 | STM32F7 | STM32F7 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（Nucleo-F767ZI · R01-004） |
| [r01-stm32-f7-toolchain-001.md](./r01-stm32-f7-toolchain-001.md) | 工具链命令 | STM32F7 | STM32F7 工具链命令速查表：CMake 配置构建（STM32F746NGH6 · R01-001） |
| [r01-stm32-f7-toolchain-002.md](./r01-stm32-f7-toolchain-002.md) | 工具链命令 | STM32F7 | STM32F7 工具链命令速查表：Clangd/静态检查（STM32F767ZIT6 · R01-002） |
| [r01-stm32-f7-toolchain-003.md](./r01-stm32-f7-toolchain-003.md) | 工具链命令 | STM32F7 | STM32F7 工具链命令速查表：复位/运行控制（STM32F722RET6 · R01-003） |
| [r01-stm32-f7-toolchain-004.md](./r01-stm32-f7-toolchain-004.md) | 工具链命令 | STM32F7 | STM32F7 工具链命令速查表：STM32CubeProgrammer CLI（Nucleo-F767ZI · R01-004） |
| [r01-stm32-f7-toolchain-005.md](./r01-stm32-f7-toolchain-005.md) | 工具链命令 | STM32F7 | STM32F7 工具链命令速查表：USB DFU 烧录（STM32F746NGH6 · R01-005） |
| [r01-stm32-f7-toolchain-006.md](./r01-stm32-f7-toolchain-006.md) | 工具链命令 | STM32F7 | STM32F7 工具链命令速查表：pyocd 烧录（STM32F767ZIT6 · R01-006） |
| [r01-stm32-f7-wiring-001.md](./r01-stm32-f7-wiring-001.md) | 模块接线 | STM32F7 | STM32F7 模块接线速查表：SX1278 LoRa（STM32F746NGH6 · R01-001） |
| [r01-stm32-f7-wiring-002.md](./r01-stm32-f7-wiring-002.md) | 模块接线 | STM32F7 | STM32F7 模块接线速查表：ST7789 SPI TFT（STM32F767ZIT6 · R01-002） |
| [r01-stm32-f7-wiring-003.md](./r01-stm32-f7-wiring-003.md) | 模块接线 | STM32F7 | STM32F7 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32F722RET6 · R01-003） |
| [r01-stm32-f7-wiring-004.md](./r01-stm32-f7-wiring-004.md) | 模块接线 | STM32F7 | STM32F7 模块接线速查表：DHT22/DHT11（Nucleo-F767ZI · R01-004） |
| [r01-stm32-f7-wiring-005.md](./r01-stm32-f7-wiring-005.md) | 模块接线 | STM32F7 | STM32F7 模块接线速查表：I2C OLED SSD1306（STM32F746NGH6 · R01-005） |
| [r01-stm32-g0-api-001.md](./r01-stm32-g0-api-001.md) | API 对照 | STM32G0 | STM32G0 API 对照速查表：RTC 时间/闹钟（STM32G030F6P6 · R01-001） |
| [r01-stm32-g0-api-002.md](./r01-stm32-g0-api-002.md) | API 对照 | STM32G0 | STM32G0 API 对照速查表：低功耗进入/唤醒（STM32G071RB · R01-002） |
| [r01-stm32-g0-api-003.md](./r01-stm32-g0-api-003.md) | API 对照 | STM32G0 | STM32G0 API 对照速查表：PWM 输出（STM32G0B1RET6 · R01-003） |
| [r01-stm32-g0-api-004.md](./r01-stm32-g0-api-004.md) | API 对照 | STM32G0 | STM32G0 API 对照速查表：DMA 配置（Nucleo-G071RB · R01-004） |
| [r01-stm32-g0-api-005.md](./r01-stm32-g0-api-005.md) | API 对照 | STM32G0 | STM32G0 API 对照速查表：ADC 采样（STM32G030F6P6 · R01-005） |
| [r01-stm32-g0-error-001.md](./r01-stm32-g0-error-001.md) | 错误码 | STM32G0 | STM32G0 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32G030F6P6 · R01-001） |
| [r01-stm32-g0-error-002.md](./r01-stm32-g0-error-002.md) | 错误码 | STM32G0 | STM32G0 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32G071RB · R01-002） |
| [r01-stm32-g0-error-003.md](./r01-stm32-g0-error-003.md) | 错误码 | STM32G0 | STM32G0 错误码速查表：USB 设备无法枚举 / Unknown device（STM32G0B1RET6 · R01-003） |
| [r01-stm32-g0-error-004.md](./r01-stm32-g0-error-004.md) | 错误码 | STM32G0 | STM32G0 错误码速查表：HAL_UART_Receive() overrun / 串口乱码或…（Nucleo-G071RB · R01-004） |
| [r01-stm32-g0-error-005.md](./r01-stm32-g0-error-005.md) | 错误码 | STM32G0 | STM32G0 错误码速查表：Flash 编程失败 / HAL_FLASH_Program 返回错…（STM32G030F6P6 · R01-005） |
| [r01-stm32-g0-periph-001.md](./r01-stm32-g0-periph-001.md) | 外设/寄存器 | STM32G0 | STM32G0 外设/寄存器速查表：IWDG / WWDG（STM32G030F6P6 · R01-001） |
| [r01-stm32-g0-periph-002.md](./r01-stm32-g0-periph-002.md) | 外设/寄存器 | STM32G0 | STM32G0 外设/寄存器速查表：RTC / 备份域（STM32G071RB · R01-002） |
| [r01-stm32-g0-periph-003.md](./r01-stm32-g0-periph-003.md) | 外设/寄存器 | STM32G0 | STM32G0 外设/寄存器速查表：IWDG / WWDG（STM32G0B1RET6 · R01-003） |
| [r01-stm32-g0-periph-004.md](./r01-stm32-g0-periph-004.md) | 外设/寄存器 | STM32G0 | STM32G0 外设/寄存器速查表：RCC 时钟控制（Nucleo-G071RB · R01-004） |
| [r01-stm32-g0-periph-005.md](./r01-stm32-g0-periph-005.md) | 外设/寄存器 | STM32G0 | STM32G0 外设/寄存器速查表：USART / UART（STM32G030F6P6 · R01-005） |
| [r01-stm32-g0-periph-006.md](./r01-stm32-g0-periph-006.md) | 外设/寄存器 | STM32G0 | STM32G0 外设/寄存器速查表：IWDG / WWDG（STM32G071RB · R01-006） |
| [r01-stm32-g0-periph-007.md](./r01-stm32-g0-periph-007.md) | 外设/寄存器 | STM32G0 | STM32G0 外设/寄存器速查表：I2C（STM32G0B1RET6 · R01-007） |
| [r01-stm32-g0-periph-008.md](./r01-stm32-g0-periph-008.md) | 外设/寄存器 | STM32G0 | STM32G0 外设/寄存器速查表：RTC / 备份域（Nucleo-G071RB · R01-008） |
| [r01-stm32-g0-pinout-001.md](./r01-stm32-g0-pinout-001.md) | 引脚映射 | STM32G0 | STM32G0 引脚映射速查表：PA12（STM32G030F6P6 · R01-001） |
| [r01-stm32-g0-pinout-002.md](./r01-stm32-g0-pinout-002.md) | 引脚映射 | STM32G0 | STM32G0 引脚映射速查表：PB7（STM32G071RB · R01-002） |
| [r01-stm32-g0-pinout-003.md](./r01-stm32-g0-pinout-003.md) | 引脚映射 | STM32G0 | STM32G0 引脚映射速查表：PB0（STM32G0B1RET6 · R01-003） |
| [r01-stm32-g0-pinout-004.md](./r01-stm32-g0-pinout-004.md) | 引脚映射 | STM32G0 | STM32G0 引脚映射速查表：PA9（Nucleo-G071RB · R01-004） |
| [r01-stm32-g0-pinout-005.md](./r01-stm32-g0-pinout-005.md) | 引脚映射 | STM32G0 | STM32G0 引脚映射速查表：PB8（STM32G030F6P6 · R01-005） |
| [r01-stm32-g0-pinout-006.md](./r01-stm32-g0-pinout-006.md) | 引脚映射 | STM32G0 | STM32G0 引脚映射速查表：PA15（STM32G071RB · R01-006） |
| [r01-stm32-g0-pinout-007.md](./r01-stm32-g0-pinout-007.md) | 引脚映射 | STM32G0 | STM32G0 引脚映射速查表：PA2（STM32G0B1RET6 · R01-007） |
| [r01-stm32-g0-pinout-008.md](./r01-stm32-g0-pinout-008.md) | 引脚映射 | STM32G0 | STM32G0 引脚映射速查表：PWM/定时器资源（STM32G0）（Nucleo-G071RB · R01-008） |
| [r01-stm32-g0-porting-001.md](./r01-stm32-g0-porting-001.md) | 移植/验证 | STM32G0 | STM32G0 移植/验证速查表：从 STM32F0 迁到 STM32G0：GPIO 与引脚映射（STM32G030F6P6 · R01-001） |
| [r01-stm32-g0-porting-002.md](./r01-stm32-g0-porting-002.md) | 移植/验证 | STM32G0 | STM32G0 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32G071RB · R01-002） |
| [r01-stm32-g0-porting-003.md](./r01-stm32-g0-porting-003.md) | 移植/验证 | STM32G0 | STM32G0 移植/验证速查表：从 STM32F0 迁到 STM32G0：UART/I2C/SPI 外设（STM32G0B1RET6 · R01-003） |
| [r01-stm32-g0-toolchain-001.md](./r01-stm32-g0-toolchain-001.md) | 工具链命令 | STM32G0 | STM32G0 工具链命令速查表：st-flash 烧录（STM32G030F6P6 · R01-001） |
| [r01-stm32-g0-toolchain-002.md](./r01-stm32-g0-toolchain-002.md) | 工具链命令 | STM32G0 | STM32G0 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32G071RB · R01-002） |
| [r01-stm32-g0-toolchain-003.md](./r01-stm32-g0-toolchain-003.md) | 工具链命令 | STM32G0 | STM32G0 工具链命令速查表：Clangd/静态检查（STM32G0B1RET6 · R01-003） |
| [r01-stm32-g0-toolchain-004.md](./r01-stm32-g0-toolchain-004.md) | 工具链命令 | STM32G0 | STM32G0 工具链命令速查表：Clangd/静态检查（Nucleo-G071RB · R01-004） |
| [r01-stm32-g0-toolchain-005.md](./r01-stm32-g0-toolchain-005.md) | 工具链命令 | STM32G0 | STM32G0 工具链命令速查表：st-flash 烧录（STM32G030F6P6 · R01-005） |
| [r01-stm32-g0-toolchain-006.md](./r01-stm32-g0-toolchain-006.md) | 工具链命令 | STM32G0 | STM32G0 工具链命令速查表：st-flash 烧录（STM32G071RB · R01-006） |
| [r01-stm32-g0-wiring-001.md](./r01-stm32-g0-wiring-001.md) | 模块接线 | STM32G0 | STM32G0 模块接线速查表：BME280/BMP280（STM32G030F6P6 · R01-001） |
| [r01-stm32-g0-wiring-002.md](./r01-stm32-g0-wiring-002.md) | 模块接线 | STM32G0 | STM32G0 模块接线速查表：HC-SR04（STM32G071RB · R01-002） |
| [r01-stm32-g0-wiring-003.md](./r01-stm32-g0-wiring-003.md) | 模块接线 | STM32G0 | STM32G0 模块接线速查表：WS2812B 灯带（STM32G0B1RET6 · R01-003） |
| [r01-stm32-g0-wiring-004.md](./r01-stm32-g0-wiring-004.md) | 模块接线 | STM32G0 | STM32G0 模块接线速查表：NRF24L01+（Nucleo-G071RB · R01-004） |
| [r01-stm32-g0-wiring-005.md](./r01-stm32-g0-wiring-005.md) | 模块接线 | STM32G0 | STM32G0 模块接线速查表：MPU6050（STM32G030F6P6 · R01-005） |
| [r01-stm32-g4-api-001.md](./r01-stm32-g4-api-001.md) | API 对照 | STM32G4 | STM32G4 API 对照速查表：UART DMA + 空闲中断（STM32G431CBU6 · R01-001） |
| [r01-stm32-g4-api-002.md](./r01-stm32-g4-api-002.md) | API 对照 | STM32G4 | STM32G4 API 对照速查表：IWDG 看门狗（STM32G474RET6 · R01-002） |
| [r01-stm32-g4-api-003.md](./r01-stm32-g4-api-003.md) | API 对照 | STM32G4 | STM32G4 API 对照速查表：UART DMA + 空闲中断（STM32G491RE · R01-003） |
| [r01-stm32-g4-api-004.md](./r01-stm32-g4-api-004.md) | API 对照 | STM32G4 | STM32G4 API 对照速查表：RTC 时间/闹钟（Nucleo-G474RE · R01-004） |
| [r01-stm32-g4-api-005.md](./r01-stm32-g4-api-005.md) | API 对照 | STM32G4 | STM32G4 API 对照速查表：Flash 读写/选项字节（STM32G431CBU6 · R01-005） |
| [r01-stm32-g4-api-006.md](./r01-stm32-g4-api-006.md) | API 对照 | STM32G4 | STM32G4 API 对照速查表：GPIO 初始化/输出（STM32G474RET6 · R01-006） |
| [r01-stm32-g4-error-001.md](./r01-stm32-g4-error-001.md) | 错误码 | STM32G4 | STM32G4 错误码速查表：No ST-LINK detected / ST-LINK conn…（STM32G431CBU6 · R01-001） |
| [r01-stm32-g4-error-002.md](./r01-stm32-g4-error-002.md) | 错误码 | STM32G4 | STM32G4 错误码速查表：ADC 读数跳动/始终为 0 或满量程（STM32G474RET6 · R01-002） |
| [r01-stm32-g4-error-003.md](./r01-stm32-g4-error-003.md) | 错误码 | STM32G4 | STM32G4 错误码速查表：Flash 编程失败 / HAL_FLASH_Program 返回错…（STM32G491RE · R01-003） |
| [r01-stm32-g4-error-004.md](./r01-stm32-g4-error-004.md) | 错误码 | STM32G4 | STM32G4 错误码速查表：HAL_I2C_Master_Transmit() returns …（Nucleo-G474RE · R01-004） |
| [r01-stm32-g4-error-005.md](./r01-stm32-g4-error-005.md) | 错误码 | STM32G4 | STM32G4 错误码速查表：HSE not ready / RCC 时钟初始化超时（STM32G431CBU6 · R01-005） |
| [r01-stm32-g4-error-006.md](./r01-stm32-g4-error-006.md) | 错误码 | STM32G4 | STM32G4 错误码速查表：LINK: multiple definition of ...（STM32G474RET6 · R01-006） |
| [r01-stm32-g4-error-007.md](./r01-stm32-g4-error-007.md) | 错误码 | STM32G4 | STM32G4 错误码速查表：ADC 读数跳动/始终为 0 或满量程（STM32G491RE · R01-007） |
| [r01-stm32-g4-periph-001.md](./r01-stm32-g4-periph-001.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：系列专属外设/特性（STM32G431CBU6 · R01-001） |
| [r01-stm32-g4-periph-002.md](./r01-stm32-g4-periph-002.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：ADC（STM32G474RET6 · R01-002） |
| [r01-stm32-g4-periph-003.md](./r01-stm32-g4-periph-003.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：TIM（通用/高级）（STM32G491RE · R01-003） |
| [r01-stm32-g4-periph-004.md](./r01-stm32-g4-periph-004.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：DMA / DMAMUX（Nucleo-G474RE · R01-004） |
| [r01-stm32-g4-periph-005.md](./r01-stm32-g4-periph-005.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：DMA / DMAMUX（STM32G431CBU6 · R01-005） |
| [r01-stm32-g4-periph-006.md](./r01-stm32-g4-periph-006.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：低功耗模式（STM32G474RET6 · R01-006） |
| [r01-stm32-g4-periph-007.md](./r01-stm32-g4-periph-007.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：低功耗模式（STM32G491RE · R01-007） |
| [r01-stm32-g4-periph-008.md](./r01-stm32-g4-periph-008.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：LCD / FMC / DCMI / 以太网（Nucleo-G474RE · R01-008） |
| [r01-stm32-g4-periph-009.md](./r01-stm32-g4-periph-009.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：EXTI / SYSCFG（STM32G431CBU6 · R01-009） |
| [r01-stm32-g4-periph-010.md](./r01-stm32-g4-periph-010.md) | 外设/寄存器 | STM32G4 | STM32G4 外设/寄存器速查表：RTC / 备份域（STM32G474RET6 · R01-010） |
| [r01-stm32-g4-pinout-001.md](./r01-stm32-g4-pinout-001.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：PA14（STM32G431CBU6 · R01-001） |
| [r01-stm32-g4-pinout-002.md](./r01-stm32-g4-pinout-002.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：PA6（STM32G474RET6 · R01-002） |
| [r01-stm32-g4-pinout-003.md](./r01-stm32-g4-pinout-003.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：BOOT0 / NRST（STM32G491RE · R01-003） |
| [r01-stm32-g4-pinout-004.md](./r01-stm32-g4-pinout-004.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：低功耗/唤醒（STM32G4）（Nucleo-G474RE · R01-004） |
| [r01-stm32-g4-pinout-005.md](./r01-stm32-g4-pinout-005.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：PB9（STM32G431CBU6 · R01-005） |
| [r01-stm32-g4-pinout-006.md](./r01-stm32-g4-pinout-006.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：PA12（STM32G474RET6 · R01-006） |
| [r01-stm32-g4-pinout-007.md](./r01-stm32-g4-pinout-007.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：PA5（STM32G491RE · R01-007） |
| [r01-stm32-g4-pinout-008.md](./r01-stm32-g4-pinout-008.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：PB9（Nucleo-G474RE · R01-008） |
| [r01-stm32-g4-pinout-009.md](./r01-stm32-g4-pinout-009.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：下载与调试接口（STM32G4）（STM32G431CBU6 · R01-009） |
| [r01-stm32-g4-pinout-010.md](./r01-stm32-g4-pinout-010.md) | 引脚映射 | STM32G4 | STM32G4 引脚映射速查表：PA14（STM32G474RET6 · R01-010） |
| [r01-stm32-g4-porting-001.md](./r01-stm32-g4-porting-001.md) | 移植/验证 | STM32G4 | STM32G4 移植/验证速查表：从 STM32F4 迁到 STM32G4：GPIO 与引脚映射（STM32G431CBU6 · R01-001） |
| [r01-stm32-g4-porting-002.md](./r01-stm32-g4-porting-002.md) | 移植/验证 | STM32G4 | STM32G4 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32G474RET6 · R01-002） |
| [r01-stm32-g4-porting-003.md](./r01-stm32-g4-porting-003.md) | 移植/验证 | STM32G4 | STM32G4 移植/验证速查表：从 STM32F4 迁到 STM32G4：UART/I2C/SPI 外设（STM32G491RE · R01-003） |
| [r01-stm32-g4-porting-004.md](./r01-stm32-g4-porting-004.md) | 移植/验证 | STM32G4 | STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（Nucleo-G474RE · R01-004） |
| [r01-stm32-g4-toolchain-001.md](./r01-stm32-g4-toolchain-001.md) | 工具链命令 | STM32G4 | STM32G4 工具链命令速查表：串口监控（STM32G431CBU6 · R01-001） |
| [r01-stm32-g4-toolchain-002.md](./r01-stm32-g4-toolchain-002.md) | 工具链命令 | STM32G4 | STM32G4 工具链命令速查表：CubeIDE 无头构建（STM32G474RET6 · R01-002） |
| [r01-stm32-g4-toolchain-003.md](./r01-stm32-g4-toolchain-003.md) | 工具链命令 | STM32G4 | STM32G4 工具链命令速查表：pyocd 烧录（STM32G491RE · R01-003） |
| [r01-stm32-g4-toolchain-004.md](./r01-stm32-g4-toolchain-004.md) | 工具链命令 | STM32G4 | STM32G4 工具链命令速查表：Clangd/静态检查（Nucleo-G474RE · R01-004） |
| [r01-stm32-g4-toolchain-005.md](./r01-stm32-g4-toolchain-005.md) | 工具链命令 | STM32G4 | STM32G4 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32G431CBU6 · R01-005） |
| [r01-stm32-g4-toolchain-006.md](./r01-stm32-g4-toolchain-006.md) | 工具链命令 | STM32G4 | STM32G4 工具链命令速查表：Clangd/静态检查（STM32G474RET6 · R01-006） |
| [r01-stm32-g4-toolchain-007.md](./r01-stm32-g4-toolchain-007.md) | 工具链命令 | STM32G4 | STM32G4 工具链命令速查表：Clangd/静态检查（STM32G491RE · R01-007） |
| [r01-stm32-g4-wiring-001.md](./r01-stm32-g4-wiring-001.md) | 模块接线 | STM32G4 | STM32G4 模块接线速查表：MPU6050（STM32G431CBU6 · R01-001） |
| [r01-stm32-g4-wiring-002.md](./r01-stm32-g4-wiring-002.md) | 模块接线 | STM32G4 | STM32G4 模块接线速查表：L298N / TB6612 电机驱动（STM32G474RET6 · R01-002） |
| [r01-stm32-g4-wiring-003.md](./r01-stm32-g4-wiring-003.md) | 模块接线 | STM32G4 | STM32G4 模块接线速查表：GPS NEO-6M（STM32G491RE · R01-003） |
| [r01-stm32-g4-wiring-004.md](./r01-stm32-g4-wiring-004.md) | 模块接线 | STM32G4 | STM32G4 模块接线速查表：MAX485 RS485（Nucleo-G474RE · R01-004） |
| [r01-stm32-g4-wiring-005.md](./r01-stm32-g4-wiring-005.md) | 模块接线 | STM32G4 | STM32G4 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32G431CBU6 · R01-005） |
| [r01-stm32-g4-wiring-006.md](./r01-stm32-g4-wiring-006.md) | 模块接线 | STM32G4 | STM32G4 模块接线速查表：旋转编码器/按键（STM32G474RET6 · R01-006） |
| [r01-stm32-h5-api-001.md](./r01-stm32-h5-api-001.md) | API 对照 | STM32H5 | STM32H5 API 对照速查表：CAN 收发（STM32H503CBU6 · R01-001） |
| [r01-stm32-h5-api-002.md](./r01-stm32-h5-api-002.md) | API 对照 | STM32H5 | STM32H5 API 对照速查表：Flash 读写/选项字节（STM32H563ZIT6 · R01-002） |
| [r01-stm32-h5-api-003.md](./r01-stm32-h5-api-003.md) | API 对照 | STM32H5 | STM32H5 API 对照速查表：RCC 时钟配置（STM32H573IIK3 · R01-003） |
| [r01-stm32-h5-api-004.md](./r01-stm32-h5-api-004.md) | API 对照 | STM32H5 | STM32H5 API 对照速查表：FreeRTOS/RTOS 集成（Nucleo-H563ZI · R01-004） |
| [r01-stm32-h5-api-005.md](./r01-stm32-h5-api-005.md) | API 对照 | STM32H5 | STM32H5 API 对照速查表：外部中断（STM32H503CBU6 · R01-005） |
| [r01-stm32-h5-error-001.md](./r01-stm32-h5-error-001.md) | 错误码 | STM32H5 | STM32H5 错误码速查表：undefined reference to HAL_GPIO_In…（STM32H503CBU6 · R01-001） |
| [r01-stm32-h5-error-002.md](./r01-stm32-h5-error-002.md) | 错误码 | STM32H5 | STM32H5 错误码速查表：CAN 无法收发 / bus-off（STM32H563ZIT6 · R01-002） |
| [r01-stm32-h5-error-003.md](./r01-stm32-h5-error-003.md) | 错误码 | STM32H5 | STM32H5 错误码速查表：region 'FLASH' overflowed by N byt…（STM32H573IIK3 · R01-003） |
| [r01-stm32-h5-error-004.md](./r01-stm32-h5-error-004.md) | 错误码 | STM32H5 | STM32H5 错误码速查表：USB 设备无法枚举 / Unknown device（Nucleo-H563ZI · R01-004） |
| [r01-stm32-h5-periph-001.md](./r01-stm32-h5-periph-001.md) | 外设/寄存器 | STM32H5 | STM32H5 外设/寄存器速查表：GPIO 复用与电气（STM32H503CBU6 · R01-001） |
| [r01-stm32-h5-periph-002.md](./r01-stm32-h5-periph-002.md) | 外设/寄存器 | STM32H5 | STM32H5 外设/寄存器速查表：DMA / DMAMUX（STM32H563ZIT6 · R01-002） |
| [r01-stm32-h5-periph-003.md](./r01-stm32-h5-periph-003.md) | 外设/寄存器 | STM32H5 | STM32H5 外设/寄存器速查表：IWDG / WWDG（STM32H573IIK3 · R01-003） |
| [r01-stm32-h5-periph-004.md](./r01-stm32-h5-periph-004.md) | 外设/寄存器 | STM32H5 | STM32H5 外设/寄存器速查表：USART / UART（Nucleo-H563ZI · R01-004） |
| [r01-stm32-h5-periph-005.md](./r01-stm32-h5-periph-005.md) | 外设/寄存器 | STM32H5 | STM32H5 外设/寄存器速查表：系列专属外设/特性（STM32H503CBU6 · R01-005） |
| [r01-stm32-h5-periph-006.md](./r01-stm32-h5-periph-006.md) | 外设/寄存器 | STM32H5 | STM32H5 外设/寄存器速查表：ADC（STM32H563ZIT6 · R01-006） |
| [r01-stm32-h5-periph-007.md](./r01-stm32-h5-periph-007.md) | 外设/寄存器 | STM32H5 | STM32H5 外设/寄存器速查表：GPIO 复用与电气（STM32H573IIK3 · R01-007） |
| [r01-stm32-h5-pinout-001.md](./r01-stm32-h5-pinout-001.md) | 引脚映射 | STM32H5 | STM32H5 引脚映射速查表：PA6（STM32H503CBU6 · R01-001） |
| [r01-stm32-h5-pinout-002.md](./r01-stm32-h5-pinout-002.md) | 引脚映射 | STM32H5 | STM32H5 引脚映射速查表：串口/总线默认引脚（STM32H5）（STM32H563ZIT6 · R01-002） |
| [r01-stm32-h5-pinout-003.md](./r01-stm32-h5-pinout-003.md) | 引脚映射 | STM32H5 | STM32H5 引脚映射速查表：PA14（STM32H573IIK3 · R01-003） |
| [r01-stm32-h5-pinout-004.md](./r01-stm32-h5-pinout-004.md) | 引脚映射 | STM32H5 | STM32H5 引脚映射速查表：PA6（Nucleo-H563ZI · R01-004） |
| [r01-stm32-h5-pinout-005.md](./r01-stm32-h5-pinout-005.md) | 引脚映射 | STM32H5 | STM32H5 引脚映射速查表：PA13（STM32H503CBU6 · R01-005） |
| [r01-stm32-h5-pinout-006.md](./r01-stm32-h5-pinout-006.md) | 引脚映射 | STM32H5 | STM32H5 引脚映射速查表：PA14（STM32H563ZIT6 · R01-006） |
| [r01-stm32-h5-pinout-007.md](./r01-stm32-h5-pinout-007.md) | 引脚映射 | STM32H5 | STM32H5 引脚映射速查表：PA7（STM32H573IIK3 · R01-007） |
| [r01-stm32-h5-porting-001.md](./r01-stm32-h5-porting-001.md) | 移植/验证 | STM32H5 | STM32H5 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32H503CBU6 · R01-001） |
| [r01-stm32-h5-porting-002.md](./r01-stm32-h5-porting-002.md) | 移植/验证 | STM32H5 | STM32H5 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32H563ZIT6 · R01-002） |
| [r01-stm32-h5-porting-003.md](./r01-stm32-h5-porting-003.md) | 移植/验证 | STM32H5 | STM32H5 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32H573IIK3 · R01-003） |
| [r01-stm32-h5-toolchain-001.md](./r01-stm32-h5-toolchain-001.md) | 工具链命令 | STM32H5 | STM32H5 工具链命令速查表：擦除整片（STM32H503CBU6 · R01-001） |
| [r01-stm32-h5-toolchain-002.md](./r01-stm32-h5-toolchain-002.md) | 工具链命令 | STM32H5 | STM32H5 工具链命令速查表：probe-rs 烧录（STM32H563ZIT6 · R01-002） |
| [r01-stm32-h5-toolchain-003.md](./r01-stm32-h5-toolchain-003.md) | 工具链命令 | STM32H5 | STM32H5 工具链命令速查表：STM32CubeMX 生成（STM32H573IIK3 · R01-003） |
| [r01-stm32-h5-toolchain-004.md](./r01-stm32-h5-toolchain-004.md) | 工具链命令 | STM32H5 | STM32H5 工具链命令速查表：工具链版本（Nucleo-H563ZI · R01-004） |
| [r01-stm32-h5-toolchain-005.md](./r01-stm32-h5-toolchain-005.md) | 工具链命令 | STM32H5 | STM32H5 工具链命令速查表：OpenOCD 烧录（STM32H503CBU6 · R01-005） |
| [r01-stm32-h5-wiring-001.md](./r01-stm32-h5-wiring-001.md) | 模块接线 | STM32H5 | STM32H5 模块接线速查表：GPS NEO-6M（STM32H503CBU6 · R01-001） |
| [r01-stm32-h5-wiring-002.md](./r01-stm32-h5-wiring-002.md) | 模块接线 | STM32H5 | STM32H5 模块接线速查表：INA219 / ADS1115（STM32H563ZIT6 · R01-002） |
| [r01-stm32-h5-wiring-003.md](./r01-stm32-h5-wiring-003.md) | 模块接线 | STM32H5 | STM32H5 模块接线速查表：HX711 称重（STM32H573IIK3 · R01-003） |
| [r01-stm32-h5-wiring-004.md](./r01-stm32-h5-wiring-004.md) | 模块接线 | STM32H5 | STM32H5 模块接线速查表：NRF24L01+（Nucleo-H563ZI · R01-004） |
| [r01-stm32-h7-api-001.md](./r01-stm32-h7-api-001.md) | API 对照 | STM32H7 | STM32H7 API 对照速查表：DMA 配置（STM32H743ZIT6 · R01-001） |
| [r01-stm32-h7-api-002.md](./r01-stm32-h7-api-002.md) | API 对照 | STM32H7 | STM32H7 API 对照速查表：Flash 读写/选项字节（STM32H750VBT6 · R01-002） |
| [r01-stm32-h7-api-003.md](./r01-stm32-h7-api-003.md) | API 对照 | STM32H7 | STM32H7 API 对照速查表：USB CDC/设备（STM32H723ZGT6 · R01-003） |
| [r01-stm32-h7-api-004.md](./r01-stm32-h7-api-004.md) | API 对照 | STM32H7 | STM32H7 API 对照速查表：STM32duino/Arduino 兼容（Nucleo-H743ZI2 · R01-004） |
| [r01-stm32-h7-api-005.md](./r01-stm32-h7-api-005.md) | API 对照 | STM32H7 | STM32H7 API 对照速查表：ADC 采样（STM32H743ZIT6 · R01-005） |
| [r01-stm32-h7-api-006.md](./r01-stm32-h7-api-006.md) | API 对照 | STM32H7 | STM32H7 API 对照速查表：外部中断（STM32H750VBT6 · R01-006） |
| [r01-stm32-h7-api-007.md](./r01-stm32-h7-api-007.md) | API 对照 | STM32H7 | STM32H7 API 对照速查表：低功耗进入/唤醒（STM32H723ZGT6 · R01-007） |
| [r01-stm32-h7-error-001.md](./r01-stm32-h7-error-001.md) | 错误码 | STM32H7 | STM32H7 错误码速查表：Error[Pe020]: identifier ... is un…（STM32H743ZIT6 · R01-001） |
| [r01-stm32-h7-error-002.md](./r01-stm32-h7-error-002.md) | 错误码 | STM32H7 | STM32H7 错误码速查表：独立看门狗 IWDG 反复复位（STM32H750VBT6 · R01-002） |
| [r01-stm32-h7-error-003.md](./r01-stm32-h7-error-003.md) | 错误码 | STM32H7 | STM32H7 错误码速查表：Error[Pe020]: identifier ... is un…（STM32H723ZGT6 · R01-003） |
| [r01-stm32-h7-error-004.md](./r01-stm32-h7-error-004.md) | 错误码 | STM32H7 | STM32H7 错误码速查表：HSE not ready / RCC 时钟初始化超时（Nucleo-H743ZI2 · R01-004） |
| [r01-stm32-h7-error-005.md](./r01-stm32-h7-error-005.md) | 错误码 | STM32H7 | STM32H7 错误码速查表：STM32 HAL_Delay 卡死 / SysTick 不工作（STM32H743ZIT6 · R01-005） |
| [r01-stm32-h7-error-006.md](./r01-stm32-h7-error-006.md) | 错误码 | STM32H7 | STM32H7 错误码速查表：PWM 无输出 / 占空比不对（STM32H750VBT6 · R01-006） |
| [r01-stm32-h7-error-007.md](./r01-stm32-h7-error-007.md) | 错误码 | STM32H7 | STM32H7 错误码速查表：PWM 无输出 / 占空比不对（STM32H723ZGT6 · R01-007） |
| [r01-stm32-h7-periph-001.md](./r01-stm32-h7-periph-001.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：系列专属外设/特性（STM32H743ZIT6 · R01-001） |
| [r01-stm32-h7-periph-002.md](./r01-stm32-h7-periph-002.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：CAN / FDCAN（STM32H750VBT6 · R01-002） |
| [r01-stm32-h7-periph-003.md](./r01-stm32-h7-periph-003.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：DAC（按型号）（STM32H723ZGT6 · R01-003） |
| [r01-stm32-h7-periph-004.md](./r01-stm32-h7-periph-004.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：GPIO 复用与电气（Nucleo-H743ZI2 · R01-004） |
| [r01-stm32-h7-periph-005.md](./r01-stm32-h7-periph-005.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：USART / UART（STM32H743ZIT6 · R01-005） |
| [r01-stm32-h7-periph-006.md](./r01-stm32-h7-periph-006.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：低功耗模式（STM32H750VBT6 · R01-006） |
| [r01-stm32-h7-periph-007.md](./r01-stm32-h7-periph-007.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：系列专属外设/特性（STM32H723ZGT6 · R01-007） |
| [r01-stm32-h7-periph-008.md](./r01-stm32-h7-periph-008.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：DMA / DMAMUX（Nucleo-H743ZI2 · R01-008） |
| [r01-stm32-h7-periph-009.md](./r01-stm32-h7-periph-009.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：Flash 与启动（STM32H743ZIT6 · R01-009） |
| [r01-stm32-h7-periph-010.md](./r01-stm32-h7-periph-010.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：CAN / FDCAN（STM32H750VBT6 · R01-010） |
| [r01-stm32-h7-periph-011.md](./r01-stm32-h7-periph-011.md) | 外设/寄存器 | STM32H7 | STM32H7 外设/寄存器速查表：CAN / FDCAN（STM32H723ZGT6 · R01-011） |
| [r01-stm32-h7-pinout-001.md](./r01-stm32-h7-pinout-001.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：串口/总线默认引脚（STM32H7）（STM32H743ZIT6 · R01-001） |
| [r01-stm32-h7-pinout-002.md](./r01-stm32-h7-pinout-002.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：PA6（STM32H750VBT6 · R01-002） |
| [r01-stm32-h7-pinout-003.md](./r01-stm32-h7-pinout-003.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：ADC/模拟输入（STM32H7）（STM32H723ZGT6 · R01-003） |
| [r01-stm32-h7-pinout-004.md](./r01-stm32-h7-pinout-004.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：PA13（Nucleo-H743ZI2 · R01-004） |
| [r01-stm32-h7-pinout-005.md](./r01-stm32-h7-pinout-005.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：PA4（STM32H743ZIT6 · R01-005） |
| [r01-stm32-h7-pinout-006.md](./r01-stm32-h7-pinout-006.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：PA8（STM32H750VBT6 · R01-006） |
| [r01-stm32-h7-pinout-007.md](./r01-stm32-h7-pinout-007.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：引脚分配与 strapping 检查（STM32H7）（STM32H723ZGT6 · R01-007） |
| [r01-stm32-h7-pinout-008.md](./r01-stm32-h7-pinout-008.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：PB8（Nucleo-H743ZI2 · R01-008） |
| [r01-stm32-h7-pinout-009.md](./r01-stm32-h7-pinout-009.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：PA13（STM32H743ZIT6 · R01-009） |
| [r01-stm32-h7-pinout-010.md](./r01-stm32-h7-pinout-010.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：PB0（STM32H750VBT6 · R01-010） |
| [r01-stm32-h7-pinout-011.md](./r01-stm32-h7-pinout-011.md) | 引脚映射 | STM32H7 | STM32H7 引脚映射速查表：PA14（STM32H723ZGT6 · R01-011） |
| [r01-stm32-h7-porting-001.md](./r01-stm32-h7-porting-001.md) | 移植/验证 | STM32H7 | STM32H7 移植/验证速查表：从 STM32F4 迁到 STM32H7：GPIO 与引脚映射（STM32H743ZIT6 · R01-001） |
| [r01-stm32-h7-porting-002.md](./r01-stm32-h7-porting-002.md) | 移植/验证 | STM32H7 | STM32H7 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32H750VBT6 · R01-002） |
| [r01-stm32-h7-porting-003.md](./r01-stm32-h7-porting-003.md) | 移植/验证 | STM32H7 | STM32H7 移植/验证速查表：从 STM32F4 迁到 STM32H7：UART/I2C/SPI 外设（STM32H723ZGT6 · R01-003） |
| [r01-stm32-h7-porting-004.md](./r01-stm32-h7-porting-004.md) | 移植/验证 | STM32H7 | STM32H7 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（Nucleo-H743ZI2 · R01-004） |
| [r01-stm32-h7-porting-005.md](./r01-stm32-h7-porting-005.md) | 移植/验证 | STM32H7 | STM32H7 移植/验证速查表：从 STM32F4 迁到 STM32H7：ADC/PWM 模拟外设（STM32H743ZIT6 · R01-005） |
| [r01-stm32-h7-toolchain-001.md](./r01-stm32-h7-toolchain-001.md) | 工具链命令 | STM32H7 | STM32H7 工具链命令速查表：probe-rs 烧录（STM32H743ZIT6 · R01-001） |
| [r01-stm32-h7-toolchain-002.md](./r01-stm32-h7-toolchain-002.md) | 工具链命令 | STM32H7 | STM32H7 工具链命令速查表：USB DFU 烧录（STM32H750VBT6 · R01-002） |
| [r01-stm32-h7-toolchain-003.md](./r01-stm32-h7-toolchain-003.md) | 工具链命令 | STM32H7 | STM32H7 工具链命令速查表：查看尺寸/段（STM32H723ZGT6 · R01-003） |
| [r01-stm32-h7-toolchain-004.md](./r01-stm32-h7-toolchain-004.md) | 工具链命令 | STM32H7 | STM32H7 工具链命令速查表：STM32CubeProgrammer CLI（Nucleo-H743ZI2 · R01-004） |
| [r01-stm32-h7-toolchain-005.md](./r01-stm32-h7-toolchain-005.md) | 工具链命令 | STM32H7 | STM32H7 工具链命令速查表：st-flash 烧录（STM32H743ZIT6 · R01-005） |
| [r01-stm32-h7-toolchain-006.md](./r01-stm32-h7-toolchain-006.md) | 工具链命令 | STM32H7 | STM32H7 工具链命令速查表：工具链版本（STM32H750VBT6 · R01-006） |
| [r01-stm32-h7-toolchain-007.md](./r01-stm32-h7-toolchain-007.md) | 工具链命令 | STM32H7 | STM32H7 工具链命令速查表：串口监控（STM32H723ZGT6 · R01-007） |
| [r01-stm32-h7-toolchain-008.md](./r01-stm32-h7-toolchain-008.md) | 工具链命令 | STM32H7 | STM32H7 工具链命令速查表：STM32CubeMX 生成（Nucleo-H743ZI2 · R01-008） |
| [r01-stm32-h7-wiring-001.md](./r01-stm32-h7-wiring-001.md) | 模块接线 | STM32H7 | STM32H7 模块接线速查表：继电器模块（STM32H743ZIT6 · R01-001） |
| [r01-stm32-h7-wiring-002.md](./r01-stm32-h7-wiring-002.md) | 模块接线 | STM32H7 | STM32H7 模块接线速查表：有源蜂鸣器/LED（STM32H750VBT6 · R01-002） |
| [r01-stm32-h7-wiring-003.md](./r01-stm32-h7-wiring-003.md) | 模块接线 | STM32H7 | STM32H7 模块接线速查表：ST7789 SPI TFT（STM32H723ZGT6 · R01-003） |
| [r01-stm32-h7-wiring-004.md](./r01-stm32-h7-wiring-004.md) | 模块接线 | STM32H7 | STM32H7 模块接线速查表：SX1278 LoRa（Nucleo-H743ZI2 · R01-004） |
| [r01-stm32-h7-wiring-005.md](./r01-stm32-h7-wiring-005.md) | 模块接线 | STM32H7 | STM32H7 模块接线速查表：L298N / TB6612 电机驱动（STM32H743ZIT6 · R01-005） |
| [r01-stm32-h7-wiring-006.md](./r01-stm32-h7-wiring-006.md) | 模块接线 | STM32H7 | STM32H7 模块接线速查表：GPS NEO-6M（STM32H750VBT6 · R01-006） |
| [r01-stm32-l0-api-001.md](./r01-stm32-l0-api-001.md) | API 对照 | STM32L0 | STM32L0 API 对照速查表：USB CDC/设备（STM32L031G6U6 · R01-001） |
| [r01-stm32-l0-api-002.md](./r01-stm32-l0-api-002.md) | API 对照 | STM32L0 | STM32L0 API 对照速查表：低功耗进入/唤醒（STM32L053R8T6 · R01-002） |
| [r01-stm32-l0-api-003.md](./r01-stm32-l0-api-003.md) | API 对照 | STM32L0 | STM32L0 API 对照速查表：UART DMA + 空闲中断（STM32L071CZT6 · R01-003） |
| [r01-stm32-l0-api-004.md](./r01-stm32-l0-api-004.md) | API 对照 | STM32L0 | STM32L0 API 对照速查表：RTC 时间/闹钟（Nucleo-L031K6 · R01-004） |
| [r01-stm32-l0-error-001.md](./r01-stm32-l0-error-001.md) | 错误码 | STM32L0 | STM32L0 错误码速查表：No ST-LINK detected / ST-LINK conn…（STM32L031G6U6 · R01-001） |
| [r01-stm32-l0-error-002.md](./r01-stm32-l0-error-002.md) | 错误码 | STM32L0 | STM32L0 错误码速查表：region 'FLASH' overflowed by N byt…（STM32L053R8T6 · R01-002） |
| [r01-stm32-l0-error-003.md](./r01-stm32-l0-error-003.md) | 错误码 | STM32L0 | STM32L0 错误码速查表：HardFault_Handler 死循环 / HardFault（STM32L071CZT6 · R01-003） |
| [r01-stm32-l0-error-004.md](./r01-stm32-l0-error-004.md) | 错误码 | STM32L0 | STM32L0 错误码速查表：ADC 读数跳动/始终为 0 或满量程（Nucleo-L031K6 · R01-004） |
| [r01-stm32-l0-periph-001.md](./r01-stm32-l0-periph-001.md) | 外设/寄存器 | STM32L0 | STM32L0 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32L031G6U6 · R01-001） |
| [r01-stm32-l0-periph-002.md](./r01-stm32-l0-periph-002.md) | 外设/寄存器 | STM32L0 | STM32L0 外设/寄存器速查表：低功耗模式（STM32L053R8T6 · R01-002） |
| [r01-stm32-l0-periph-003.md](./r01-stm32-l0-periph-003.md) | 外设/寄存器 | STM32L0 | STM32L0 外设/寄存器速查表：RCC 时钟控制（STM32L071CZT6 · R01-003） |
| [r01-stm32-l0-periph-004.md](./r01-stm32-l0-periph-004.md) | 外设/寄存器 | STM32L0 | STM32L0 外设/寄存器速查表：SYSCFG / AFIO / 封装（Nucleo-L031K6 · R01-004） |
| [r01-stm32-l0-periph-005.md](./r01-stm32-l0-periph-005.md) | 外设/寄存器 | STM32L0 | STM32L0 外设/寄存器速查表：SPI（STM32L031G6U6 · R01-005） |
| [r01-stm32-l0-periph-006.md](./r01-stm32-l0-periph-006.md) | 外设/寄存器 | STM32L0 | STM32L0 外设/寄存器速查表：SYSCFG / AFIO / 封装（STM32L053R8T6 · R01-006） |
| [r01-stm32-l0-pinout-001.md](./r01-stm32-l0-pinout-001.md) | 引脚映射 | STM32L0 | STM32L0 引脚映射速查表：PA2（STM32L031G6U6 · R01-001） |
| [r01-stm32-l0-pinout-002.md](./r01-stm32-l0-pinout-002.md) | 引脚映射 | STM32L0 | STM32L0 引脚映射速查表：PB1（STM32L053R8T6 · R01-002） |
| [r01-stm32-l0-pinout-003.md](./r01-stm32-l0-pinout-003.md) | 引脚映射 | STM32L0 | STM32L0 引脚映射速查表：引脚分配与 strapping 检查（STM32L0）（STM32L071CZT6 · R01-003） |
| [r01-stm32-l0-pinout-004.md](./r01-stm32-l0-pinout-004.md) | 引脚映射 | STM32L0 | STM32L0 引脚映射速查表：BOOT0 / NRST（Nucleo-L031K6 · R01-004） |
| [r01-stm32-l0-pinout-005.md](./r01-stm32-l0-pinout-005.md) | 引脚映射 | STM32L0 | STM32L0 引脚映射速查表：PB6（STM32L031G6U6 · R01-005） |
| [r01-stm32-l0-pinout-006.md](./r01-stm32-l0-pinout-006.md) | 引脚映射 | STM32L0 | STM32L0 引脚映射速查表：低功耗/唤醒（STM32L0）（STM32L053R8T6 · R01-006） |
| [r01-stm32-l0-porting-001.md](./r01-stm32-l0-porting-001.md) | 移植/验证 | STM32L0 | STM32L0 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32L031G6U6 · R01-001） |
| [r01-stm32-l0-porting-002.md](./r01-stm32-l0-porting-002.md) | 移植/验证 | STM32L0 | STM32L0 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32L053R8T6 · R01-002） |
| [r01-stm32-l0-porting-003.md](./r01-stm32-l0-porting-003.md) | 移植/验证 | STM32L0 | STM32L0 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32L071CZT6 · R01-003） |
| [r01-stm32-l0-toolchain-001.md](./r01-stm32-l0-toolchain-001.md) | 工具链命令 | STM32L0 | STM32L0 工具链命令速查表：OpenOCD 烧录（STM32L031G6U6 · R01-001） |
| [r01-stm32-l0-toolchain-002.md](./r01-stm32-l0-toolchain-002.md) | 工具链命令 | STM32L0 | STM32L0 工具链命令速查表：st-info 探测（STM32L053R8T6 · R01-002） |
| [r01-stm32-l0-toolchain-003.md](./r01-stm32-l0-toolchain-003.md) | 工具链命令 | STM32L0 | STM32L0 工具链命令速查表：CubeIDE 无头构建（STM32L071CZT6 · R01-003） |
| [r01-stm32-l0-toolchain-004.md](./r01-stm32-l0-toolchain-004.md) | 工具链命令 | STM32L0 | STM32L0 工具链命令速查表：STM32CubeProgrammer DFU/UART（Nucleo-L031K6 · R01-004） |
| [r01-stm32-l0-wiring-001.md](./r01-stm32-l0-wiring-001.md) | 模块接线 | STM32L0 | STM32L0 模块接线速查表：microSD 卡（SDIO/SPI）（STM32L031G6U6 · R01-001） |
| [r01-stm32-l0-wiring-002.md](./r01-stm32-l0-wiring-002.md) | 模块接线 | STM32L0 | STM32L0 模块接线速查表：microSD 卡（SDIO/SPI）（STM32L053R8T6 · R01-002） |
| [r01-stm32-l0-wiring-003.md](./r01-stm32-l0-wiring-003.md) | 模块接线 | STM32L0 | STM32L0 模块接线速查表：MAX485 RS485（STM32L071CZT6 · R01-003） |
| [r01-stm32-l1-api-001.md](./r01-stm32-l1-api-001.md) | API 对照 | STM32L1 | STM32L1 API 对照速查表：RCC 时钟配置（STM32L151CBT6 · R01-001） |
| [r01-stm32-l1-api-002.md](./r01-stm32-l1-api-002.md) | API 对照 | STM32L1 | STM32L1 API 对照速查表：USB CDC/设备（STM32L152RET6 · R01-002） |
| [r01-stm32-l1-api-003.md](./r01-stm32-l1-api-003.md) | API 对照 | STM32L1 | STM32L1 API 对照速查表：STM32duino/Arduino 兼容（STM32L162ZET6 · R01-003） |
| [r01-stm32-l1-api-004.md](./r01-stm32-l1-api-004.md) | API 对照 | STM32L1 | STM32L1 API 对照速查表：IWDG 看门狗（Nucleo-L152RE · R01-004） |
| [r01-stm32-l1-error-001.md](./r01-stm32-l1-error-001.md) | 错误码 | STM32L1 | STM32L1 错误码速查表：st-flash: Unknown memory region / …（STM32L151CBT6 · R01-001） |
| [r01-stm32-l1-error-002.md](./r01-stm32-l1-error-002.md) | 错误码 | STM32L1 | STM32L1 错误码速查表：USB 设备无法枚举 / Unknown device（STM32L152RET6 · R01-002） |
| [r01-stm32-l1-error-003.md](./r01-stm32-l1-error-003.md) | 错误码 | STM32L1 | STM32L1 错误码速查表：HardFault_Handler 死循环 / HardFault（STM32L162ZET6 · R01-003） |
| [r01-stm32-l1-error-004.md](./r01-stm32-l1-error-004.md) | 错误码 | STM32L1 | STM32L1 错误码速查表：ADC 读数跳动/始终为 0 或满量程（Nucleo-L152RE · R01-004） |
| [r01-stm32-l1-error-005.md](./r01-stm32-l1-error-005.md) | 错误码 | STM32L1 | STM32L1 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32L151CBT6 · R01-005） |
| [r01-stm32-l1-periph-001.md](./r01-stm32-l1-periph-001.md) | 外设/寄存器 | STM32L1 | STM32L1 外设/寄存器速查表：RCC 时钟控制（STM32L151CBT6 · R01-001） |
| [r01-stm32-l1-periph-002.md](./r01-stm32-l1-periph-002.md) | 外设/寄存器 | STM32L1 | STM32L1 外设/寄存器速查表：低功耗模式（STM32L152RET6 · R01-002） |
| [r01-stm32-l1-periph-003.md](./r01-stm32-l1-periph-003.md) | 外设/寄存器 | STM32L1 | STM32L1 外设/寄存器速查表：EXTI / SYSCFG（STM32L162ZET6 · R01-003） |
| [r01-stm32-l1-periph-004.md](./r01-stm32-l1-periph-004.md) | 外设/寄存器 | STM32L1 | STM32L1 外设/寄存器速查表：SYSCFG / AFIO / 封装（Nucleo-L152RE · R01-004） |
| [r01-stm32-l1-periph-005.md](./r01-stm32-l1-periph-005.md) | 外设/寄存器 | STM32L1 | STM32L1 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32L151CBT6 · R01-005） |
| [r01-stm32-l1-periph-006.md](./r01-stm32-l1-periph-006.md) | 外设/寄存器 | STM32L1 | STM32L1 外设/寄存器速查表：IWDG / WWDG（STM32L152RET6 · R01-006） |
| [r01-stm32-l1-periph-007.md](./r01-stm32-l1-periph-007.md) | 外设/寄存器 | STM32L1 | STM32L1 外设/寄存器速查表：TIM（通用/高级）（STM32L162ZET6 · R01-007） |
| [r01-stm32-l1-pinout-001.md](./r01-stm32-l1-pinout-001.md) | 引脚映射 | STM32L1 | STM32L1 引脚映射速查表：电气与驱动能力（STM32L1）（STM32L151CBT6 · R01-001） |
| [r01-stm32-l1-pinout-002.md](./r01-stm32-l1-pinout-002.md) | 引脚映射 | STM32L1 | STM32L1 引脚映射速查表：PC13（STM32L152RET6 · R01-002） |
| [r01-stm32-l1-pinout-003.md](./r01-stm32-l1-pinout-003.md) | 引脚映射 | STM32L1 | STM32L1 引脚映射速查表：PA1（STM32L162ZET6 · R01-003） |
| [r01-stm32-l1-pinout-004.md](./r01-stm32-l1-pinout-004.md) | 引脚映射 | STM32L1 | STM32L1 引脚映射速查表：PB1（Nucleo-L152RE · R01-004） |
| [r01-stm32-l1-pinout-005.md](./r01-stm32-l1-pinout-005.md) | 引脚映射 | STM32L1 | STM32L1 引脚映射速查表：电源与去耦（STM32L1）（STM32L151CBT6 · R01-005） |
| [r01-stm32-l1-pinout-006.md](./r01-stm32-l1-pinout-006.md) | 引脚映射 | STM32L1 | STM32L1 引脚映射速查表：电气与驱动能力（STM32L1）（STM32L152RET6 · R01-006） |
| [r01-stm32-l1-pinout-007.md](./r01-stm32-l1-pinout-007.md) | 引脚映射 | STM32L1 | STM32L1 引脚映射速查表：PA5（STM32L162ZET6 · R01-007） |
| [r01-stm32-l1-porting-001.md](./r01-stm32-l1-porting-001.md) | 移植/验证 | STM32L1 | STM32L1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32L151CBT6 · R01-001） |
| [r01-stm32-l1-porting-002.md](./r01-stm32-l1-porting-002.md) | 移植/验证 | STM32L1 | STM32L1 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32L152RET6 · R01-002） |
| [r01-stm32-l1-porting-003.md](./r01-stm32-l1-porting-003.md) | 移植/验证 | STM32L1 | STM32L1 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32L162ZET6 · R01-003） |
| [r01-stm32-l1-toolchain-001.md](./r01-stm32-l1-toolchain-001.md) | 工具链命令 | STM32L1 | STM32L1 工具链命令速查表：probe-rs 烧录（STM32L151CBT6 · R01-001） |
| [r01-stm32-l1-toolchain-002.md](./r01-stm32-l1-toolchain-002.md) | 工具链命令 | STM32L1 | STM32L1 工具链命令速查表：OpenOCD 连接诊断（STM32L152RET6 · R01-002） |
| [r01-stm32-l1-toolchain-003.md](./r01-stm32-l1-toolchain-003.md) | 工具链命令 | STM32L1 | STM32L1 工具链命令速查表：pyocd 烧录（STM32L162ZET6 · R01-003） |
| [r01-stm32-l1-toolchain-004.md](./r01-stm32-l1-toolchain-004.md) | 工具链命令 | STM32L1 | STM32L1 工具链命令速查表：STM32CubeProgrammer CLI（Nucleo-L152RE · R01-004） |
| [r01-stm32-l1-toolchain-005.md](./r01-stm32-l1-toolchain-005.md) | 工具链命令 | STM32L1 | STM32L1 工具链命令速查表：Clangd/静态检查（STM32L151CBT6 · R01-005） |
| [r01-stm32-l1-wiring-001.md](./r01-stm32-l1-wiring-001.md) | 模块接线 | STM32L1 | STM32L1 模块接线速查表：MAX485 RS485（STM32L151CBT6 · R01-001） |
| [r01-stm32-l1-wiring-002.md](./r01-stm32-l1-wiring-002.md) | 模块接线 | STM32L1 | STM32L1 模块接线速查表：W25Q64 SPI Flash（STM32L152RET6 · R01-002） |
| [r01-stm32-l1-wiring-003.md](./r01-stm32-l1-wiring-003.md) | 模块接线 | STM32L1 | STM32L1 模块接线速查表：SG90/MG996R 舵机（STM32L162ZET6 · R01-003） |
| [r01-stm32-l1-wiring-004.md](./r01-stm32-l1-wiring-004.md) | 模块接线 | STM32L1 | STM32L1 模块接线速查表：MAX485 RS485（Nucleo-L152RE · R01-004） |
| [r01-stm32-l4-api-001.md](./r01-stm32-l4-api-001.md) | API 对照 | STM32L4/L4+ | STM32L4/L4+ API 对照速查表：PWM 输出（STM32L432KC · R01-001） |
| [r01-stm32-l4-api-002.md](./r01-stm32-l4-api-002.md) | API 对照 | STM32L4/L4+ | STM32L4/L4+ API 对照速查表：UART DMA + 空闲中断（STM32L476RGT6 · R01-002） |
| [r01-stm32-l4-api-003.md](./r01-stm32-l4-api-003.md) | API 对照 | STM32L4/L4+ | STM32L4/L4+ API 对照速查表：IWDG 看门狗（STM32L4R5ZIT6 · R01-003） |
| [r01-stm32-l4-api-004.md](./r01-stm32-l4-api-004.md) | API 对照 | STM32L4/L4+ | STM32L4/L4+ API 对照速查表：CAN 收发（Nucleo-L476RG · R01-004） |
| [r01-stm32-l4-api-005.md](./r01-stm32-l4-api-005.md) | API 对照 | STM32L4/L4+ | STM32L4/L4+ API 对照速查表：GPIO 读取/上下拉（STM32L432KC · R01-005） |
| [r01-stm32-l4-api-006.md](./r01-stm32-l4-api-006.md) | API 对照 | STM32L4/L4+ | STM32L4/L4+ API 对照速查表：RTC 时间/闹钟（STM32L476RGT6 · R01-006） |
| [r01-stm32-l4-error-001.md](./r01-stm32-l4-error-001.md) | 错误码 | STM32L4/L4+ | STM32L4/L4+ 错误码速查表：undefined reference to HAL_GPIO_In…（STM32L432KC · R01-001） |
| [r01-stm32-l4-error-002.md](./r01-stm32-l4-error-002.md) | 错误码 | STM32L4/L4+ | STM32L4/L4+ 错误码速查表：HAL_I2C_Master_Transmit() returns …（STM32L476RGT6 · R01-002） |
| [r01-stm32-l4-error-003.md](./r01-stm32-l4-error-003.md) | 错误码 | STM32L4/L4+ | STM32L4/L4+ 错误码速查表：undefined reference to HAL_GPIO_In…（STM32L4R5ZIT6 · R01-003） |
| [r01-stm32-l4-error-004.md](./r01-stm32-l4-error-004.md) | 错误码 | STM32L4/L4+ | STM32L4/L4+ 错误码速查表：STM32 HAL_Delay 卡死 / SysTick 不工作（Nucleo-L476RG · R01-004） |
| [r01-stm32-l4-error-005.md](./r01-stm32-l4-error-005.md) | 错误码 | STM32L4/L4+ | STM32L4/L4+ 错误码速查表：LINK: multiple definition of ...（STM32L432KC · R01-005） |
| [r01-stm32-l4-error-006.md](./r01-stm32-l4-error-006.md) | 错误码 | STM32L4/L4+ | STM32L4/L4+ 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32L476RGT6 · R01-006） |
| [r01-stm32-l4-periph-001.md](./r01-stm32-l4-periph-001.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：RNG / CRYP / HASH / PKA（STM32L432KC · R01-001） |
| [r01-stm32-l4-periph-002.md](./r01-stm32-l4-periph-002.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：RNG / CRYP / HASH / PKA（STM32L476RGT6 · R01-002） |
| [r01-stm32-l4-periph-003.md](./r01-stm32-l4-periph-003.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：EXTI / SYSCFG（STM32L4R5ZIT6 · R01-003） |
| [r01-stm32-l4-periph-004.md](./r01-stm32-l4-periph-004.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：I2C（Nucleo-L476RG · R01-004） |
| [r01-stm32-l4-periph-005.md](./r01-stm32-l4-periph-005.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：系列专属外设/特性（STM32L432KC · R01-005） |
| [r01-stm32-l4-periph-006.md](./r01-stm32-l4-periph-006.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：CAN / FDCAN（STM32L476RGT6 · R01-006） |
| [r01-stm32-l4-periph-007.md](./r01-stm32-l4-periph-007.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：RCC 时钟控制（STM32L4R5ZIT6 · R01-007） |
| [r01-stm32-l4-periph-008.md](./r01-stm32-l4-periph-008.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：CAN / FDCAN（Nucleo-L476RG · R01-008） |
| [r01-stm32-l4-periph-009.md](./r01-stm32-l4-periph-009.md) | 外设/寄存器 | STM32L4/L4+ | STM32L4/L4+ 外设/寄存器速查表：Flash 与启动（STM32L432KC · R01-009） |
| [r01-stm32-l4-pinout-001.md](./r01-stm32-l4-pinout-001.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：PB9（STM32L432KC · R01-001） |
| [r01-stm32-l4-pinout-002.md](./r01-stm32-l4-pinout-002.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：PB8（STM32L476RGT6 · R01-002） |
| [r01-stm32-l4-pinout-003.md](./r01-stm32-l4-pinout-003.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：PA6（STM32L4R5ZIT6 · R01-003） |
| [r01-stm32-l4-pinout-004.md](./r01-stm32-l4-pinout-004.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：串口/总线默认引脚（STM32L4/L4+）（Nucleo-L476RG · R01-004） |
| [r01-stm32-l4-pinout-005.md](./r01-stm32-l4-pinout-005.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：PA14（STM32L432KC · R01-005） |
| [r01-stm32-l4-pinout-006.md](./r01-stm32-l4-pinout-006.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：PA0（STM32L476RGT6 · R01-006） |
| [r01-stm32-l4-pinout-007.md](./r01-stm32-l4-pinout-007.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：PB8（STM32L4R5ZIT6 · R01-007） |
| [r01-stm32-l4-pinout-008.md](./r01-stm32-l4-pinout-008.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：Flash/PSRAM/存储占用（STM32L4/L4+）（Nucleo-L476RG · R01-008） |
| [r01-stm32-l4-pinout-009.md](./r01-stm32-l4-pinout-009.md) | 引脚映射 | STM32L4/L4+ | STM32L4/L4+ 引脚映射速查表：PA12（STM32L432KC · R01-009） |
| [r01-stm32-l4-porting-001.md](./r01-stm32-l4-porting-001.md) | 移植/验证 | STM32L4/L4+ | STM32L4/L4+ 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：GPIO 与引脚映射（STM32L432KC · R01-001） |
| [r01-stm32-l4-porting-002.md](./r01-stm32-l4-porting-002.md) | 移植/验证 | STM32L4/L4+ | STM32L4/L4+ 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32L476RGT6 · R01-002） |
| [r01-stm32-l4-porting-003.md](./r01-stm32-l4-porting-003.md) | 移植/验证 | STM32L4/L4+ | STM32L4/L4+ 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：UART/I2C/SPI 外设（STM32L4R5ZIT6 · R01-003） |
| [r01-stm32-l4-porting-004.md](./r01-stm32-l4-porting-004.md) | 移植/验证 | STM32L4/L4+ | STM32L4/L4+ 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（Nucleo-L476RG · R01-004） |
| [r01-stm32-l4-toolchain-001.md](./r01-stm32-l4-toolchain-001.md) | 工具链命令 | STM32L4/L4+ | STM32L4/L4+ 工具链命令速查表：CubeIDE 无头构建（STM32L432KC · R01-001） |
| [r01-stm32-l4-toolchain-002.md](./r01-stm32-l4-toolchain-002.md) | 工具链命令 | STM32L4/L4+ | STM32L4/L4+ 工具链命令速查表：复位/运行控制（STM32L476RGT6 · R01-002） |
| [r01-stm32-l4-toolchain-003.md](./r01-stm32-l4-toolchain-003.md) | 工具链命令 | STM32L4/L4+ | STM32L4/L4+ 工具链命令速查表：读保护/选项字节（STM32L4R5ZIT6 · R01-003） |
| [r01-stm32-l4-toolchain-004.md](./r01-stm32-l4-toolchain-004.md) | 工具链命令 | STM32L4/L4+ | STM32L4/L4+ 工具链命令速查表：STM32CubeMX 生成（Nucleo-L476RG · R01-004） |
| [r01-stm32-l4-toolchain-005.md](./r01-stm32-l4-toolchain-005.md) | 工具链命令 | STM32L4/L4+ | STM32L4/L4+ 工具链命令速查表：读保护/选项字节（STM32L432KC · R01-005） |
| [r01-stm32-l4-toolchain-006.md](./r01-stm32-l4-toolchain-006.md) | 工具链命令 | STM32L4/L4+ | STM32L4/L4+ 工具链命令速查表：STM32CubeMX 生成（STM32L476RGT6 · R01-006） |
| [r01-stm32-l4-wiring-001.md](./r01-stm32-l4-wiring-001.md) | 模块接线 | STM32L4/L4+ | STM32L4/L4+ 模块接线速查表：WS2812B 灯带（STM32L432KC · R01-001） |
| [r01-stm32-l4-wiring-002.md](./r01-stm32-l4-wiring-002.md) | 模块接线 | STM32L4/L4+ | STM32L4/L4+ 模块接线速查表：继电器模块（STM32L476RGT6 · R01-002） |
| [r01-stm32-l4-wiring-003.md](./r01-stm32-l4-wiring-003.md) | 模块接线 | STM32L4/L4+ | STM32L4/L4+ 模块接线速查表：NRF24L01+（STM32L4R5ZIT6 · R01-003） |
| [r01-stm32-l4-wiring-004.md](./r01-stm32-l4-wiring-004.md) | 模块接线 | STM32L4/L4+ | STM32L4/L4+ 模块接线速查表：GPS NEO-6M（Nucleo-L476RG · R01-004） |
| [r01-stm32-l4-wiring-005.md](./r01-stm32-l4-wiring-005.md) | 模块接线 | STM32L4/L4+ | STM32L4/L4+ 模块接线速查表：I2C OLED SSD1306（STM32L432KC · R01-005） |
| [r01-stm32-l5-api-001.md](./r01-stm32-l5-api-001.md) | API 对照 | STM32L5 | STM32L5 API 对照速查表：DMA 配置（STM32L552ZET6 · R01-001） |
| [r01-stm32-l5-api-002.md](./r01-stm32-l5-api-002.md) | API 对照 | STM32L5 | STM32L5 API 对照速查表：ADC 采样（STM32L562QEI6 · R01-002） |
| [r01-stm32-l5-api-003.md](./r01-stm32-l5-api-003.md) | API 对照 | STM32L5 | STM32L5 API 对照速查表：SPI 收发（Nucleo-L552ZE-Q · R01-003） |
| [r01-stm32-l5-api-004.md](./r01-stm32-l5-api-004.md) | API 对照 | STM32L5 | STM32L5 API 对照速查表：Flash 读写/选项字节（STM32L552CCT6 · R01-004） |
| [r01-stm32-l5-error-001.md](./r01-stm32-l5-error-001.md) | 错误码 | STM32L5 | STM32L5 错误码速查表：region 'FLASH' overflowed by N byt…（STM32L552ZET6 · R01-001） |
| [r01-stm32-l5-error-002.md](./r01-stm32-l5-error-002.md) | 错误码 | STM32L5 | STM32L5 错误码速查表：st-flash: Unknown memory region / …（STM32L562QEI6 · R01-002） |
| [r01-stm32-l5-error-003.md](./r01-stm32-l5-error-003.md) | 错误码 | STM32L5 | STM32L5 错误码速查表：Error: Could not verify ST device!…（Nucleo-L552ZE-Q · R01-003） |
| [r01-stm32-l5-error-004.md](./r01-stm32-l5-error-004.md) | 错误码 | STM32L5 | STM32L5 错误码速查表：独立看门狗 IWDG 反复复位（STM32L552CCT6 · R01-004） |
| [r01-stm32-l5-periph-001.md](./r01-stm32-l5-periph-001.md) | 外设/寄存器 | STM32L5 | STM32L5 外设/寄存器速查表：RTC / 备份域（STM32L552ZET6 · R01-001） |
| [r01-stm32-l5-periph-002.md](./r01-stm32-l5-periph-002.md) | 外设/寄存器 | STM32L5 | STM32L5 外设/寄存器速查表：RCC 时钟控制（STM32L562QEI6 · R01-002） |
| [r01-stm32-l5-periph-003.md](./r01-stm32-l5-periph-003.md) | 外设/寄存器 | STM32L5 | STM32L5 外设/寄存器速查表：SYSCFG / AFIO / 封装（Nucleo-L552ZE-Q · R01-003） |
| [r01-stm32-l5-periph-004.md](./r01-stm32-l5-periph-004.md) | 外设/寄存器 | STM32L5 | STM32L5 外设/寄存器速查表：TIM（通用/高级）（STM32L552CCT6 · R01-004） |
| [r01-stm32-l5-periph-005.md](./r01-stm32-l5-periph-005.md) | 外设/寄存器 | STM32L5 | STM32L5 外设/寄存器速查表：SPI（STM32L552ZET6 · R01-005） |
| [r01-stm32-l5-periph-006.md](./r01-stm32-l5-periph-006.md) | 外设/寄存器 | STM32L5 | STM32L5 外设/寄存器速查表：GPIO（STM32L562QEI6 · R01-006） |
| [r01-stm32-l5-pinout-001.md](./r01-stm32-l5-pinout-001.md) | 引脚映射 | STM32L5 | STM32L5 引脚映射速查表：PA6（STM32L552ZET6 · R01-001） |
| [r01-stm32-l5-pinout-002.md](./r01-stm32-l5-pinout-002.md) | 引脚映射 | STM32L5 | STM32L5 引脚映射速查表：PB1（STM32L562QEI6 · R01-002） |
| [r01-stm32-l5-pinout-003.md](./r01-stm32-l5-pinout-003.md) | 引脚映射 | STM32L5 | STM32L5 引脚映射速查表：PB12–PB15（Nucleo-L552ZE-Q · R01-003） |
| [r01-stm32-l5-pinout-004.md](./r01-stm32-l5-pinout-004.md) | 引脚映射 | STM32L5 | STM32L5 引脚映射速查表：下载与调试接口（STM32L5）（STM32L552CCT6 · R01-004） |
| [r01-stm32-l5-pinout-005.md](./r01-stm32-l5-pinout-005.md) | 引脚映射 | STM32L5 | STM32L5 引脚映射速查表：电源与去耦（STM32L5）（STM32L552ZET6 · R01-005） |
| [r01-stm32-l5-pinout-006.md](./r01-stm32-l5-pinout-006.md) | 引脚映射 | STM32L5 | STM32L5 引脚映射速查表：PA3（STM32L562QEI6 · R01-006） |
| [r01-stm32-l5-porting-001.md](./r01-stm32-l5-porting-001.md) | 移植/验证 | STM32L5 | STM32L5 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32L552ZET6 · R01-001） |
| [r01-stm32-l5-porting-002.md](./r01-stm32-l5-porting-002.md) | 移植/验证 | STM32L5 | STM32L5 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32L562QEI6 · R01-002） |
| [r01-stm32-l5-porting-003.md](./r01-stm32-l5-porting-003.md) | 移植/验证 | STM32L5 | STM32L5 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（Nucleo-L552ZE-Q · R01-003） |
| [r01-stm32-l5-toolchain-001.md](./r01-stm32-l5-toolchain-001.md) | 工具链命令 | STM32L5 | STM32L5 工具链命令速查表：GDB 调试（STM32L552ZET6 · R01-001） |
| [r01-stm32-l5-toolchain-002.md](./r01-stm32-l5-toolchain-002.md) | 工具链命令 | STM32L5 | STM32L5 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32L562QEI6 · R01-002） |
| [r01-stm32-l5-toolchain-003.md](./r01-stm32-l5-toolchain-003.md) | 工具链命令 | STM32L5 | STM32L5 工具链命令速查表：读保护/选项字节（Nucleo-L552ZE-Q · R01-003） |
| [r01-stm32-l5-toolchain-004.md](./r01-stm32-l5-toolchain-004.md) | 工具链命令 | STM32L5 | STM32L5 工具链命令速查表：OpenOCD 烧录（STM32L552CCT6 · R01-004） |
| [r01-stm32-l5-wiring-001.md](./r01-stm32-l5-wiring-001.md) | 模块接线 | STM32L5 | STM32L5 模块接线速查表：有源蜂鸣器/LED（STM32L552ZET6 · R01-001） |
| [r01-stm32-l5-wiring-002.md](./r01-stm32-l5-wiring-002.md) | 模块接线 | STM32L5 | STM32L5 模块接线速查表：继电器模块（STM32L562QEI6 · R01-002） |
| [r01-stm32-l5-wiring-003.md](./r01-stm32-l5-wiring-003.md) | 模块接线 | STM32L5 | STM32L5 模块接线速查表：L298N / TB6612 电机驱动（Nucleo-L552ZE-Q · R01-003） |
| [r01-stm32-mp1-api-001.md](./r01-stm32-mp1-api-001.md) | API 对照 | STM32MP1 | STM32MP1 API 对照速查表：USB CDC/设备（STM32MP157DAA1 · R01-001） |
| [r01-stm32-mp1-api-002.md](./r01-stm32-mp1-api-002.md) | API 对照 | STM32MP1 | STM32MP1 API 对照速查表：GPIO 初始化/输出（STM32MP135F-DK · R01-002） |
| [r01-stm32-mp1-api-003.md](./r01-stm32-mp1-api-003.md) | API 对照 | STM32MP1 | STM32MP1 API 对照速查表：IWDG 看门狗（STM32MP157C-DK2 · R01-003） |
| [r01-stm32-mp1-error-001.md](./r01-stm32-mp1-error-001.md) | 错误码 | STM32MP1 | STM32MP1 错误码速查表：STM32 HAL_Delay 卡死 / SysTick 不工作（STM32MP157DAA1 · R01-001） |
| [r01-stm32-mp1-error-002.md](./r01-stm32-mp1-error-002.md) | 错误码 | STM32MP1 | STM32MP1 错误码速查表：HAL_I2C_Master_Transmit() returns …（STM32MP135F-DK · R01-002） |
| [r01-stm32-mp1-error-003.md](./r01-stm32-mp1-error-003.md) | 错误码 | STM32MP1 | STM32MP1 错误码速查表：ADC 读数跳动/始终为 0 或满量程（STM32MP157C-DK2 · R01-003） |
| [r01-stm32-mp1-periph-001.md](./r01-stm32-mp1-periph-001.md) | 外设/寄存器 | STM32MP1 | STM32MP1 外设/寄存器速查表：PWR 低功耗（STM32MP157DAA1 · R01-001） |
| [r01-stm32-mp1-periph-002.md](./r01-stm32-mp1-periph-002.md) | 外设/寄存器 | STM32MP1 | STM32MP1 外设/寄存器速查表：ADC（STM32MP135F-DK · R01-002） |
| [r01-stm32-mp1-periph-003.md](./r01-stm32-mp1-periph-003.md) | 外设/寄存器 | STM32MP1 | STM32MP1 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32MP157C-DK2 · R01-003） |
| [r01-stm32-mp1-periph-004.md](./r01-stm32-mp1-periph-004.md) | 外设/寄存器 | STM32MP1 | STM32MP1 外设/寄存器速查表：DMA / DMAMUX（STM32MP157F-DK2 · R01-004） |
| [r01-stm32-mp1-periph-005.md](./r01-stm32-mp1-periph-005.md) | 外设/寄存器 | STM32MP1 | STM32MP1 外设/寄存器速查表：USB（STM32MP157DAA1 · R01-005） |
| [r01-stm32-mp1-pinout-001.md](./r01-stm32-mp1-pinout-001.md) | 引脚映射 | STM32MP1 | STM32MP1 引脚映射速查表：PC13（STM32MP157DAA1 · R01-001） |
| [r01-stm32-mp1-pinout-002.md](./r01-stm32-mp1-pinout-002.md) | 引脚映射 | STM32MP1 | STM32MP1 引脚映射速查表：PB1（STM32MP135F-DK · R01-002） |
| [r01-stm32-mp1-pinout-003.md](./r01-stm32-mp1-pinout-003.md) | 引脚映射 | STM32MP1 | STM32MP1 引脚映射速查表：PA2（STM32MP157C-DK2 · R01-003） |
| [r01-stm32-mp1-pinout-004.md](./r01-stm32-mp1-pinout-004.md) | 引脚映射 | STM32MP1 | STM32MP1 引脚映射速查表：PA13（STM32MP157F-DK2 · R01-004） |
| [r01-stm32-mp1-pinout-005.md](./r01-stm32-mp1-pinout-005.md) | 引脚映射 | STM32MP1 | STM32MP1 引脚映射速查表：串口/总线默认引脚（STM32MP1）（STM32MP157DAA1 · R01-005） |
| [r01-stm32-mp1-porting-001.md](./r01-stm32-mp1-porting-001.md) | 移植/验证 | STM32MP1 | STM32MP1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32MP157DAA1 · R01-001） |
| [r01-stm32-mp1-porting-002.md](./r01-stm32-mp1-porting-002.md) | 移植/验证 | STM32MP1 | STM32MP1 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32MP135F-DK · R01-002） |
| [r01-stm32-mp1-toolchain-001.md](./r01-stm32-mp1-toolchain-001.md) | 工具链命令 | STM32MP1 | STM32MP1 工具链命令速查表：CMake 配置构建（STM32MP157DAA1 · R01-001） |
| [r01-stm32-mp1-toolchain-002.md](./r01-stm32-mp1-toolchain-002.md) | 工具链命令 | STM32MP1 | STM32MP1 工具链命令速查表：查看尺寸/段（STM32MP135F-DK · R01-002） |
| [r01-stm32-mp1-toolchain-003.md](./r01-stm32-mp1-toolchain-003.md) | 工具链命令 | STM32MP1 | STM32MP1 工具链命令速查表：CubeIDE 无头构建（STM32MP157C-DK2 · R01-003） |
| [r01-stm32-mp1-toolchain-004.md](./r01-stm32-mp1-toolchain-004.md) | 工具链命令 | STM32MP1 | STM32MP1 工具链命令速查表：擦除整片（STM32MP157F-DK2 · R01-004） |
| [r01-stm32-mp1-wiring-001.md](./r01-stm32-mp1-wiring-001.md) | 模块接线 | STM32MP1 | STM32MP1 模块接线速查表：HC-SR04（STM32MP157DAA1 · R01-001） |
| [r01-stm32-mp1-wiring-002.md](./r01-stm32-mp1-wiring-002.md) | 模块接线 | STM32MP1 | STM32MP1 模块接线速查表：SX1278 LoRa（STM32MP135F-DK · R01-002） |
| [r01-stm32-mp1-wiring-003.md](./r01-stm32-mp1-wiring-003.md) | 模块接线 | STM32MP1 | STM32MP1 模块接线速查表：SX1278 LoRa（STM32MP157C-DK2 · R01-003） |
| [r01-stm32-u0-u5-api-001.md](./r01-stm32-u0-u5-api-001.md) | API 对照 | STM32U0/U5 | STM32U0/U5 API 对照速查表：STM32duino/Arduino 兼容（STM32U031C8T6 · R01-001） |
| [r01-stm32-u0-u5-api-002.md](./r01-stm32-u0-u5-api-002.md) | API 对照 | STM32U0/U5 | STM32U0/U5 API 对照速查表：ADC 采样（STM32U083RCT6 · R01-002） |
| [r01-stm32-u0-u5-api-003.md](./r01-stm32-u0-u5-api-003.md) | API 对照 | STM32U0/U5 | STM32U0/U5 API 对照速查表：PWM 输出（STM32U575ZIT6 · R01-003） |
| [r01-stm32-u0-u5-api-004.md](./r01-stm32-u0-u5-api-004.md) | API 对照 | STM32U0/U5 | STM32U0/U5 API 对照速查表：定时器中断/延时（STM32U599NJH6 · R01-004） |
| [r01-stm32-u0-u5-api-005.md](./r01-stm32-u0-u5-api-005.md) | API 对照 | STM32U0/U5 | STM32U0/U5 API 对照速查表：USB CDC/设备（STM32U031C8T6 · R01-005） |
| [r01-stm32-u0-u5-error-001.md](./r01-stm32-u0-u5-error-001.md) | 错误码 | STM32U0/U5 | STM32U0/U5 错误码速查表：PWM 无输出 / 占空比不对（STM32U031C8T6 · R01-001） |
| [r01-stm32-u0-u5-error-002.md](./r01-stm32-u0-u5-error-002.md) | 错误码 | STM32U0/U5 | STM32U0/U5 错误码速查表：Error: Could not verify ST device!…（STM32U083RCT6 · R01-002） |
| [r01-stm32-u0-u5-error-003.md](./r01-stm32-u0-u5-error-003.md) | 错误码 | STM32U0/U5 | STM32U0/U5 错误码速查表：PWM 无输出 / 占空比不对（STM32U575ZIT6 · R01-003） |
| [r01-stm32-u0-u5-error-004.md](./r01-stm32-u0-u5-error-004.md) | 错误码 | STM32U0/U5 | STM32U0/U5 错误码速查表：Error: Flash Download failed - Tar…（STM32U599NJH6 · R01-004） |
| [r01-stm32-u0-u5-periph-001.md](./r01-stm32-u0-u5-periph-001.md) | 外设/寄存器 | STM32U0/U5 | STM32U0/U5 外设/寄存器速查表：SPI（STM32U031C8T6 · R01-001） |
| [r01-stm32-u0-u5-periph-002.md](./r01-stm32-u0-u5-periph-002.md) | 外设/寄存器 | STM32U0/U5 | STM32U0/U5 外设/寄存器速查表：RCC 时钟控制（STM32U083RCT6 · R01-002） |
| [r01-stm32-u0-u5-periph-003.md](./r01-stm32-u0-u5-periph-003.md) | 外设/寄存器 | STM32U0/U5 | STM32U0/U5 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32U575ZIT6 · R01-003） |
| [r01-stm32-u0-u5-periph-004.md](./r01-stm32-u0-u5-periph-004.md) | 外设/寄存器 | STM32U0/U5 | STM32U0/U5 外设/寄存器速查表：GPIO 复用与电气（STM32U599NJH6 · R01-004） |
| [r01-stm32-u0-u5-periph-005.md](./r01-stm32-u0-u5-periph-005.md) | 外设/寄存器 | STM32U0/U5 | STM32U0/U5 外设/寄存器速查表：DAC（按型号）（STM32U031C8T6 · R01-005） |
| [r01-stm32-u0-u5-periph-006.md](./r01-stm32-u0-u5-periph-006.md) | 外设/寄存器 | STM32U0/U5 | STM32U0/U5 外设/寄存器速查表：RTC / 备份域（STM32U083RCT6 · R01-006） |
| [r01-stm32-u0-u5-periph-007.md](./r01-stm32-u0-u5-periph-007.md) | 外设/寄存器 | STM32U0/U5 | STM32U0/U5 外设/寄存器速查表：IWDG / WWDG（STM32U575ZIT6 · R01-007） |
| [r01-stm32-u0-u5-pinout-001.md](./r01-stm32-u0-u5-pinout-001.md) | 引脚映射 | STM32U0/U5 | STM32U0/U5 引脚映射速查表：PA8（STM32U031C8T6 · R01-001） |
| [r01-stm32-u0-u5-pinout-002.md](./r01-stm32-u0-u5-pinout-002.md) | 引脚映射 | STM32U0/U5 | STM32U0/U5 引脚映射速查表：PA5（STM32U083RCT6 · R01-002） |
| [r01-stm32-u0-u5-pinout-003.md](./r01-stm32-u0-u5-pinout-003.md) | 引脚映射 | STM32U0/U5 | STM32U0/U5 引脚映射速查表：PA1（STM32U575ZIT6 · R01-003） |
| [r01-stm32-u0-u5-pinout-004.md](./r01-stm32-u0-u5-pinout-004.md) | 引脚映射 | STM32U0/U5 | STM32U0/U5 引脚映射速查表：Flash/PSRAM/存储占用（STM32U0/U5）（STM32U599NJH6 · R01-004） |
| [r01-stm32-u0-u5-pinout-005.md](./r01-stm32-u0-u5-pinout-005.md) | 引脚映射 | STM32U0/U5 | STM32U0/U5 引脚映射速查表：串口/总线默认引脚（STM32U0/U5）（STM32U031C8T6 · R01-005） |
| [r01-stm32-u0-u5-pinout-006.md](./r01-stm32-u0-u5-pinout-006.md) | 引脚映射 | STM32U0/U5 | STM32U0/U5 引脚映射速查表：ADC/模拟输入（STM32U0/U5）（STM32U083RCT6 · R01-006） |
| [r01-stm32-u0-u5-pinout-007.md](./r01-stm32-u0-u5-pinout-007.md) | 引脚映射 | STM32U0/U5 | STM32U0/U5 引脚映射速查表：PA9（STM32U575ZIT6 · R01-007） |
| [r01-stm32-u0-u5-porting-001.md](./r01-stm32-u0-u5-porting-001.md) | 移植/验证 | STM32U0/U5 | STM32U0/U5 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：GPIO 与引脚映射（STM32U031C8T6 · R01-001） |
| [r01-stm32-u0-u5-porting-002.md](./r01-stm32-u0-u5-porting-002.md) | 移植/验证 | STM32U0/U5 | STM32U0/U5 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32U083RCT6 · R01-002） |
| [r01-stm32-u0-u5-porting-003.md](./r01-stm32-u0-u5-porting-003.md) | 移植/验证 | STM32U0/U5 | STM32U0/U5 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：UART/I2C/SPI 外设（STM32U575ZIT6 · R01-003） |
| [r01-stm32-u0-u5-toolchain-001.md](./r01-stm32-u0-u5-toolchain-001.md) | 工具链命令 | STM32U0/U5 | STM32U0/U5 工具链命令速查表：probe-rs 烧录（STM32U031C8T6 · R01-001） |
| [r01-stm32-u0-u5-toolchain-002.md](./r01-stm32-u0-u5-toolchain-002.md) | 工具链命令 | STM32U0/U5 | STM32U0/U5 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32U083RCT6 · R01-002） |
| [r01-stm32-u0-u5-toolchain-003.md](./r01-stm32-u0-u5-toolchain-003.md) | 工具链命令 | STM32U0/U5 | STM32U0/U5 工具链命令速查表：CMake 配置构建（STM32U575ZIT6 · R01-003） |
| [r01-stm32-u0-u5-toolchain-004.md](./r01-stm32-u0-u5-toolchain-004.md) | 工具链命令 | STM32U0/U5 | STM32U0/U5 工具链命令速查表：生成 bin/hex（STM32U599NJH6 · R01-004） |
| [r01-stm32-u0-u5-toolchain-005.md](./r01-stm32-u0-u5-toolchain-005.md) | 工具链命令 | STM32U0/U5 | STM32U0/U5 工具链命令速查表：probe-rs 烧录（STM32U031C8T6 · R01-005） |
| [r01-stm32-u0-u5-wiring-001.md](./r01-stm32-u0-u5-wiring-001.md) | 模块接线 | STM32U0/U5 | STM32U0/U5 模块接线速查表：HC-SR04（STM32U031C8T6 · R01-001） |
| [r01-stm32-u0-u5-wiring-002.md](./r01-stm32-u0-u5-wiring-002.md) | 模块接线 | STM32U0/U5 | STM32U0/U5 模块接线速查表：SN65HVD230 CAN（STM32U083RCT6 · R01-002） |
| [r01-stm32-u0-u5-wiring-003.md](./r01-stm32-u0-u5-wiring-003.md) | 模块接线 | STM32U0/U5 | STM32U0/U5 模块接线速查表：MAX485 RS485（STM32U575ZIT6 · R01-003） |
| [r01-stm32-u0-u5-wiring-004.md](./r01-stm32-u0-u5-wiring-004.md) | 模块接线 | STM32U0/U5 | STM32U0/U5 模块接线速查表：WS2812B 灯带（STM32U599NJH6 · R01-004） |
| [r01-stm32-wb-wl-api-001.md](./r01-stm32-wb-wl-api-001.md) | API 对照 | STM32WB/WL | STM32WB/WL API 对照速查表：GPIO 读取/上下拉（STM32WB55CGU6 · R01-001） |
| [r01-stm32-wb-wl-api-002.md](./r01-stm32-wb-wl-api-002.md) | API 对照 | STM32WB/WL | STM32WB/WL API 对照速查表：RTC 时间/闹钟（STM32WB5MMG · R01-002） |
| [r01-stm32-wb-wl-api-003.md](./r01-stm32-wb-wl-api-003.md) | API 对照 | STM32WB/WL | STM32WB/WL API 对照速查表：外部中断（STM32WL55JCI6 · R01-003） |
| [r01-stm32-wb-wl-api-004.md](./r01-stm32-wb-wl-api-004.md) | API 对照 | STM32WB/WL | STM32WB/WL API 对照速查表：PWM 输出（STM32WLE5CCU6 · R01-004） |
| [r01-stm32-wb-wl-error-001.md](./r01-stm32-wb-wl-error-001.md) | 错误码 | STM32WB/WL | STM32WB/WL 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32WB55CGU6 · R01-001） |
| [r01-stm32-wb-wl-error-002.md](./r01-stm32-wb-wl-error-002.md) | 错误码 | STM32WB/WL | STM32WB/WL 错误码速查表：Error[Pe020]: identifier ... is un…（STM32WB5MMG · R01-002） |
| [r01-stm32-wb-wl-error-003.md](./r01-stm32-wb-wl-error-003.md) | 错误码 | STM32WB/WL | STM32WB/WL 错误码速查表：No ST-LINK detected / ST-LINK conn…（STM32WL55JCI6 · R01-003） |
| [r01-stm32-wb-wl-error-004.md](./r01-stm32-wb-wl-error-004.md) | 错误码 | STM32WB/WL | STM32WB/WL 错误码速查表：undefined reference to HAL_GPIO_In…（STM32WLE5CCU6 · R01-004） |
| [r01-stm32-wb-wl-periph-001.md](./r01-stm32-wb-wl-periph-001.md) | 外设/寄存器 | STM32WB/WL | STM32WB/WL 外设/寄存器速查表：GPIO 复用与电气（STM32WB55CGU6 · R01-001） |
| [r01-stm32-wb-wl-periph-002.md](./r01-stm32-wb-wl-periph-002.md) | 外设/寄存器 | STM32WB/WL | STM32WB/WL 外设/寄存器速查表：系列专属外设/特性（STM32WB5MMG · R01-002） |
| [r01-stm32-wb-wl-periph-003.md](./r01-stm32-wb-wl-periph-003.md) | 外设/寄存器 | STM32WB/WL | STM32WB/WL 外设/寄存器速查表：USB（STM32WL55JCI6 · R01-003） |
| [r01-stm32-wb-wl-periph-004.md](./r01-stm32-wb-wl-periph-004.md) | 外设/寄存器 | STM32WB/WL | STM32WB/WL 外设/寄存器速查表：Flash 与启动（STM32WLE5CCU6 · R01-004） |
| [r01-stm32-wb-wl-periph-005.md](./r01-stm32-wb-wl-periph-005.md) | 外设/寄存器 | STM32WB/WL | STM32WB/WL 外设/寄存器速查表：USB（STM32WB55CGU6 · R01-005） |
| [r01-stm32-wb-wl-periph-006.md](./r01-stm32-wb-wl-periph-006.md) | 外设/寄存器 | STM32WB/WL | STM32WB/WL 外设/寄存器速查表：DMA / DMAMUX（STM32WB5MMG · R01-006） |
| [r01-stm32-wb-wl-periph-007.md](./r01-stm32-wb-wl-periph-007.md) | 外设/寄存器 | STM32WB/WL | STM32WB/WL 外设/寄存器速查表：DAC（按型号）（STM32WL55JCI6 · R01-007） |
| [r01-stm32-wb-wl-pinout-001.md](./r01-stm32-wb-wl-pinout-001.md) | 引脚映射 | STM32WB/WL | STM32WB/WL 引脚映射速查表：BOOT0 / NRST（STM32WB55CGU6 · R01-001） |
| [r01-stm32-wb-wl-pinout-002.md](./r01-stm32-wb-wl-pinout-002.md) | 引脚映射 | STM32WB/WL | STM32WB/WL 引脚映射速查表：ADC/模拟输入（STM32WB/WL）（STM32WB5MMG · R01-002） |
| [r01-stm32-wb-wl-pinout-003.md](./r01-stm32-wb-wl-pinout-003.md) | 引脚映射 | STM32WB/WL | STM32WB/WL 引脚映射速查表：PB12–PB15（STM32WL55JCI6 · R01-003） |
| [r01-stm32-wb-wl-pinout-004.md](./r01-stm32-wb-wl-pinout-004.md) | 引脚映射 | STM32WB/WL | STM32WB/WL 引脚映射速查表：PA12（STM32WLE5CCU6 · R01-004） |
| [r01-stm32-wb-wl-pinout-005.md](./r01-stm32-wb-wl-pinout-005.md) | 引脚映射 | STM32WB/WL | STM32WB/WL 引脚映射速查表：下载与调试接口（STM32WB/WL）（STM32WB55CGU6 · R01-005） |
| [r01-stm32-wb-wl-pinout-006.md](./r01-stm32-wb-wl-pinout-006.md) | 引脚映射 | STM32WB/WL | STM32WB/WL 引脚映射速查表：PB1（STM32WB5MMG · R01-006） |
| [r01-stm32-wb-wl-pinout-007.md](./r01-stm32-wb-wl-pinout-007.md) | 引脚映射 | STM32WB/WL | STM32WB/WL 引脚映射速查表：低功耗/唤醒（STM32WB/WL）（STM32WL55JCI6 · R01-007） |
| [r01-stm32-wb-wl-porting-001.md](./r01-stm32-wb-wl-porting-001.md) | 移植/验证 | STM32WB/WL | STM32WB/WL 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32WB55CGU6 · R01-001） |
| [r01-stm32-wb-wl-porting-002.md](./r01-stm32-wb-wl-porting-002.md) | 移植/验证 | STM32WB/WL | STM32WB/WL 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32WB5MMG · R01-002） |
| [r01-stm32-wb-wl-porting-003.md](./r01-stm32-wb-wl-porting-003.md) | 移植/验证 | STM32WB/WL | STM32WB/WL 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32WL55JCI6 · R01-003） |
| [r01-stm32-wb-wl-toolchain-001.md](./r01-stm32-wb-wl-toolchain-001.md) | 工具链命令 | STM32WB/WL | STM32WB/WL 工具链命令速查表：st-info 探测（STM32WB55CGU6 · R01-001） |
| [r01-stm32-wb-wl-toolchain-002.md](./r01-stm32-wb-wl-toolchain-002.md) | 工具链命令 | STM32WB/WL | STM32WB/WL 工具链命令速查表：STM32CubeProgrammer CLI（STM32WB5MMG · R01-002） |
| [r01-stm32-wb-wl-toolchain-003.md](./r01-stm32-wb-wl-toolchain-003.md) | 工具链命令 | STM32WB/WL | STM32WB/WL 工具链命令速查表：擦除整片（STM32WL55JCI6 · R01-003） |
| [r01-stm32-wb-wl-toolchain-004.md](./r01-stm32-wb-wl-toolchain-004.md) | 工具链命令 | STM32WB/WL | STM32WB/WL 工具链命令速查表：STM32CubeMX 生成（STM32WLE5CCU6 · R01-004） |
| [r01-stm32-wb-wl-toolchain-005.md](./r01-stm32-wb-wl-toolchain-005.md) | 工具链命令 | STM32WB/WL | STM32WB/WL 工具链命令速查表：工具链版本（STM32WB55CGU6 · R01-005） |
| [r01-stm32-wb-wl-toolchain-006.md](./r01-stm32-wb-wl-toolchain-006.md) | 工具链命令 | STM32WB/WL | STM32WB/WL 工具链命令速查表：GDB 调试（STM32WB5MMG · R01-006） |
| [r01-stm32-wb-wl-wiring-001.md](./r01-stm32-wb-wl-wiring-001.md) | 模块接线 | STM32WB/WL | STM32WB/WL 模块接线速查表：INA219 / ADS1115（STM32WB55CGU6 · R01-001） |
| [r01-stm32-wb-wl-wiring-002.md](./r01-stm32-wb-wl-wiring-002.md) | 模块接线 | STM32WB/WL | STM32WB/WL 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32WB5MMG · R01-002） |
| [r01-stm32-wb-wl-wiring-003.md](./r01-stm32-wb-wl-wiring-003.md) | 模块接线 | STM32WB/WL | STM32WB/WL 模块接线速查表：WS2812B 灯带（STM32WL55JCI6 · R01-003） |
| [r01-stm32-wb-wl-wiring-004.md](./r01-stm32-wb-wl-wiring-004.md) | 模块接线 | STM32WB/WL | STM32WB/WL 模块接线速查表：BME280/BMP280（STM32WLE5CCU6 · R01-004） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 700 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 18 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| stm32-f0 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f1 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 6、API 对照 7、移植/验证 4 |
| stm32-f2 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-f3 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f4 | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 8、移植/验证 5 |
| stm32-f7 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-g0 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |
| stm32-g4 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 7、API 对照 6、移植/验证 4 |
| stm32-h5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-h7 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 6、工具链命令 8、错误码 7、API 对照 7、移植/验证 5 |
| stm32-l0 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-l1 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-l4 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-l5 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-u0-u5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-wb-wl | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 6、错误码 4、API 对照 4、移植/验证 3 |
| stm32-mp1 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 4、错误码 3、API 对照 3、移植/验证 2 |
| stm32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 4、工具链命令 4、错误码 4、API 对照 4、移植/验证 2 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-stm32-cross-pinout-001.md](./r02-stm32-cross-pinout-001.md) | 引脚映射 | stm32-cross | GPIO 输入输出与上下拉 | STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（STM32F1 ↔ STM32F4 · R02-001） |
| [r02-stm32-cross-pinout-002.md](./r02-stm32-cross-pinout-002.md) | 引脚映射 | stm32-cross | 中断引脚与边沿触发映射 | STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：中断引脚与边沿触发映射（STM32F1 ↔ STM32G4 · R02-002） |
| [r02-stm32-cross-pinout-003.md](./r02-stm32-cross-pinout-003.md) | 引脚映射 | stm32-cross | 定时器通道与 PWM 输出引脚 | STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F1 ↔ STM32H7 · R02-003） |
| [r02-stm32-cross-pinout-004.md](./r02-stm32-cross-pinout-004.md) | 引脚映射 | stm32-cross | GPIO 复用 AF 与调试引脚 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32F1 ↔ STM32L4/L4+ · R02-004） |
| [r02-stm32-cross-pinout-005.md](./r02-stm32-cross-pinout-005.md) | 引脚映射 | stm32-cross | 低功耗唤醒引脚 | STM32 跨系列｜STM32F1 ↔ STM32G0 引脚映射速查表：低功耗唤醒引脚（STM32F1 ↔ STM32G0 · R02-005） |
| [r02-stm32-cross-pinout-006.md](./r02-stm32-cross-pinout-006.md) | 引脚映射 | stm32-cross | 启动/Strapping 与复位引脚 | STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：启动/Strapping 与复位引脚（STM32F4 ↔ STM32G4 · R02-006） |
| [r02-stm32-cross-periph-001.md](./r02-stm32-cross-periph-001.md) | 外设/寄存器 | stm32-cross | TIMx PWM 通道 CCMR/CCR/CCER | STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F1 ↔ STM32H7 · R02-001） |
| [r02-stm32-cross-periph-002.md](./r02-stm32-cross-periph-002.md) | 外设/寄存器 | stm32-cross | 高级定时器死区与刹车 BDTR | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F1 ↔ STM32L4/L4+ · R02-002） |
| [r02-stm32-cross-periph-003.md](./r02-stm32-cross-periph-003.md) | 外设/寄存器 | stm32-cross | 低功耗模式与唤醒寄存器 | STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F1 ↔ STM32G0 · R02-003） |
| [r02-stm32-cross-periph-004.md](./r02-stm32-cross-periph-004.md) | 外设/寄存器 | stm32-cross | IWDG/WWDG 看门狗寄存器 | STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32F4 ↔ STM32G4 · R02-004） |
| [r02-stm32-cross-periph-005.md](./r02-stm32-cross-periph-005.md) | 外设/寄存器 | stm32-cross | 外设时钟使能与复位 | STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：外设时钟使能与复位（STM32F4 ↔ STM32H7 · R02-005） |
| [r02-stm32-cross-periph-006.md](./r02-stm32-cross-periph-006.md) | 外设/寄存器 | stm32-cross | 引脚复用 AFR 寄存器 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F4 ↔ STM32L4/L4+ · R02-006） |
| [r02-stm32-cross-wiring-001.md](./r02-stm32-cross-wiring-001.md) | 模块接线 | stm32-cross | 光敏/LDR 与 ADC 分压 | STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F1 ↔ STM32G0 · R02-001） |
| [r02-stm32-cross-wiring-002.md](./r02-stm32-cross-wiring-002.md) | 模块接线 | stm32-cross | 1-Wire DS18B20 温度传感器 | STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F4 ↔ STM32G4 · R02-002） |
| [r02-stm32-cross-wiring-003.md](./r02-stm32-cross-wiring-003.md) | 模块接线 | stm32-cross | 电机驱动 A4988/TB6612 | STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：电机驱动 A4988/TB6612（STM32F4 ↔ STM32H7 · R02-003） |
| [r02-stm32-cross-wiring-004.md](./r02-stm32-cross-wiring-004.md) | 模块接线 | stm32-cross | 旋转编码器 + 定时器正交解码 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：旋转编码器 + 定时器正交解码（STM32F4 ↔ STM32L4/L4+ · R02-004） |
| [r02-stm32-cross-toolchain-001.md](./r02-stm32-cross-toolchain-001.md) | 工具链命令 | stm32-cross | CMake/Kconfig 配置 | STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：CMake/Kconfig 配置（STM32F4 ↔ STM32H7 · R02-001） |
| [r02-stm32-cross-toolchain-002.md](./r02-stm32-cross-toolchain-002.md) | 工具链命令 | stm32-cross | OpenOCD/GDB 脚本 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：OpenOCD/GDB 脚本（STM32F4 ↔ STM32L4/L4+ · R02-002） |
| [r02-stm32-cross-toolchain-003.md](./r02-stm32-cross-toolchain-003.md) | 工具链命令 | stm32-cross | USB/串口设备权限排查 | STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：USB/串口设备权限排查（STM32F4 ↔ STM32G0 · R02-003） |
| [r02-stm32-cross-toolchain-004.md](./r02-stm32-cross-toolchain-004.md) | 工具链命令 | stm32-cross | 批量编译与复现构建 | STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：批量编译与复现构建（STM32G4 ↔ STM32H7 · R02-004） |
| [r02-stm32-cross-error-001.md](./r02-stm32-cross-error-001.md) | 错误码 | stm32-cross | HardFault/崩溃与栈溢出 | STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：HardFault/崩溃与栈溢出（STM32F4 ↔ STM32G0 · R02-001） |
| [r02-stm32-cross-error-002.md](./r02-stm32-cross-error-002.md) | 错误码 | stm32-cross | GPIO 输出无效/引脚占用 | STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：GPIO 输出无效/引脚占用（STM32G4 ↔ STM32H7 · R02-002） |
| [r02-stm32-cross-error-003.md](./r02-stm32-cross-error-003.md) | 错误码 | stm32-cross | 中断不进与中断风暴 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：中断不进与中断风暴（STM32G4 ↔ STM32L4/L4+ · R02-003） |
| [r02-stm32-cross-error-004.md](./r02-stm32-cross-error-004.md) | 错误码 | stm32-cross | 定时器/PWM 无输出 | STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：定时器/PWM 无输出（STM32G4 ↔ STM32G0 · R02-004） |
| [r02-stm32-cross-api-001.md](./r02-stm32-cross-api-001.md) | API 对照 | stm32-cross | 低功耗进入与唤醒 API | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：低功耗进入与唤醒 API（STM32G4 ↔ STM32L4/L4+ · R02-001） |
| [r02-stm32-cross-api-002.md](./r02-stm32-cross-api-002.md) | API 对照 | stm32-cross | 看门狗 API | STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：看门狗 API（STM32G4 ↔ STM32G0 · R02-002） |
| [r02-stm32-cross-api-003.md](./r02-stm32-cross-api-003.md) | API 对照 | stm32-cross | RTC/低功耗定时 API | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：RTC/低功耗定时 API（STM32H7 ↔ STM32L4/L4+ · R02-003） |
| [r02-stm32-cross-api-004.md](./r02-stm32-cross-api-004.md) | API 对照 | stm32-cross | 外设时钟配置 API | STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：外设时钟配置 API（STM32H7 ↔ STM32G0 · R02-004） |
| [r02-stm32-cross-porting-001.md](./r02-stm32-cross-porting-001.md) | 移植/验证 | stm32-cross | 引脚复用与启动约束迁移 | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——引脚复用与启动约束迁移（STM32H7 ↔ STM32L4/L4+ · R02-001） |
| [r02-stm32-cross-porting-002.md](./r02-stm32-cross-porting-002.md) | 移植/验证 | stm32-cross | RTOS/SDK 适配迁移 | STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——RTOS/SDK 适配迁移（STM32H7 ↔ STM32G0 · R02-002） |
| [r02-stm32-f0-pinout-001.md](./r02-stm32-f0-pinout-001.md) | 引脚映射 | stm32-f0 | GPIO 输入输出与上下拉 | STM32F0 引脚映射速查表：GPIO 输入输出与上下拉（STM32F030F4P6 · R02-001） |
| [r02-stm32-f0-pinout-002.md](./r02-stm32-f0-pinout-002.md) | 引脚映射 | stm32-f0 | 中断引脚与边沿触发映射 | STM32F0 引脚映射速查表：中断引脚与边沿触发映射（STM32F030C8T6 · R02-002） |
| [r02-stm32-f0-pinout-003.md](./r02-stm32-f0-pinout-003.md) | 引脚映射 | stm32-f0 | 定时器通道与 PWM 输出引脚 | STM32F0 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F072CBT6 · R02-003） |
| [r02-stm32-f0-pinout-004.md](./r02-stm32-f0-pinout-004.md) | 引脚映射 | stm32-f0 | GPIO 复用 AF 与调试引脚 | STM32F0 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-F030R8 · R02-004） |
| [r02-stm32-f0-pinout-005.md](./r02-stm32-f0-pinout-005.md) | 引脚映射 | stm32-f0 | 低功耗唤醒引脚 | STM32F0 引脚映射速查表：低功耗唤醒引脚（STM32F070F6P6 · R02-005） |
| [r02-stm32-f0-pinout-006.md](./r02-stm32-f0-pinout-006.md) | 引脚映射 | stm32-f0 | 启动/Strapping 与复位引脚 | STM32F0 引脚映射速查表：启动/Strapping 与复位引脚（STM32F030F4P6 · R02-006） |
| [r02-stm32-f0-pinout-007.md](./r02-stm32-f0-pinout-007.md) | 引脚映射 | stm32-f0 | ADC/模拟输入与参考电压 | STM32F0 引脚映射速查表：ADC/模拟输入与参考电压（STM32F030C8T6 · R02-007） |
| [r02-stm32-f0-periph-001.md](./r02-stm32-f0-periph-001.md) | 外设/寄存器 | stm32-f0 | TIMx PWM 通道 CCMR/CCR/CCER | STM32F0 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F030F4P6 · R02-001） |
| [r02-stm32-f0-periph-002.md](./r02-stm32-f0-periph-002.md) | 外设/寄存器 | stm32-f0 | 高级定时器死区与刹车 BDTR | STM32F0 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F030C8T6 · R02-002） |
| [r02-stm32-f0-periph-003.md](./r02-stm32-f0-periph-003.md) | 外设/寄存器 | stm32-f0 | 低功耗模式与唤醒寄存器 | STM32F0 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F072CBT6 · R02-003） |
| [r02-stm32-f0-periph-004.md](./r02-stm32-f0-periph-004.md) | 外设/寄存器 | stm32-f0 | IWDG/WWDG 看门狗寄存器 | STM32F0 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-F030R8 · R02-004） |
| [r02-stm32-f0-periph-005.md](./r02-stm32-f0-periph-005.md) | 外设/寄存器 | stm32-f0 | 外设时钟使能与复位 | STM32F0 外设/寄存器速查表：外设时钟使能与复位（STM32F070F6P6 · R02-005） |
| [r02-stm32-f0-periph-006.md](./r02-stm32-f0-periph-006.md) | 外设/寄存器 | stm32-f0 | 引脚复用 AFR 寄存器 | STM32F0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F030F4P6 · R02-006） |
| [r02-stm32-f0-periph-007.md](./r02-stm32-f0-periph-007.md) | 外设/寄存器 | stm32-f0 | TIMx 输入捕获/编码器模式 | STM32F0 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F030C8T6 · R02-007） |
| [r02-stm32-f0-wiring-001.md](./r02-stm32-f0-wiring-001.md) | 模块接线 | stm32-f0 | 光敏/LDR 与 ADC 分压 | STM32F0 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F030F4P6 · R02-001） |
| [r02-stm32-f0-wiring-002.md](./r02-stm32-f0-wiring-002.md) | 模块接线 | stm32-f0 | 1-Wire DS18B20 温度传感器 | STM32F0 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F030C8T6 · R02-002） |
| [r02-stm32-f0-wiring-003.md](./r02-stm32-f0-wiring-003.md) | 模块接线 | stm32-f0 | 电机驱动 A4988/TB6612 | STM32F0 模块接线速查表：电机驱动 A4988/TB6612（STM32F072CBT6 · R02-003） |
| [r02-stm32-f0-wiring-004.md](./r02-stm32-f0-wiring-004.md) | 模块接线 | stm32-f0 | 旋转编码器 + 定时器正交解码 | STM32F0 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-F030R8 · R02-004） |
| [r02-stm32-f0-toolchain-001.md](./r02-stm32-f0-toolchain-001.md) | 工具链命令 | stm32-f0 | CMake/Kconfig 配置 | STM32F0 工具链命令速查表：CMake/Kconfig 配置（STM32F030F4P6 · R02-001） |
| [r02-stm32-f0-toolchain-002.md](./r02-stm32-f0-toolchain-002.md) | 工具链命令 | stm32-f0 | OpenOCD/GDB 脚本 | STM32F0 工具链命令速查表：OpenOCD/GDB 脚本（STM32F030C8T6 · R02-002） |
| [r02-stm32-f0-toolchain-003.md](./r02-stm32-f0-toolchain-003.md) | 工具链命令 | stm32-f0 | USB/串口设备权限排查 | STM32F0 工具链命令速查表：USB/串口设备权限排查（STM32F072CBT6 · R02-003） |
| [r02-stm32-f0-toolchain-004.md](./r02-stm32-f0-toolchain-004.md) | 工具链命令 | stm32-f0 | 批量编译与复现构建 | STM32F0 工具链命令速查表：批量编译与复现构建（Nucleo-F030R8 · R02-004） |
| [r02-stm32-f0-toolchain-005.md](./r02-stm32-f0-toolchain-005.md) | 工具链命令 | stm32-f0 | 迁移后的工具链切换 | STM32F0 工具链命令速查表：迁移后的工具链切换（STM32F070F6P6 · R02-005） |
| [r02-stm32-f0-error-001.md](./r02-stm32-f0-error-001.md) | 错误码 | stm32-f0 | HardFault/崩溃与栈溢出 | STM32F0 错误码速查表：HardFault/崩溃与栈溢出（STM32F030F4P6 · R02-001） |
| [r02-stm32-f0-error-002.md](./r02-stm32-f0-error-002.md) | 错误码 | stm32-f0 | GPIO 输出无效/引脚占用 | STM32F0 错误码速查表：GPIO 输出无效/引脚占用（STM32F030C8T6 · R02-002） |
| [r02-stm32-f0-error-003.md](./r02-stm32-f0-error-003.md) | 错误码 | stm32-f0 | 中断不进与中断风暴 | STM32F0 错误码速查表：中断不进与中断风暴（STM32F072CBT6 · R02-003） |
| [r02-stm32-f0-error-004.md](./r02-stm32-f0-error-004.md) | 错误码 | stm32-f0 | 定时器/PWM 无输出 | STM32F0 错误码速查表：定时器/PWM 无输出（Nucleo-F030R8 · R02-004） |
| [r02-stm32-f0-error-005.md](./r02-stm32-f0-error-005.md) | 错误码 | stm32-f0 | 时钟/波特率偏差 | STM32F0 错误码速查表：时钟/波特率偏差（STM32F070F6P6 · R02-005） |
| [r02-stm32-f0-api-001.md](./r02-stm32-f0-api-001.md) | API 对照 | stm32-f0 | 低功耗进入与唤醒 API | STM32F0 API 对照速查表：低功耗进入与唤醒 API（STM32F030F4P6 · R02-001） |
| [r02-stm32-f0-api-002.md](./r02-stm32-f0-api-002.md) | API 对照 | stm32-f0 | 看门狗 API | STM32F0 API 对照速查表：看门狗 API（STM32F030C8T6 · R02-002） |
| [r02-stm32-f0-api-003.md](./r02-stm32-f0-api-003.md) | API 对照 | stm32-f0 | RTC/低功耗定时 API | STM32F0 API 对照速查表：RTC/低功耗定时 API（STM32F072CBT6 · R02-003） |
| [r02-stm32-f0-api-004.md](./r02-stm32-f0-api-004.md) | API 对照 | stm32-f0 | 外设时钟配置 API | STM32F0 API 对照速查表：外设时钟配置 API（Nucleo-F030R8 · R02-004） |
| [r02-stm32-f0-porting-001.md](./r02-stm32-f0-porting-001.md) | 移植/验证 | stm32-f0 | 引脚复用与启动约束迁移 | STM32F0 移植/验证速查表：从 STM32L5 迁到 STM32F0——引脚复用与启动约束迁移（STM32L5 → STM32F0 · R02-001） |
| [r02-stm32-f0-porting-002.md](./r02-stm32-f0-porting-002.md) | 移植/验证 | stm32-f0 | RTOS/SDK 适配迁移 | STM32F0 移植/验证速查表：从 STM32F4 迁到 STM32F0——RTOS/SDK 适配迁移（STM32F4 → STM32F0 · R02-002） |
| [r02-stm32-f0-porting-003.md](./r02-stm32-f0-porting-003.md) | 移植/验证 | stm32-f0 | 调试引脚与烧录接口迁移 | STM32F0 移植/验证速查表：从 STM32WB/WL 迁到 STM32F0——调试引脚与烧录接口迁移（STM32WB/WL → STM32F0 · R02-003） |
| [r02-stm32-f1-pinout-001.md](./r02-stm32-f1-pinout-001.md) | 引脚映射 | stm32-f1 | GPIO 输入输出与上下拉 | STM32F1 引脚映射速查表：GPIO 输入输出与上下拉（STM32F103C8T6 · R02-001） |
| [r02-stm32-f1-pinout-002.md](./r02-stm32-f1-pinout-002.md) | 引脚映射 | stm32-f1 | 中断引脚与边沿触发映射 | STM32F1 引脚映射速查表：中断引脚与边沿触发映射（STM32F103RBT6 · R02-002） |
| [r02-stm32-f1-pinout-003.md](./r02-stm32-f1-pinout-003.md) | 引脚映射 | stm32-f1 | 定时器通道与 PWM 输出引脚 | STM32F1 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F103ZET6 · R02-003） |
| [r02-stm32-f1-pinout-004.md](./r02-stm32-f1-pinout-004.md) | 引脚映射 | stm32-f1 | GPIO 复用 AF 与调试引脚 | STM32F1 引脚映射速查表：GPIO 复用 AF 与调试引脚（Blue Pill F103C8T6 · R02-004） |
| [r02-stm32-f1-pinout-005.md](./r02-stm32-f1-pinout-005.md) | 引脚映射 | stm32-f1 | 低功耗唤醒引脚 | STM32F1 引脚映射速查表：低功耗唤醒引脚（Nucleo-F103RB · R02-005） |
| [r02-stm32-f1-pinout-006.md](./r02-stm32-f1-pinout-006.md) | 引脚映射 | stm32-f1 | 启动/Strapping 与复位引脚 | STM32F1 引脚映射速查表：启动/Strapping 与复位引脚（STM32F103C8T6 · R02-006） |
| [r02-stm32-f1-pinout-007.md](./r02-stm32-f1-pinout-007.md) | 引脚映射 | stm32-f1 | ADC/模拟输入与参考电压 | STM32F1 引脚映射速查表：ADC/模拟输入与参考电压（STM32F103RBT6 · R02-007） |
| [r02-stm32-f1-pinout-008.md](./r02-stm32-f1-pinout-008.md) | 引脚映射 | stm32-f1 | I2C/SPI/UART 复用引脚 | STM32F1 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32F103ZET6 · R02-008） |
| [r02-stm32-f1-pinout-009.md](./r02-stm32-f1-pinout-009.md) | 引脚映射 | stm32-f1 | 板载 LED 与按键引脚 | STM32F1 引脚映射速查表：板载 LED 与按键引脚（Blue Pill F103C8T6 · R02-009） |
| [r02-stm32-f1-pinout-010.md](./r02-stm32-f1-pinout-010.md) | 引脚映射 | stm32-f1 | 电源、地与去耦引脚 | STM32F1 引脚映射速查表：电源、地与去耦引脚（Nucleo-F103RB · R02-010） |
| [r02-stm32-f1-periph-001.md](./r02-stm32-f1-periph-001.md) | 外设/寄存器 | stm32-f1 | TIMx PWM 通道 CCMR/CCR/CCER | STM32F1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F103C8T6 · R02-001） |
| [r02-stm32-f1-periph-002.md](./r02-stm32-f1-periph-002.md) | 外设/寄存器 | stm32-f1 | 高级定时器死区与刹车 BDTR | STM32F1 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F103RBT6 · R02-002） |
| [r02-stm32-f1-periph-003.md](./r02-stm32-f1-periph-003.md) | 外设/寄存器 | stm32-f1 | 低功耗模式与唤醒寄存器 | STM32F1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F103ZET6 · R02-003） |
| [r02-stm32-f1-periph-004.md](./r02-stm32-f1-periph-004.md) | 外设/寄存器 | stm32-f1 | IWDG/WWDG 看门狗寄存器 | STM32F1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Blue Pill F103C8T6 · R02-004） |
| [r02-stm32-f1-periph-005.md](./r02-stm32-f1-periph-005.md) | 外设/寄存器 | stm32-f1 | 外设时钟使能与复位 | STM32F1 外设/寄存器速查表：外设时钟使能与复位（Nucleo-F103RB · R02-005） |
| [r02-stm32-f1-periph-006.md](./r02-stm32-f1-periph-006.md) | 外设/寄存器 | stm32-f1 | AFIO_MAPR 重映射与 EXTI 源选择 | STM32F1 外设/寄存器速查表：AFIO_MAPR 重映射与 EXTI 源选择（STM32F103C8T6 · R02-006） |
| [r02-stm32-f1-periph-007.md](./r02-stm32-f1-periph-007.md) | 外设/寄存器 | stm32-f1 | TIMx 输入捕获/编码器模式 | STM32F1 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F103RBT6 · R02-007） |
| [r02-stm32-f1-periph-008.md](./r02-stm32-f1-periph-008.md) | 外设/寄存器 | stm32-f1 | ADC/比较器触发与采样寄存器 | STM32F1 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32F103ZET6 · R02-008） |
| [r02-stm32-f1-periph-009.md](./r02-stm32-f1-periph-009.md) | 外设/寄存器 | stm32-f1 | RTC 唤醒定时器寄存器 | STM32F1 外设/寄存器速查表：RTC 唤醒定时器寄存器（Blue Pill F103C8T6 · R02-009） |
| [r02-stm32-f1-periph-010.md](./r02-stm32-f1-periph-010.md) | 外设/寄存器 | stm32-f1 | DMA 与 TIMx 更新/CC 事件联动 | STM32F1 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（Nucleo-F103RB · R02-010） |
| [r02-stm32-f1-wiring-001.md](./r02-stm32-f1-wiring-001.md) | 模块接线 | stm32-f1 | 光敏/LDR 与 ADC 分压 | STM32F1 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F103C8T6 · R02-001） |
| [r02-stm32-f1-wiring-002.md](./r02-stm32-f1-wiring-002.md) | 模块接线 | stm32-f1 | 1-Wire DS18B20 温度传感器 | STM32F1 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F103RBT6 · R02-002） |
| [r02-stm32-f1-wiring-003.md](./r02-stm32-f1-wiring-003.md) | 模块接线 | stm32-f1 | 电机驱动 A4988/TB6612 | STM32F1 模块接线速查表：电机驱动 A4988/TB6612（STM32F103ZET6 · R02-003） |
| [r02-stm32-f1-wiring-004.md](./r02-stm32-f1-wiring-004.md) | 模块接线 | stm32-f1 | 旋转编码器 + 定时器正交解码 | STM32F1 模块接线速查表：旋转编码器 + 定时器正交解码（Blue Pill F103C8T6 · R02-004） |
| [r02-stm32-f1-wiring-005.md](./r02-stm32-f1-wiring-005.md) | 模块接线 | stm32-f1 | 中断按键与低功耗唤醒 | STM32F1 模块接线速查表：中断按键与低功耗唤醒（Nucleo-F103RB · R02-005） |
| [r02-stm32-f1-wiring-006.md](./r02-stm32-f1-wiring-006.md) | 模块接线 | stm32-f1 | 多模块共地与电源分配 | STM32F1 模块接线速查表：多模块共地与电源分配（STM32F103C8T6 · R02-006） |
| [r02-stm32-f1-toolchain-001.md](./r02-stm32-f1-toolchain-001.md) | 工具链命令 | stm32-f1 | CMake/Kconfig 配置 | STM32F1 工具链命令速查表：CMake/Kconfig 配置（STM32F103C8T6 · R02-001） |
| [r02-stm32-f1-toolchain-002.md](./r02-stm32-f1-toolchain-002.md) | 工具链命令 | stm32-f1 | OpenOCD/GDB 脚本 | STM32F1 工具链命令速查表：OpenOCD/GDB 脚本（STM32F103RBT6 · R02-002） |
| [r02-stm32-f1-toolchain-003.md](./r02-stm32-f1-toolchain-003.md) | 工具链命令 | stm32-f1 | USB/串口设备权限排查 | STM32F1 工具链命令速查表：USB/串口设备权限排查（STM32F103ZET6 · R02-003） |
| [r02-stm32-f1-toolchain-004.md](./r02-stm32-f1-toolchain-004.md) | 工具链命令 | stm32-f1 | 批量编译与复现构建 | STM32F1 工具链命令速查表：批量编译与复现构建（Blue Pill F103C8T6 · R02-004） |
| [r02-stm32-f1-toolchain-005.md](./r02-stm32-f1-toolchain-005.md) | 工具链命令 | stm32-f1 | 迁移后的工具链切换 | STM32F1 工具链命令速查表：迁移后的工具链切换（Nucleo-F103RB · R02-005） |
| [r02-stm32-f1-toolchain-006.md](./r02-stm32-f1-toolchain-006.md) | 工具链命令 | stm32-f1 | SDK 安装与版本检查 | STM32F1 工具链命令速查表：SDK 安装与版本检查（STM32F103C8T6 · R02-006） |
| [r02-stm32-f1-toolchain-007.md](./r02-stm32-f1-toolchain-007.md) | 工具链命令 | stm32-f1 | 目标芯片/板级选择 | STM32F1 工具链命令速查表：目标芯片/板级选择（STM32F103RBT6 · R02-007） |
| [r02-stm32-f1-error-001.md](./r02-stm32-f1-error-001.md) | 错误码 | stm32-f1 | HardFault/崩溃与栈溢出 | STM32F1 错误码速查表：HardFault/崩溃与栈溢出（STM32F103C8T6 · R02-001） |
| [r02-stm32-f1-error-002.md](./r02-stm32-f1-error-002.md) | 错误码 | stm32-f1 | GPIO 输出无效/引脚占用 | STM32F1 错误码速查表：GPIO 输出无效/引脚占用（STM32F103RBT6 · R02-002） |
| [r02-stm32-f1-error-003.md](./r02-stm32-f1-error-003.md) | 错误码 | stm32-f1 | 中断不进与中断风暴 | STM32F1 错误码速查表：中断不进与中断风暴（STM32F103ZET6 · R02-003） |
| [r02-stm32-f1-error-004.md](./r02-stm32-f1-error-004.md) | 错误码 | stm32-f1 | 定时器/PWM 无输出 | STM32F1 错误码速查表：定时器/PWM 无输出（Blue Pill F103C8T6 · R02-004） |
| [r02-stm32-f1-error-005.md](./r02-stm32-f1-error-005.md) | 错误码 | stm32-f1 | 时钟/波特率偏差 | STM32F1 错误码速查表：时钟/波特率偏差（Nucleo-F103RB · R02-005） |
| [r02-stm32-f1-error-006.md](./r02-stm32-f1-error-006.md) | 错误码 | stm32-f1 | 低功耗无法唤醒/电流偏高 | STM32F1 错误码速查表：低功耗无法唤醒/电流偏高（STM32F103C8T6 · R02-006） |
| [r02-stm32-f1-api-001.md](./r02-stm32-f1-api-001.md) | API 对照 | stm32-f1 | 低功耗进入与唤醒 API | STM32F1 API 对照速查表：低功耗进入与唤醒 API（STM32F103C8T6 · R02-001） |
| [r02-stm32-f1-api-002.md](./r02-stm32-f1-api-002.md) | API 对照 | stm32-f1 | 看门狗 API | STM32F1 API 对照速查表：看门狗 API（STM32F103RBT6 · R02-002） |
| [r02-stm32-f1-api-003.md](./r02-stm32-f1-api-003.md) | API 对照 | stm32-f1 | RTC/低功耗定时 API | STM32F1 API 对照速查表：RTC/低功耗定时 API（STM32F103ZET6 · R02-003） |
| [r02-stm32-f1-api-004.md](./r02-stm32-f1-api-004.md) | API 对照 | stm32-f1 | 外设时钟配置 API | STM32F1 API 对照速查表：外设时钟配置 API（Blue Pill F103C8T6 · R02-004） |
| [r02-stm32-f1-api-005.md](./r02-stm32-f1-api-005.md) | API 对照 | stm32-f1 | GPIO 复用/引脚配置 API | STM32F1 API 对照速查表：GPIO 复用/引脚配置 API（Nucleo-F103RB · R02-005） |
| [r02-stm32-f1-api-006.md](./r02-stm32-f1-api-006.md) | API 对照 | stm32-f1 | 中断优先级/NVIC API | STM32F1 API 对照速查表：中断优先级/NVIC API（STM32F103C8T6 · R02-006） |
| [r02-stm32-f1-api-007.md](./r02-stm32-f1-api-007.md) | API 对照 | stm32-f1 | 延时/系统时基 API | STM32F1 API 对照速查表：延时/系统时基 API（STM32F103RBT6 · R02-007） |
| [r02-stm32-f1-porting-001.md](./r02-stm32-f1-porting-001.md) | 移植/验证 | stm32-f1 | 引脚复用与启动约束迁移 | STM32F1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F1——引脚复用与启动约束迁移（STM32L4/L4+ → STM32F1 · R02-001） |
| [r02-stm32-f1-porting-002.md](./r02-stm32-f1-porting-002.md) | 移植/验证 | stm32-f1 | RTOS/SDK 适配迁移 | STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——RTOS/SDK 适配迁移（STM32L5 → STM32F1 · R02-002） |
| [r02-stm32-f1-porting-003.md](./r02-stm32-f1-porting-003.md) | 移植/验证 | stm32-f1 | 调试引脚与烧录接口迁移 | STM32F1 移植/验证速查表：从 STM32U0/U5 迁到 STM32F1——调试引脚与烧录接口迁移（STM32U0/U5 → STM32F1 · R02-003） |
| [r02-stm32-f1-porting-004.md](./r02-stm32-f1-porting-004.md) | 移植/验证 | stm32-f1 | RTC/低功耗定时迁移 | STM32F1 移植/验证速查表：从 STM32F3 迁到 STM32F1——RTC/低功耗定时迁移（STM32F3 → STM32F1 · R02-004） |
| [r02-stm32-f2-pinout-001.md](./r02-stm32-f2-pinout-001.md) | 引脚映射 | stm32-f2 | GPIO 输入输出与上下拉 | STM32F2 引脚映射速查表：GPIO 输入输出与上下拉（STM32F205RGT6 · R02-001） |
| [r02-stm32-f2-pinout-002.md](./r02-stm32-f2-pinout-002.md) | 引脚映射 | stm32-f2 | 中断引脚与边沿触发映射 | STM32F2 引脚映射速查表：中断引脚与边沿触发映射（STM32F207ZGT6 · R02-002） |
| [r02-stm32-f2-pinout-003.md](./r02-stm32-f2-pinout-003.md) | 引脚映射 | stm32-f2 | 定时器通道与 PWM 输出引脚 | STM32F2 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F215RET6 · R02-003） |
| [r02-stm32-f2-pinout-004.md](./r02-stm32-f2-pinout-004.md) | 引脚映射 | stm32-f2 | GPIO 复用 AF 与调试引脚 | STM32F2 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32F205RBT6 · R02-004） |
| [r02-stm32-f2-pinout-005.md](./r02-stm32-f2-pinout-005.md) | 引脚映射 | stm32-f2 | 低功耗唤醒引脚 | STM32F2 引脚映射速查表：低功耗唤醒引脚（STM32F207VGT6 · R02-005） |
| [r02-stm32-f2-pinout-006.md](./r02-stm32-f2-pinout-006.md) | 引脚映射 | stm32-f2 | 启动/Strapping 与复位引脚 | STM32F2 引脚映射速查表：启动/Strapping 与复位引脚（STM32F205RGT6 · R02-006） |
| [r02-stm32-f2-periph-001.md](./r02-stm32-f2-periph-001.md) | 外设/寄存器 | stm32-f2 | TIMx PWM 通道 CCMR/CCR/CCER | STM32F2 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F205RGT6 · R02-001） |
| [r02-stm32-f2-periph-002.md](./r02-stm32-f2-periph-002.md) | 外设/寄存器 | stm32-f2 | 高级定时器死区与刹车 BDTR | STM32F2 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F207ZGT6 · R02-002） |
| [r02-stm32-f2-periph-003.md](./r02-stm32-f2-periph-003.md) | 外设/寄存器 | stm32-f2 | 低功耗模式与唤醒寄存器 | STM32F2 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F215RET6 · R02-003） |
| [r02-stm32-f2-periph-004.md](./r02-stm32-f2-periph-004.md) | 外设/寄存器 | stm32-f2 | IWDG/WWDG 看门狗寄存器 | STM32F2 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32F205RBT6 · R02-004） |
| [r02-stm32-f2-periph-005.md](./r02-stm32-f2-periph-005.md) | 外设/寄存器 | stm32-f2 | 外设时钟使能与复位 | STM32F2 外设/寄存器速查表：外设时钟使能与复位（STM32F207VGT6 · R02-005） |
| [r02-stm32-f2-periph-006.md](./r02-stm32-f2-periph-006.md) | 外设/寄存器 | stm32-f2 | 引脚复用 AFR 寄存器 | STM32F2 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F205RGT6 · R02-006） |
| [r02-stm32-f2-wiring-001.md](./r02-stm32-f2-wiring-001.md) | 模块接线 | stm32-f2 | 光敏/LDR 与 ADC 分压 | STM32F2 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F205RGT6 · R02-001） |
| [r02-stm32-f2-wiring-002.md](./r02-stm32-f2-wiring-002.md) | 模块接线 | stm32-f2 | 1-Wire DS18B20 温度传感器 | STM32F2 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F207ZGT6 · R02-002） |
| [r02-stm32-f2-wiring-003.md](./r02-stm32-f2-wiring-003.md) | 模块接线 | stm32-f2 | 电机驱动 A4988/TB6612 | STM32F2 模块接线速查表：电机驱动 A4988/TB6612（STM32F215RET6 · R02-003） |
| [r02-stm32-f2-toolchain-001.md](./r02-stm32-f2-toolchain-001.md) | 工具链命令 | stm32-f2 | CMake/Kconfig 配置 | STM32F2 工具链命令速查表：CMake/Kconfig 配置（STM32F205RGT6 · R02-001） |
| [r02-stm32-f2-toolchain-002.md](./r02-stm32-f2-toolchain-002.md) | 工具链命令 | stm32-f2 | OpenOCD/GDB 脚本 | STM32F2 工具链命令速查表：OpenOCD/GDB 脚本（STM32F207ZGT6 · R02-002） |
| [r02-stm32-f2-toolchain-003.md](./r02-stm32-f2-toolchain-003.md) | 工具链命令 | stm32-f2 | USB/串口设备权限排查 | STM32F2 工具链命令速查表：USB/串口设备权限排查（STM32F215RET6 · R02-003） |
| [r02-stm32-f2-toolchain-004.md](./r02-stm32-f2-toolchain-004.md) | 工具链命令 | stm32-f2 | 批量编译与复现构建 | STM32F2 工具链命令速查表：批量编译与复现构建（STM32F205RBT6 · R02-004） |
| [r02-stm32-f2-error-001.md](./r02-stm32-f2-error-001.md) | 错误码 | stm32-f2 | HardFault/崩溃与栈溢出 | STM32F2 错误码速查表：HardFault/崩溃与栈溢出（STM32F205RGT6 · R02-001） |
| [r02-stm32-f2-error-002.md](./r02-stm32-f2-error-002.md) | 错误码 | stm32-f2 | GPIO 输出无效/引脚占用 | STM32F2 错误码速查表：GPIO 输出无效/引脚占用（STM32F207ZGT6 · R02-002） |
| [r02-stm32-f2-error-003.md](./r02-stm32-f2-error-003.md) | 错误码 | stm32-f2 | 中断不进与中断风暴 | STM32F2 错误码速查表：中断不进与中断风暴（STM32F215RET6 · R02-003） |
| [r02-stm32-f2-error-004.md](./r02-stm32-f2-error-004.md) | 错误码 | stm32-f2 | 定时器/PWM 无输出 | STM32F2 错误码速查表：定时器/PWM 无输出（STM32F205RBT6 · R02-004） |
| [r02-stm32-f2-api-001.md](./r02-stm32-f2-api-001.md) | API 对照 | stm32-f2 | 低功耗进入与唤醒 API | STM32F2 API 对照速查表：低功耗进入与唤醒 API（STM32F205RGT6 · R02-001） |
| [r02-stm32-f2-api-002.md](./r02-stm32-f2-api-002.md) | API 对照 | stm32-f2 | 看门狗 API | STM32F2 API 对照速查表：看门狗 API（STM32F207ZGT6 · R02-002） |
| [r02-stm32-f2-api-003.md](./r02-stm32-f2-api-003.md) | API 对照 | stm32-f2 | RTC/低功耗定时 API | STM32F2 API 对照速查表：RTC/低功耗定时 API（STM32F215RET6 · R02-003） |
| [r02-stm32-f2-api-004.md](./r02-stm32-f2-api-004.md) | API 对照 | stm32-f2 | 外设时钟配置 API | STM32F2 API 对照速查表：外设时钟配置 API（STM32F205RBT6 · R02-004） |
| [r02-stm32-f2-porting-001.md](./r02-stm32-f2-porting-001.md) | 移植/验证 | stm32-f2 | 引脚复用与启动约束迁移 | STM32F2 移植/验证速查表：从 STM32F3 迁到 STM32F2——引脚复用与启动约束迁移（STM32F3 → STM32F2 · R02-001） |
| [r02-stm32-f2-porting-002.md](./r02-stm32-f2-porting-002.md) | 移植/验证 | stm32-f2 | RTOS/SDK 适配迁移 | STM32F2 移植/验证速查表：从 STM32L1 迁到 STM32F2——RTOS/SDK 适配迁移（STM32L1 → STM32F2 · R02-002） |
| [r02-stm32-f2-porting-003.md](./r02-stm32-f2-porting-003.md) | 移植/验证 | stm32-f2 | 调试引脚与烧录接口迁移 | STM32F2 移植/验证速查表：从 STM32G0 迁到 STM32F2——调试引脚与烧录接口迁移（STM32G0 → STM32F2 · R02-003） |
| [r02-stm32-f3-pinout-001.md](./r02-stm32-f3-pinout-001.md) | 引脚映射 | stm32-f3 | GPIO 输入输出与上下拉 | STM32F3 引脚映射速查表：GPIO 输入输出与上下拉（STM32F303RCT6 · R02-001） |
| [r02-stm32-f3-pinout-002.md](./r02-stm32-f3-pinout-002.md) | 引脚映射 | stm32-f3 | 中断引脚与边沿触发映射 | STM32F3 引脚映射速查表：中断引脚与边沿触发映射（STM32F303VCT6 · R02-002） |
| [r02-stm32-f3-pinout-003.md](./r02-stm32-f3-pinout-003.md) | 引脚映射 | stm32-f3 | 定时器通道与 PWM 输出引脚 | STM32F3 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F334R8T6 · R02-003） |
| [r02-stm32-f3-pinout-004.md](./r02-stm32-f3-pinout-004.md) | 引脚映射 | stm32-f3 | GPIO 复用 AF 与调试引脚 | STM32F3 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-F303RE · R02-004） |
| [r02-stm32-f3-pinout-005.md](./r02-stm32-f3-pinout-005.md) | 引脚映射 | stm32-f3 | 低功耗唤醒引脚 | STM32F3 引脚映射速查表：低功耗唤醒引脚（STM32F302R8T6 · R02-005） |
| [r02-stm32-f3-pinout-006.md](./r02-stm32-f3-pinout-006.md) | 引脚映射 | stm32-f3 | 启动/Strapping 与复位引脚 | STM32F3 引脚映射速查表：启动/Strapping 与复位引脚（STM32F303RCT6 · R02-006） |
| [r02-stm32-f3-pinout-007.md](./r02-stm32-f3-pinout-007.md) | 引脚映射 | stm32-f3 | ADC/模拟输入与参考电压 | STM32F3 引脚映射速查表：ADC/模拟输入与参考电压（STM32F303VCT6 · R02-007） |
| [r02-stm32-f3-periph-001.md](./r02-stm32-f3-periph-001.md) | 外设/寄存器 | stm32-f3 | TIMx PWM 通道 CCMR/CCR/CCER | STM32F3 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F303RCT6 · R02-001） |
| [r02-stm32-f3-periph-002.md](./r02-stm32-f3-periph-002.md) | 外设/寄存器 | stm32-f3 | 高级定时器死区与刹车 BDTR | STM32F3 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F303VCT6 · R02-002） |
| [r02-stm32-f3-periph-003.md](./r02-stm32-f3-periph-003.md) | 外设/寄存器 | stm32-f3 | 低功耗模式与唤醒寄存器 | STM32F3 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F334R8T6 · R02-003） |
| [r02-stm32-f3-periph-004.md](./r02-stm32-f3-periph-004.md) | 外设/寄存器 | stm32-f3 | IWDG/WWDG 看门狗寄存器 | STM32F3 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-F303RE · R02-004） |
| [r02-stm32-f3-periph-005.md](./r02-stm32-f3-periph-005.md) | 外设/寄存器 | stm32-f3 | 外设时钟使能与复位 | STM32F3 外设/寄存器速查表：外设时钟使能与复位（STM32F302R8T6 · R02-005） |
| [r02-stm32-f3-periph-006.md](./r02-stm32-f3-periph-006.md) | 外设/寄存器 | stm32-f3 | 引脚复用 AFR 寄存器 | STM32F3 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F303RCT6 · R02-006） |
| [r02-stm32-f3-periph-007.md](./r02-stm32-f3-periph-007.md) | 外设/寄存器 | stm32-f3 | TIMx 输入捕获/编码器模式 | STM32F3 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F303VCT6 · R02-007） |
| [r02-stm32-f3-wiring-001.md](./r02-stm32-f3-wiring-001.md) | 模块接线 | stm32-f3 | 光敏/LDR 与 ADC 分压 | STM32F3 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F303RCT6 · R02-001） |
| [r02-stm32-f3-wiring-002.md](./r02-stm32-f3-wiring-002.md) | 模块接线 | stm32-f3 | 1-Wire DS18B20 温度传感器 | STM32F3 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F303VCT6 · R02-002） |
| [r02-stm32-f3-wiring-003.md](./r02-stm32-f3-wiring-003.md) | 模块接线 | stm32-f3 | 电机驱动 A4988/TB6612 | STM32F3 模块接线速查表：电机驱动 A4988/TB6612（STM32F334R8T6 · R02-003） |
| [r02-stm32-f3-wiring-004.md](./r02-stm32-f3-wiring-004.md) | 模块接线 | stm32-f3 | 旋转编码器 + 定时器正交解码 | STM32F3 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-F303RE · R02-004） |
| [r02-stm32-f3-toolchain-001.md](./r02-stm32-f3-toolchain-001.md) | 工具链命令 | stm32-f3 | CMake/Kconfig 配置 | STM32F3 工具链命令速查表：CMake/Kconfig 配置（STM32F303RCT6 · R02-001） |
| [r02-stm32-f3-toolchain-002.md](./r02-stm32-f3-toolchain-002.md) | 工具链命令 | stm32-f3 | OpenOCD/GDB 脚本 | STM32F3 工具链命令速查表：OpenOCD/GDB 脚本（STM32F303VCT6 · R02-002） |
| [r02-stm32-f3-toolchain-003.md](./r02-stm32-f3-toolchain-003.md) | 工具链命令 | stm32-f3 | USB/串口设备权限排查 | STM32F3 工具链命令速查表：USB/串口设备权限排查（STM32F334R8T6 · R02-003） |
| [r02-stm32-f3-toolchain-004.md](./r02-stm32-f3-toolchain-004.md) | 工具链命令 | stm32-f3 | 批量编译与复现构建 | STM32F3 工具链命令速查表：批量编译与复现构建（Nucleo-F303RE · R02-004） |
| [r02-stm32-f3-toolchain-005.md](./r02-stm32-f3-toolchain-005.md) | 工具链命令 | stm32-f3 | 迁移后的工具链切换 | STM32F3 工具链命令速查表：迁移后的工具链切换（STM32F302R8T6 · R02-005） |
| [r02-stm32-f3-error-001.md](./r02-stm32-f3-error-001.md) | 错误码 | stm32-f3 | HardFault/崩溃与栈溢出 | STM32F3 错误码速查表：HardFault/崩溃与栈溢出（STM32F303RCT6 · R02-001） |
| [r02-stm32-f3-error-002.md](./r02-stm32-f3-error-002.md) | 错误码 | stm32-f3 | GPIO 输出无效/引脚占用 | STM32F3 错误码速查表：GPIO 输出无效/引脚占用（STM32F303VCT6 · R02-002） |
| [r02-stm32-f3-error-003.md](./r02-stm32-f3-error-003.md) | 错误码 | stm32-f3 | 中断不进与中断风暴 | STM32F3 错误码速查表：中断不进与中断风暴（STM32F334R8T6 · R02-003） |
| [r02-stm32-f3-error-004.md](./r02-stm32-f3-error-004.md) | 错误码 | stm32-f3 | 定时器/PWM 无输出 | STM32F3 错误码速查表：定时器/PWM 无输出（Nucleo-F303RE · R02-004） |
| [r02-stm32-f3-error-005.md](./r02-stm32-f3-error-005.md) | 错误码 | stm32-f3 | 时钟/波特率偏差 | STM32F3 错误码速查表：时钟/波特率偏差（STM32F302R8T6 · R02-005） |
| [r02-stm32-f3-api-001.md](./r02-stm32-f3-api-001.md) | API 对照 | stm32-f3 | 低功耗进入与唤醒 API | STM32F3 API 对照速查表：低功耗进入与唤醒 API（STM32F303RCT6 · R02-001） |
| [r02-stm32-f3-api-002.md](./r02-stm32-f3-api-002.md) | API 对照 | stm32-f3 | 看门狗 API | STM32F3 API 对照速查表：看门狗 API（STM32F303VCT6 · R02-002） |
| [r02-stm32-f3-api-003.md](./r02-stm32-f3-api-003.md) | API 对照 | stm32-f3 | RTC/低功耗定时 API | STM32F3 API 对照速查表：RTC/低功耗定时 API（STM32F334R8T6 · R02-003） |
| [r02-stm32-f3-api-004.md](./r02-stm32-f3-api-004.md) | API 对照 | stm32-f3 | 外设时钟配置 API | STM32F3 API 对照速查表：外设时钟配置 API（Nucleo-F303RE · R02-004） |
| [r02-stm32-f3-porting-001.md](./r02-stm32-f3-porting-001.md) | 移植/验证 | stm32-f3 | 引脚复用与启动约束迁移 | STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——引脚复用与启动约束迁移（STM32WB/WL → STM32F3 · R02-001） |
| [r02-stm32-f3-porting-002.md](./r02-stm32-f3-porting-002.md) | 移植/验证 | stm32-f3 | RTOS/SDK 适配迁移 | STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——RTOS/SDK 适配迁移（STM32WB/WL → STM32F3 · R02-002） |
| [r02-stm32-f3-porting-003.md](./r02-stm32-f3-porting-003.md) | 移植/验证 | stm32-f3 | 调试引脚与烧录接口迁移 | STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——调试引脚与烧录接口迁移（STM32WB/WL → STM32F3 · R02-003） |
| [r02-stm32-f4-pinout-001.md](./r02-stm32-f4-pinout-001.md) | 引脚映射 | stm32-f4 | GPIO 输入输出与上下拉 | STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（STM32F407VGT6 · R02-001） |
| [r02-stm32-f4-pinout-002.md](./r02-stm32-f4-pinout-002.md) | 引脚映射 | stm32-f4 | 中断引脚与边沿触发映射 | STM32F4 引脚映射速查表：中断引脚与边沿触发映射（STM32F405RGT6 · R02-002） |
| [r02-stm32-f4-pinout-003.md](./r02-stm32-f4-pinout-003.md) | 引脚映射 | stm32-f4 | 定时器通道与 PWM 输出引脚 | STM32F4 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F411CEU6 · R02-003） |
| [r02-stm32-f4-pinout-004.md](./r02-stm32-f4-pinout-004.md) | 引脚映射 | stm32-f4 | GPIO 复用 AF 与调试引脚 | STM32F4 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32F429IGT6 · R02-004） |
| [r02-stm32-f4-pinout-005.md](./r02-stm32-f4-pinout-005.md) | 引脚映射 | stm32-f4 | 低功耗唤醒引脚 | STM32F4 引脚映射速查表：低功耗唤醒引脚（Discovery STM32F407G-DISC1 · R02-005） |
| [r02-stm32-f4-pinout-006.md](./r02-stm32-f4-pinout-006.md) | 引脚映射 | stm32-f4 | 启动/Strapping 与复位引脚 | STM32F4 引脚映射速查表：启动/Strapping 与复位引脚（STM32F407VGT6 · R02-006） |
| [r02-stm32-f4-pinout-007.md](./r02-stm32-f4-pinout-007.md) | 引脚映射 | stm32-f4 | ADC/模拟输入与参考电压 | STM32F4 引脚映射速查表：ADC/模拟输入与参考电压（STM32F405RGT6 · R02-007） |
| [r02-stm32-f4-pinout-008.md](./r02-stm32-f4-pinout-008.md) | 引脚映射 | stm32-f4 | I2C/SPI/UART 复用引脚 | STM32F4 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32F411CEU6 · R02-008） |
| [r02-stm32-f4-pinout-009.md](./r02-stm32-f4-pinout-009.md) | 引脚映射 | stm32-f4 | 板载 LED 与按键引脚 | STM32F4 引脚映射速查表：板载 LED 与按键引脚（STM32F429IGT6 · R02-009） |
| [r02-stm32-f4-pinout-010.md](./r02-stm32-f4-pinout-010.md) | 引脚映射 | stm32-f4 | 电源、地与去耦引脚 | STM32F4 引脚映射速查表：电源、地与去耦引脚（Discovery STM32F407G-DISC1 · R02-010） |
| [r02-stm32-f4-pinout-011.md](./r02-stm32-f4-pinout-011.md) | 引脚映射 | stm32-f4 | 晶振与时钟引脚 | STM32F4 引脚映射速查表：晶振与时钟引脚（STM32F407VGT6 · R02-011） |
| [r02-stm32-f4-pinout-012.md](./r02-stm32-f4-pinout-012.md) | 引脚映射 | stm32-f4 | USB/SWD/JTAG/ISP 调试接口 | STM32F4 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（STM32F405RGT6 · R02-012） |
| [r02-stm32-f4-periph-001.md](./r02-stm32-f4-periph-001.md) | 外设/寄存器 | stm32-f4 | TIMx PWM 通道 CCMR/CCR/CCER | STM32F4 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F407VGT6 · R02-001） |
| [r02-stm32-f4-periph-002.md](./r02-stm32-f4-periph-002.md) | 外设/寄存器 | stm32-f4 | 高级定时器死区与刹车 BDTR | STM32F4 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F405RGT6 · R02-002） |
| [r02-stm32-f4-periph-003.md](./r02-stm32-f4-periph-003.md) | 外设/寄存器 | stm32-f4 | 低功耗模式与唤醒寄存器 | STM32F4 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F411CEU6 · R02-003） |
| [r02-stm32-f4-periph-004.md](./r02-stm32-f4-periph-004.md) | 外设/寄存器 | stm32-f4 | IWDG/WWDG 看门狗寄存器 | STM32F4 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32F429IGT6 · R02-004） |
| [r02-stm32-f4-periph-005.md](./r02-stm32-f4-periph-005.md) | 外设/寄存器 | stm32-f4 | 外设时钟使能与复位 | STM32F4 外设/寄存器速查表：外设时钟使能与复位（Discovery STM32F407G-DISC1 · R02-005） |
| [r02-stm32-f4-periph-006.md](./r02-stm32-f4-periph-006.md) | 外设/寄存器 | stm32-f4 | 引脚复用 AFR 寄存器 | STM32F4 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F407VGT6 · R02-006） |
| [r02-stm32-f4-periph-007.md](./r02-stm32-f4-periph-007.md) | 外设/寄存器 | stm32-f4 | TIMx 输入捕获/编码器模式 | STM32F4 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F405RGT6 · R02-007） |
| [r02-stm32-f4-periph-008.md](./r02-stm32-f4-periph-008.md) | 外设/寄存器 | stm32-f4 | ADC/比较器触发与采样寄存器 | STM32F4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32F411CEU6 · R02-008） |
| [r02-stm32-f4-periph-009.md](./r02-stm32-f4-periph-009.md) | 外设/寄存器 | stm32-f4 | RTC 唤醒定时器寄存器 | STM32F4 外设/寄存器速查表：RTC 唤醒定时器寄存器（STM32F429IGT6 · R02-009） |
| [r02-stm32-f4-periph-010.md](./r02-stm32-f4-periph-010.md) | 外设/寄存器 | stm32-f4 | DMA 与 TIMx 更新/CC 事件联动 | STM32F4 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（Discovery STM32F407G-DISC1 · R02-010） |
| [r02-stm32-f4-periph-011.md](./r02-stm32-f4-periph-011.md) | 外设/寄存器 | stm32-f4 | 中断优先级与向量表配置 | STM32F4 外设/寄存器速查表：中断优先级与向量表配置（STM32F407VGT6 · R02-011） |
| [r02-stm32-f4-periph-012.md](./r02-stm32-f4-periph-012.md) | 外设/寄存器 | stm32-f4 | 复位源/启动配置/BOOT 寄存器 | STM32F4 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STM32F405RGT6 · R02-012） |
| [r02-stm32-f4-wiring-001.md](./r02-stm32-f4-wiring-001.md) | 模块接线 | stm32-f4 | 光敏/LDR 与 ADC 分压 | STM32F4 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F407VGT6 · R02-001） |
| [r02-stm32-f4-wiring-002.md](./r02-stm32-f4-wiring-002.md) | 模块接线 | stm32-f4 | 1-Wire DS18B20 温度传感器 | STM32F4 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F405RGT6 · R02-002） |
| [r02-stm32-f4-wiring-003.md](./r02-stm32-f4-wiring-003.md) | 模块接线 | stm32-f4 | 电机驱动 A4988/TB6612 | STM32F4 模块接线速查表：电机驱动 A4988/TB6612（STM32F411CEU6 · R02-003） |
| [r02-stm32-f4-wiring-004.md](./r02-stm32-f4-wiring-004.md) | 模块接线 | stm32-f4 | 旋转编码器 + 定时器正交解码 | STM32F4 模块接线速查表：旋转编码器 + 定时器正交解码（STM32F429IGT6 · R02-004） |
| [r02-stm32-f4-wiring-005.md](./r02-stm32-f4-wiring-005.md) | 模块接线 | stm32-f4 | 中断按键与低功耗唤醒 | STM32F4 模块接线速查表：中断按键与低功耗唤醒（Discovery STM32F407G-DISC1 · R02-005） |
| [r02-stm32-f4-wiring-006.md](./r02-stm32-f4-wiring-006.md) | 模块接线 | stm32-f4 | 多模块共地与电源分配 | STM32F4 模块接线速查表：多模块共地与电源分配（STM32F407VGT6 · R02-006） |
| [r02-stm32-f4-wiring-007.md](./r02-stm32-f4-wiring-007.md) | 模块接线 | stm32-f4 | 电平转换 3.3V/5V 模块 | STM32F4 模块接线速查表：电平转换 3.3V/5V 模块（STM32F405RGT6 · R02-007） |
| [r02-stm32-f4-toolchain-001.md](./r02-stm32-f4-toolchain-001.md) | 工具链命令 | stm32-f4 | CMake/Kconfig 配置 | STM32F4 工具链命令速查表：CMake/Kconfig 配置（STM32F407VGT6 · R02-001） |
| [r02-stm32-f4-toolchain-002.md](./r02-stm32-f4-toolchain-002.md) | 工具链命令 | stm32-f4 | OpenOCD/GDB 脚本 | STM32F4 工具链命令速查表：OpenOCD/GDB 脚本（STM32F405RGT6 · R02-002） |
| [r02-stm32-f4-toolchain-003.md](./r02-stm32-f4-toolchain-003.md) | 工具链命令 | stm32-f4 | USB/串口设备权限排查 | STM32F4 工具链命令速查表：USB/串口设备权限排查（STM32F411CEU6 · R02-003） |
| [r02-stm32-f4-toolchain-004.md](./r02-stm32-f4-toolchain-004.md) | 工具链命令 | stm32-f4 | 批量编译与复现构建 | STM32F4 工具链命令速查表：批量编译与复现构建（STM32F429IGT6 · R02-004） |
| [r02-stm32-f4-toolchain-005.md](./r02-stm32-f4-toolchain-005.md) | 工具链命令 | stm32-f4 | 迁移后的工具链切换 | STM32F4 工具链命令速查表：迁移后的工具链切换（Discovery STM32F407G-DISC1 · R02-005） |
| [r02-stm32-f4-toolchain-006.md](./r02-stm32-f4-toolchain-006.md) | 工具链命令 | stm32-f4 | SDK 安装与版本检查 | STM32F4 工具链命令速查表：SDK 安装与版本检查（STM32F407VGT6 · R02-006） |
| [r02-stm32-f4-toolchain-007.md](./r02-stm32-f4-toolchain-007.md) | 工具链命令 | stm32-f4 | 目标芯片/板级选择 | STM32F4 工具链命令速查表：目标芯片/板级选择（STM32F405RGT6 · R02-007） |
| [r02-stm32-f4-toolchain-008.md](./r02-stm32-f4-toolchain-008.md) | 工具链命令 | stm32-f4 | 构建与编译命令 | STM32F4 工具链命令速查表：构建与编译命令（STM32F411CEU6 · R02-008） |
| [r02-stm32-f4-toolchain-009.md](./r02-stm32-f4-toolchain-009.md) | 工具链命令 | stm32-f4 | 烧录与下载命令 | STM32F4 工具链命令速查表：烧录与下载命令（STM32F429IGT6 · R02-009） |
| [r02-stm32-f4-error-001.md](./r02-stm32-f4-error-001.md) | 错误码 | stm32-f4 | HardFault/崩溃与栈溢出 | STM32F4 错误码速查表：HardFault/崩溃与栈溢出（STM32F407VGT6 · R02-001） |
| [r02-stm32-f4-error-002.md](./r02-stm32-f4-error-002.md) | 错误码 | stm32-f4 | GPIO 输出无效/引脚占用 | STM32F4 错误码速查表：GPIO 输出无效/引脚占用（STM32F405RGT6 · R02-002） |
| [r02-stm32-f4-error-003.md](./r02-stm32-f4-error-003.md) | 错误码 | stm32-f4 | 中断不进与中断风暴 | STM32F4 错误码速查表：中断不进与中断风暴（STM32F411CEU6 · R02-003） |
| [r02-stm32-f4-error-004.md](./r02-stm32-f4-error-004.md) | 错误码 | stm32-f4 | 定时器/PWM 无输出 | STM32F4 错误码速查表：定时器/PWM 无输出（STM32F429IGT6 · R02-004） |
| [r02-stm32-f4-error-005.md](./r02-stm32-f4-error-005.md) | 错误码 | stm32-f4 | 时钟/波特率偏差 | STM32F4 错误码速查表：时钟/波特率偏差（Discovery STM32F407G-DISC1 · R02-005） |
| [r02-stm32-f4-error-006.md](./r02-stm32-f4-error-006.md) | 错误码 | stm32-f4 | 低功耗无法唤醒/电流偏高 | STM32F4 错误码速查表：低功耗无法唤醒/电流偏高（STM32F407VGT6 · R02-006） |
| [r02-stm32-f4-error-007.md](./r02-stm32-f4-error-007.md) | 错误码 | stm32-f4 | 看门狗复位循环 | STM32F4 错误码速查表：看门狗复位循环（STM32F405RGT6 · R02-007） |
| [r02-stm32-f4-api-001.md](./r02-stm32-f4-api-001.md) | API 对照 | stm32-f4 | 低功耗进入与唤醒 API | STM32F4 API 对照速查表：低功耗进入与唤醒 API（STM32F407VGT6 · R02-001） |
| [r02-stm32-f4-api-002.md](./r02-stm32-f4-api-002.md) | API 对照 | stm32-f4 | 看门狗 API | STM32F4 API 对照速查表：看门狗 API（STM32F405RGT6 · R02-002） |
| [r02-stm32-f4-api-003.md](./r02-stm32-f4-api-003.md) | API 对照 | stm32-f4 | RTC/低功耗定时 API | STM32F4 API 对照速查表：RTC/低功耗定时 API（STM32F411CEU6 · R02-003） |
| [r02-stm32-f4-api-004.md](./r02-stm32-f4-api-004.md) | API 对照 | stm32-f4 | 外设时钟配置 API | STM32F4 API 对照速查表：外设时钟配置 API（STM32F429IGT6 · R02-004） |
| [r02-stm32-f4-api-005.md](./r02-stm32-f4-api-005.md) | API 对照 | stm32-f4 | GPIO 复用/引脚配置 API | STM32F4 API 对照速查表：GPIO 复用/引脚配置 API（Discovery STM32F407G-DISC1 · R02-005） |
| [r02-stm32-f4-api-006.md](./r02-stm32-f4-api-006.md) | API 对照 | stm32-f4 | 中断优先级/NVIC API | STM32F4 API 对照速查表：中断优先级/NVIC API（STM32F407VGT6 · R02-006） |
| [r02-stm32-f4-api-007.md](./r02-stm32-f4-api-007.md) | API 对照 | stm32-f4 | 延时/系统时基 API | STM32F4 API 对照速查表：延时/系统时基 API（STM32F405RGT6 · R02-007） |
| [r02-stm32-f4-api-008.md](./r02-stm32-f4-api-008.md) | API 对照 | stm32-f4 | ADC 触发定时器 API | STM32F4 API 对照速查表：ADC 触发定时器 API（STM32F411CEU6 · R02-008） |
| [r02-stm32-f4-porting-001.md](./r02-stm32-f4-porting-001.md) | 移植/验证 | stm32-f4 | 引脚复用与启动约束迁移 | STM32F4 移植/验证速查表：从 STM32G4 迁到 STM32F4——引脚复用与启动约束迁移（STM32G4 → STM32F4 · R02-001） |
| [r02-stm32-f4-porting-002.md](./r02-stm32-f4-porting-002.md) | 移植/验证 | stm32-f4 | RTOS/SDK 适配迁移 | STM32F4 移植/验证速查表：从 STM32L0 迁到 STM32F4——RTOS/SDK 适配迁移（STM32L0 → STM32F4 · R02-002） |
| [r02-stm32-f4-porting-003.md](./r02-stm32-f4-porting-003.md) | 移植/验证 | stm32-f4 | 调试引脚与烧录接口迁移 | STM32F4 移植/验证速查表：从 STM32WB/WL 迁到 STM32F4——调试引脚与烧录接口迁移（STM32WB/WL → STM32F4 · R02-003） |
| [r02-stm32-f4-porting-004.md](./r02-stm32-f4-porting-004.md) | 移植/验证 | stm32-f4 | RTC/低功耗定时迁移 | STM32F4 移植/验证速查表：从 STM32U0/U5 迁到 STM32F4——RTC/低功耗定时迁移（STM32U0/U5 → STM32F4 · R02-004） |
| [r02-stm32-f4-porting-005.md](./r02-stm32-f4-porting-005.md) | 移植/验证 | stm32-f4 | ADC/比较器迁移 | STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——ADC/比较器迁移（STM32L5 → STM32F4 · R02-005） |
| [r02-stm32-f7-pinout-001.md](./r02-stm32-f7-pinout-001.md) | 引脚映射 | stm32-f7 | GPIO 输入输出与上下拉 | STM32F7 引脚映射速查表：GPIO 输入输出与上下拉（STM32F746ZGT6 · R02-001） |
| [r02-stm32-f7-pinout-002.md](./r02-stm32-f7-pinout-002.md) | 引脚映射 | stm32-f7 | 中断引脚与边沿触发映射 | STM32F7 引脚映射速查表：中断引脚与边沿触发映射（STM32F767ZIT6 · R02-002） |
| [r02-stm32-f7-pinout-003.md](./r02-stm32-f7-pinout-003.md) | 引脚映射 | stm32-f7 | 定时器通道与 PWM 输出引脚 | STM32F7 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F722RET6 · R02-003） |
| [r02-stm32-f7-pinout-004.md](./r02-stm32-f7-pinout-004.md) | 引脚映射 | stm32-f7 | GPIO 复用 AF 与调试引脚 | STM32F7 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32F746G-DISCO · R02-004） |
| [r02-stm32-f7-pinout-005.md](./r02-stm32-f7-pinout-005.md) | 引脚映射 | stm32-f7 | 低功耗唤醒引脚 | STM32F7 引脚映射速查表：低功耗唤醒引脚（Nucleo-F767ZI · R02-005） |
| [r02-stm32-f7-pinout-006.md](./r02-stm32-f7-pinout-006.md) | 引脚映射 | stm32-f7 | 启动/Strapping 与复位引脚 | STM32F7 引脚映射速查表：启动/Strapping 与复位引脚（STM32F746ZGT6 · R02-006） |
| [r02-stm32-f7-pinout-007.md](./r02-stm32-f7-pinout-007.md) | 引脚映射 | stm32-f7 | ADC/模拟输入与参考电压 | STM32F7 引脚映射速查表：ADC/模拟输入与参考电压（STM32F767ZIT6 · R02-007） |
| [r02-stm32-f7-pinout-008.md](./r02-stm32-f7-pinout-008.md) | 引脚映射 | stm32-f7 | I2C/SPI/UART 复用引脚 | STM32F7 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32F722RET6 · R02-008） |
| [r02-stm32-f7-pinout-009.md](./r02-stm32-f7-pinout-009.md) | 引脚映射 | stm32-f7 | 板载 LED 与按键引脚 | STM32F7 引脚映射速查表：板载 LED 与按键引脚（STM32F746G-DISCO · R02-009） |
| [r02-stm32-f7-periph-001.md](./r02-stm32-f7-periph-001.md) | 外设/寄存器 | stm32-f7 | TIMx PWM 通道 CCMR/CCR/CCER | STM32F7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F746ZGT6 · R02-001） |
| [r02-stm32-f7-periph-002.md](./r02-stm32-f7-periph-002.md) | 外设/寄存器 | stm32-f7 | 高级定时器死区与刹车 BDTR | STM32F7 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F767ZIT6 · R02-002） |
| [r02-stm32-f7-periph-003.md](./r02-stm32-f7-periph-003.md) | 外设/寄存器 | stm32-f7 | 低功耗模式与唤醒寄存器 | STM32F7 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F722RET6 · R02-003） |
| [r02-stm32-f7-periph-004.md](./r02-stm32-f7-periph-004.md) | 外设/寄存器 | stm32-f7 | IWDG/WWDG 看门狗寄存器 | STM32F7 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32F746G-DISCO · R02-004） |
| [r02-stm32-f7-periph-005.md](./r02-stm32-f7-periph-005.md) | 外设/寄存器 | stm32-f7 | 外设时钟使能与复位 | STM32F7 外设/寄存器速查表：外设时钟使能与复位（Nucleo-F767ZI · R02-005） |
| [r02-stm32-f7-periph-006.md](./r02-stm32-f7-periph-006.md) | 外设/寄存器 | stm32-f7 | 引脚复用 AFR 寄存器 | STM32F7 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F746ZGT6 · R02-006） |
| [r02-stm32-f7-periph-007.md](./r02-stm32-f7-periph-007.md) | 外设/寄存器 | stm32-f7 | TIMx 输入捕获/编码器模式 | STM32F7 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F767ZIT6 · R02-007） |
| [r02-stm32-f7-periph-008.md](./r02-stm32-f7-periph-008.md) | 外设/寄存器 | stm32-f7 | ADC/比较器触发与采样寄存器 | STM32F7 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32F722RET6 · R02-008） |
| [r02-stm32-f7-periph-009.md](./r02-stm32-f7-periph-009.md) | 外设/寄存器 | stm32-f7 | RTC 唤醒定时器寄存器 | STM32F7 外设/寄存器速查表：RTC 唤醒定时器寄存器（STM32F746G-DISCO · R02-009） |
| [r02-stm32-f7-wiring-001.md](./r02-stm32-f7-wiring-001.md) | 模块接线 | stm32-f7 | 光敏/LDR 与 ADC 分压 | STM32F7 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F746ZGT6 · R02-001） |
| [r02-stm32-f7-wiring-002.md](./r02-stm32-f7-wiring-002.md) | 模块接线 | stm32-f7 | 1-Wire DS18B20 温度传感器 | STM32F7 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F767ZIT6 · R02-002） |
| [r02-stm32-f7-wiring-003.md](./r02-stm32-f7-wiring-003.md) | 模块接线 | stm32-f7 | 电机驱动 A4988/TB6612 | STM32F7 模块接线速查表：电机驱动 A4988/TB6612（STM32F722RET6 · R02-003） |
| [r02-stm32-f7-wiring-004.md](./r02-stm32-f7-wiring-004.md) | 模块接线 | stm32-f7 | 旋转编码器 + 定时器正交解码 | STM32F7 模块接线速查表：旋转编码器 + 定时器正交解码（STM32F746G-DISCO · R02-004） |
| [r02-stm32-f7-wiring-005.md](./r02-stm32-f7-wiring-005.md) | 模块接线 | stm32-f7 | 中断按键与低功耗唤醒 | STM32F7 模块接线速查表：中断按键与低功耗唤醒（Nucleo-F767ZI · R02-005） |
| [r02-stm32-f7-toolchain-001.md](./r02-stm32-f7-toolchain-001.md) | 工具链命令 | stm32-f7 | CMake/Kconfig 配置 | STM32F7 工具链命令速查表：CMake/Kconfig 配置（STM32F746ZGT6 · R02-001） |
| [r02-stm32-f7-toolchain-002.md](./r02-stm32-f7-toolchain-002.md) | 工具链命令 | stm32-f7 | OpenOCD/GDB 脚本 | STM32F7 工具链命令速查表：OpenOCD/GDB 脚本（STM32F767ZIT6 · R02-002） |
| [r02-stm32-f7-toolchain-003.md](./r02-stm32-f7-toolchain-003.md) | 工具链命令 | stm32-f7 | USB/串口设备权限排查 | STM32F7 工具链命令速查表：USB/串口设备权限排查（STM32F722RET6 · R02-003） |
| [r02-stm32-f7-toolchain-004.md](./r02-stm32-f7-toolchain-004.md) | 工具链命令 | stm32-f7 | 批量编译与复现构建 | STM32F7 工具链命令速查表：批量编译与复现构建（STM32F746G-DISCO · R02-004） |
| [r02-stm32-f7-toolchain-005.md](./r02-stm32-f7-toolchain-005.md) | 工具链命令 | stm32-f7 | 迁移后的工具链切换 | STM32F7 工具链命令速查表：迁移后的工具链切换（Nucleo-F767ZI · R02-005） |
| [r02-stm32-f7-toolchain-006.md](./r02-stm32-f7-toolchain-006.md) | 工具链命令 | stm32-f7 | SDK 安装与版本检查 | STM32F7 工具链命令速查表：SDK 安装与版本检查（STM32F746ZGT6 · R02-006） |
| [r02-stm32-f7-error-001.md](./r02-stm32-f7-error-001.md) | 错误码 | stm32-f7 | HardFault/崩溃与栈溢出 | STM32F7 错误码速查表：HardFault/崩溃与栈溢出（STM32F746ZGT6 · R02-001） |
| [r02-stm32-f7-error-002.md](./r02-stm32-f7-error-002.md) | 错误码 | stm32-f7 | GPIO 输出无效/引脚占用 | STM32F7 错误码速查表：GPIO 输出无效/引脚占用（STM32F767ZIT6 · R02-002） |
| [r02-stm32-f7-error-003.md](./r02-stm32-f7-error-003.md) | 错误码 | stm32-f7 | 中断不进与中断风暴 | STM32F7 错误码速查表：中断不进与中断风暴（STM32F722RET6 · R02-003） |
| [r02-stm32-f7-error-004.md](./r02-stm32-f7-error-004.md) | 错误码 | stm32-f7 | 定时器/PWM 无输出 | STM32F7 错误码速查表：定时器/PWM 无输出（STM32F746G-DISCO · R02-004） |
| [r02-stm32-f7-error-005.md](./r02-stm32-f7-error-005.md) | 错误码 | stm32-f7 | 时钟/波特率偏差 | STM32F7 错误码速查表：时钟/波特率偏差（Nucleo-F767ZI · R02-005） |
| [r02-stm32-f7-error-006.md](./r02-stm32-f7-error-006.md) | 错误码 | stm32-f7 | 低功耗无法唤醒/电流偏高 | STM32F7 错误码速查表：低功耗无法唤醒/电流偏高（STM32F746ZGT6 · R02-006） |
| [r02-stm32-f7-api-001.md](./r02-stm32-f7-api-001.md) | API 对照 | stm32-f7 | 低功耗进入与唤醒 API | STM32F7 API 对照速查表：低功耗进入与唤醒 API（STM32F746ZGT6 · R02-001） |
| [r02-stm32-f7-api-002.md](./r02-stm32-f7-api-002.md) | API 对照 | stm32-f7 | 看门狗 API | STM32F7 API 对照速查表：看门狗 API（STM32F767ZIT6 · R02-002） |
| [r02-stm32-f7-api-003.md](./r02-stm32-f7-api-003.md) | API 对照 | stm32-f7 | RTC/低功耗定时 API | STM32F7 API 对照速查表：RTC/低功耗定时 API（STM32F722RET6 · R02-003） |
| [r02-stm32-f7-api-004.md](./r02-stm32-f7-api-004.md) | API 对照 | stm32-f7 | 外设时钟配置 API | STM32F7 API 对照速查表：外设时钟配置 API（STM32F746G-DISCO · R02-004） |
| [r02-stm32-f7-api-005.md](./r02-stm32-f7-api-005.md) | API 对照 | stm32-f7 | GPIO 复用/引脚配置 API | STM32F7 API 对照速查表：GPIO 复用/引脚配置 API（Nucleo-F767ZI · R02-005） |
| [r02-stm32-f7-api-006.md](./r02-stm32-f7-api-006.md) | API 对照 | stm32-f7 | 中断优先级/NVIC API | STM32F7 API 对照速查表：中断优先级/NVIC API（STM32F746ZGT6 · R02-006） |
| [r02-stm32-f7-porting-001.md](./r02-stm32-f7-porting-001.md) | 移植/验证 | stm32-f7 | 引脚复用与启动约束迁移 | STM32F7 移植/验证速查表：从 STM32F0 迁到 STM32F7——引脚复用与启动约束迁移（STM32F0 → STM32F7 · R02-001） |
| [r02-stm32-f7-porting-002.md](./r02-stm32-f7-porting-002.md) | 移植/验证 | stm32-f7 | RTOS/SDK 适配迁移 | STM32F7 移植/验证速查表：从 STM32U0/U5 迁到 STM32F7——RTOS/SDK 适配迁移（STM32U0/U5 → STM32F7 · R02-002） |
| [r02-stm32-f7-porting-003.md](./r02-stm32-f7-porting-003.md) | 移植/验证 | stm32-f7 | 调试引脚与烧录接口迁移 | STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——调试引脚与烧录接口迁移（STM32F2 → STM32F7 · R02-003） |
| [r02-stm32-f7-porting-004.md](./r02-stm32-f7-porting-004.md) | 移植/验证 | stm32-f7 | RTC/低功耗定时迁移 | STM32F7 移植/验证速查表：从 STM32H7 迁到 STM32F7——RTC/低功耗定时迁移（STM32H7 → STM32F7 · R02-004） |
| [r02-stm32-g0-pinout-001.md](./r02-stm32-g0-pinout-001.md) | 引脚映射 | stm32-g0 | GPIO 输入输出与上下拉 | STM32G0 引脚映射速查表：GPIO 输入输出与上下拉（STM32G030F6P6 · R02-001） |
| [r02-stm32-g0-pinout-002.md](./r02-stm32-g0-pinout-002.md) | 引脚映射 | stm32-g0 | 中断引脚与边沿触发映射 | STM32G0 引脚映射速查表：中断引脚与边沿触发映射（STM32G071RBT6 · R02-002） |
| [r02-stm32-g0-pinout-003.md](./r02-stm32-g0-pinout-003.md) | 引脚映射 | stm32-g0 | 定时器通道与 PWM 输出引脚 | STM32G0 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32G0B1RET6 · R02-003） |
| [r02-stm32-g0-pinout-004.md](./r02-stm32-g0-pinout-004.md) | 引脚映射 | stm32-g0 | GPIO 复用 AF 与调试引脚 | STM32G0 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-G071RB · R02-004） |
| [r02-stm32-g0-pinout-005.md](./r02-stm32-g0-pinout-005.md) | 引脚映射 | stm32-g0 | 低功耗唤醒引脚 | STM32G0 引脚映射速查表：低功耗唤醒引脚（STM32G031K8T6 · R02-005） |
| [r02-stm32-g0-pinout-006.md](./r02-stm32-g0-pinout-006.md) | 引脚映射 | stm32-g0 | 启动/Strapping 与复位引脚 | STM32G0 引脚映射速查表：启动/Strapping 与复位引脚（STM32G030F6P6 · R02-006） |
| [r02-stm32-g0-pinout-007.md](./r02-stm32-g0-pinout-007.md) | 引脚映射 | stm32-g0 | ADC/模拟输入与参考电压 | STM32G0 引脚映射速查表：ADC/模拟输入与参考电压（STM32G071RBT6 · R02-007） |
| [r02-stm32-g0-pinout-008.md](./r02-stm32-g0-pinout-008.md) | 引脚映射 | stm32-g0 | I2C/SPI/UART 复用引脚 | STM32G0 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32G0B1RET6 · R02-008） |
| [r02-stm32-g0-periph-001.md](./r02-stm32-g0-periph-001.md) | 外设/寄存器 | stm32-g0 | TIMx PWM 通道 CCMR/CCR/CCER | STM32G0 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32G030F6P6 · R02-001） |
| [r02-stm32-g0-periph-002.md](./r02-stm32-g0-periph-002.md) | 外设/寄存器 | stm32-g0 | 高级定时器死区与刹车 BDTR | STM32G0 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32G071RBT6 · R02-002） |
| [r02-stm32-g0-periph-003.md](./r02-stm32-g0-periph-003.md) | 外设/寄存器 | stm32-g0 | 低功耗模式与唤醒寄存器 | STM32G0 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32G0B1RET6 · R02-003） |
| [r02-stm32-g0-periph-004.md](./r02-stm32-g0-periph-004.md) | 外设/寄存器 | stm32-g0 | IWDG/WWDG 看门狗寄存器 | STM32G0 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-G071RB · R02-004） |
| [r02-stm32-g0-periph-005.md](./r02-stm32-g0-periph-005.md) | 外设/寄存器 | stm32-g0 | 外设时钟使能与复位 | STM32G0 外设/寄存器速查表：外设时钟使能与复位（STM32G031K8T6 · R02-005） |
| [r02-stm32-g0-periph-006.md](./r02-stm32-g0-periph-006.md) | 外设/寄存器 | stm32-g0 | 引脚复用 AFR 寄存器 | STM32G0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32G030F6P6 · R02-006） |
| [r02-stm32-g0-periph-007.md](./r02-stm32-g0-periph-007.md) | 外设/寄存器 | stm32-g0 | TIMx 输入捕获/编码器模式 | STM32G0 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32G071RBT6 · R02-007） |
| [r02-stm32-g0-periph-008.md](./r02-stm32-g0-periph-008.md) | 外设/寄存器 | stm32-g0 | ADC/比较器触发与采样寄存器 | STM32G0 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32G0B1RET6 · R02-008） |
| [r02-stm32-g0-wiring-001.md](./r02-stm32-g0-wiring-001.md) | 模块接线 | stm32-g0 | 光敏/LDR 与 ADC 分压 | STM32G0 模块接线速查表：光敏/LDR 与 ADC 分压（STM32G030F6P6 · R02-001） |
| [r02-stm32-g0-wiring-002.md](./r02-stm32-g0-wiring-002.md) | 模块接线 | stm32-g0 | 1-Wire DS18B20 温度传感器 | STM32G0 模块接线速查表：1-Wire DS18B20 温度传感器（STM32G071RBT6 · R02-002） |
| [r02-stm32-g0-wiring-003.md](./r02-stm32-g0-wiring-003.md) | 模块接线 | stm32-g0 | 电机驱动 A4988/TB6612 | STM32G0 模块接线速查表：电机驱动 A4988/TB6612（STM32G0B1RET6 · R02-003） |
| [r02-stm32-g0-wiring-004.md](./r02-stm32-g0-wiring-004.md) | 模块接线 | stm32-g0 | 旋转编码器 + 定时器正交解码 | STM32G0 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-G071RB · R02-004） |
| [r02-stm32-g0-wiring-005.md](./r02-stm32-g0-wiring-005.md) | 模块接线 | stm32-g0 | 中断按键与低功耗唤醒 | STM32G0 模块接线速查表：中断按键与低功耗唤醒（STM32G031K8T6 · R02-005） |
| [r02-stm32-g0-toolchain-001.md](./r02-stm32-g0-toolchain-001.md) | 工具链命令 | stm32-g0 | CMake/Kconfig 配置 | STM32G0 工具链命令速查表：CMake/Kconfig 配置（STM32G030F6P6 · R02-001） |
| [r02-stm32-g0-toolchain-002.md](./r02-stm32-g0-toolchain-002.md) | 工具链命令 | stm32-g0 | OpenOCD/GDB 脚本 | STM32G0 工具链命令速查表：OpenOCD/GDB 脚本（STM32G071RBT6 · R02-002） |
| [r02-stm32-g0-toolchain-003.md](./r02-stm32-g0-toolchain-003.md) | 工具链命令 | stm32-g0 | USB/串口设备权限排查 | STM32G0 工具链命令速查表：USB/串口设备权限排查（STM32G0B1RET6 · R02-003） |
| [r02-stm32-g0-toolchain-004.md](./r02-stm32-g0-toolchain-004.md) | 工具链命令 | stm32-g0 | 批量编译与复现构建 | STM32G0 工具链命令速查表：批量编译与复现构建（Nucleo-G071RB · R02-004） |
| [r02-stm32-g0-toolchain-005.md](./r02-stm32-g0-toolchain-005.md) | 工具链命令 | stm32-g0 | 迁移后的工具链切换 | STM32G0 工具链命令速查表：迁移后的工具链切换（STM32G031K8T6 · R02-005） |
| [r02-stm32-g0-toolchain-006.md](./r02-stm32-g0-toolchain-006.md) | 工具链命令 | stm32-g0 | SDK 安装与版本检查 | STM32G0 工具链命令速查表：SDK 安装与版本检查（STM32G030F6P6 · R02-006） |
| [r02-stm32-g0-error-001.md](./r02-stm32-g0-error-001.md) | 错误码 | stm32-g0 | HardFault/崩溃与栈溢出 | STM32G0 错误码速查表：HardFault/崩溃与栈溢出（STM32G030F6P6 · R02-001） |
| [r02-stm32-g0-error-002.md](./r02-stm32-g0-error-002.md) | 错误码 | stm32-g0 | GPIO 输出无效/引脚占用 | STM32G0 错误码速查表：GPIO 输出无效/引脚占用（STM32G071RBT6 · R02-002） |
| [r02-stm32-g0-error-003.md](./r02-stm32-g0-error-003.md) | 错误码 | stm32-g0 | 中断不进与中断风暴 | STM32G0 错误码速查表：中断不进与中断风暴（STM32G0B1RET6 · R02-003） |
| [r02-stm32-g0-error-004.md](./r02-stm32-g0-error-004.md) | 错误码 | stm32-g0 | 定时器/PWM 无输出 | STM32G0 错误码速查表：定时器/PWM 无输出（Nucleo-G071RB · R02-004） |
| [r02-stm32-g0-error-005.md](./r02-stm32-g0-error-005.md) | 错误码 | stm32-g0 | 时钟/波特率偏差 | STM32G0 错误码速查表：时钟/波特率偏差（STM32G031K8T6 · R02-005） |
| [r02-stm32-g0-api-001.md](./r02-stm32-g0-api-001.md) | API 对照 | stm32-g0 | 低功耗进入与唤醒 API | STM32G0 API 对照速查表：低功耗进入与唤醒 API（STM32G030F6P6 · R02-001） |
| [r02-stm32-g0-api-002.md](./r02-stm32-g0-api-002.md) | API 对照 | stm32-g0 | 看门狗 API | STM32G0 API 对照速查表：看门狗 API（STM32G071RBT6 · R02-002） |
| [r02-stm32-g0-api-003.md](./r02-stm32-g0-api-003.md) | API 对照 | stm32-g0 | RTC/低功耗定时 API | STM32G0 API 对照速查表：RTC/低功耗定时 API（STM32G0B1RET6 · R02-003） |
| [r02-stm32-g0-api-004.md](./r02-stm32-g0-api-004.md) | API 对照 | stm32-g0 | 外设时钟配置 API | STM32G0 API 对照速查表：外设时钟配置 API（Nucleo-G071RB · R02-004） |
| [r02-stm32-g0-api-005.md](./r02-stm32-g0-api-005.md) | API 对照 | stm32-g0 | GPIO 复用/引脚配置 API | STM32G0 API 对照速查表：GPIO 复用/引脚配置 API（STM32G031K8T6 · R02-005） |
| [r02-stm32-g0-porting-001.md](./r02-stm32-g0-porting-001.md) | 移植/验证 | stm32-g0 | 引脚复用与启动约束迁移 | STM32G0 移植/验证速查表：从 STM32U0/U5 迁到 STM32G0——引脚复用与启动约束迁移（STM32U0/U5 → STM32G0 · R02-001） |
| [r02-stm32-g0-porting-002.md](./r02-stm32-g0-porting-002.md) | 移植/验证 | stm32-g0 | RTOS/SDK 适配迁移 | STM32G0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G0——RTOS/SDK 适配迁移（STM32L4/L4+ → STM32G0 · R02-002） |
| [r02-stm32-g0-porting-003.md](./r02-stm32-g0-porting-003.md) | 移植/验证 | stm32-g0 | 调试引脚与烧录接口迁移 | STM32G0 移植/验证速查表：从 STM32H5 迁到 STM32G0——调试引脚与烧录接口迁移（STM32H5 → STM32G0 · R02-003） |
| [r02-stm32-g4-pinout-001.md](./r02-stm32-g4-pinout-001.md) | 引脚映射 | stm32-g4 | GPIO 输入输出与上下拉 | STM32G4 引脚映射速查表：GPIO 输入输出与上下拉（STM32G431CBU6 · R02-001） |
| [r02-stm32-g4-pinout-002.md](./r02-stm32-g4-pinout-002.md) | 引脚映射 | stm32-g4 | 中断引脚与边沿触发映射 | STM32G4 引脚映射速查表：中断引脚与边沿触发映射（STM32G474RET6 · R02-002） |
| [r02-stm32-g4-pinout-003.md](./r02-stm32-g4-pinout-003.md) | 引脚映射 | stm32-g4 | 定时器通道与 PWM 输出引脚 | STM32G4 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32G474QET6 · R02-003） |
| [r02-stm32-g4-pinout-004.md](./r02-stm32-g4-pinout-004.md) | 引脚映射 | stm32-g4 | GPIO 复用 AF 与调试引脚 | STM32G4 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-G474RE · R02-004） |
| [r02-stm32-g4-pinout-005.md](./r02-stm32-g4-pinout-005.md) | 引脚映射 | stm32-g4 | 低功耗唤醒引脚 | STM32G4 引脚映射速查表：低功耗唤醒引脚（STM32G431RBT6 · R02-005） |
| [r02-stm32-g4-pinout-006.md](./r02-stm32-g4-pinout-006.md) | 引脚映射 | stm32-g4 | 启动/Strapping 与复位引脚 | STM32G4 引脚映射速查表：启动/Strapping 与复位引脚（STM32G431CBU6 · R02-006） |
| [r02-stm32-g4-pinout-007.md](./r02-stm32-g4-pinout-007.md) | 引脚映射 | stm32-g4 | ADC/模拟输入与参考电压 | STM32G4 引脚映射速查表：ADC/模拟输入与参考电压（STM32G474RET6 · R02-007） |
| [r02-stm32-g4-pinout-008.md](./r02-stm32-g4-pinout-008.md) | 引脚映射 | stm32-g4 | I2C/SPI/UART 复用引脚 | STM32G4 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32G474QET6 · R02-008） |
| [r02-stm32-g4-pinout-009.md](./r02-stm32-g4-pinout-009.md) | 引脚映射 | stm32-g4 | 板载 LED 与按键引脚 | STM32G4 引脚映射速查表：板载 LED 与按键引脚（Nucleo-G474RE · R02-009） |
| [r02-stm32-g4-pinout-010.md](./r02-stm32-g4-pinout-010.md) | 引脚映射 | stm32-g4 | 电源、地与去耦引脚 | STM32G4 引脚映射速查表：电源、地与去耦引脚（STM32G431RBT6 · R02-010） |
| [r02-stm32-g4-periph-001.md](./r02-stm32-g4-periph-001.md) | 外设/寄存器 | stm32-g4 | TIMx PWM 通道 CCMR/CCR/CCER | STM32G4 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32G431CBU6 · R02-001） |
| [r02-stm32-g4-periph-002.md](./r02-stm32-g4-periph-002.md) | 外设/寄存器 | stm32-g4 | 高级定时器死区与刹车 BDTR | STM32G4 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32G474RET6 · R02-002） |
| [r02-stm32-g4-periph-003.md](./r02-stm32-g4-periph-003.md) | 外设/寄存器 | stm32-g4 | 低功耗模式与唤醒寄存器 | STM32G4 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32G474QET6 · R02-003） |
| [r02-stm32-g4-periph-004.md](./r02-stm32-g4-periph-004.md) | 外设/寄存器 | stm32-g4 | IWDG/WWDG 看门狗寄存器 | STM32G4 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-G474RE · R02-004） |
| [r02-stm32-g4-periph-005.md](./r02-stm32-g4-periph-005.md) | 外设/寄存器 | stm32-g4 | 外设时钟使能与复位 | STM32G4 外设/寄存器速查表：外设时钟使能与复位（STM32G431RBT6 · R02-005） |
| [r02-stm32-g4-periph-006.md](./r02-stm32-g4-periph-006.md) | 外设/寄存器 | stm32-g4 | 引脚复用 AFR 寄存器 | STM32G4 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32G431CBU6 · R02-006） |
| [r02-stm32-g4-periph-007.md](./r02-stm32-g4-periph-007.md) | 外设/寄存器 | stm32-g4 | TIMx 输入捕获/编码器模式 | STM32G4 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32G474RET6 · R02-007） |
| [r02-stm32-g4-periph-008.md](./r02-stm32-g4-periph-008.md) | 外设/寄存器 | stm32-g4 | ADC/比较器触发与采样寄存器 | STM32G4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32G474QET6 · R02-008） |
| [r02-stm32-g4-periph-009.md](./r02-stm32-g4-periph-009.md) | 外设/寄存器 | stm32-g4 | RTC 唤醒定时器寄存器 | STM32G4 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-G474RE · R02-009） |
| [r02-stm32-g4-periph-010.md](./r02-stm32-g4-periph-010.md) | 外设/寄存器 | stm32-g4 | DMA 与 TIMx 更新/CC 事件联动 | STM32G4 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（STM32G431RBT6 · R02-010） |
| [r02-stm32-g4-wiring-001.md](./r02-stm32-g4-wiring-001.md) | 模块接线 | stm32-g4 | 光敏/LDR 与 ADC 分压 | STM32G4 模块接线速查表：光敏/LDR 与 ADC 分压（STM32G431CBU6 · R02-001） |
| [r02-stm32-g4-wiring-002.md](./r02-stm32-g4-wiring-002.md) | 模块接线 | stm32-g4 | 1-Wire DS18B20 温度传感器 | STM32G4 模块接线速查表：1-Wire DS18B20 温度传感器（STM32G474RET6 · R02-002） |
| [r02-stm32-g4-wiring-003.md](./r02-stm32-g4-wiring-003.md) | 模块接线 | stm32-g4 | 电机驱动 A4988/TB6612 | STM32G4 模块接线速查表：电机驱动 A4988/TB6612（STM32G474QET6 · R02-003） |
| [r02-stm32-g4-wiring-004.md](./r02-stm32-g4-wiring-004.md) | 模块接线 | stm32-g4 | 旋转编码器 + 定时器正交解码 | STM32G4 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-G474RE · R02-004） |
| [r02-stm32-g4-wiring-005.md](./r02-stm32-g4-wiring-005.md) | 模块接线 | stm32-g4 | 中断按键与低功耗唤醒 | STM32G4 模块接线速查表：中断按键与低功耗唤醒（STM32G431RBT6 · R02-005） |
| [r02-stm32-g4-wiring-006.md](./r02-stm32-g4-wiring-006.md) | 模块接线 | stm32-g4 | 多模块共地与电源分配 | STM32G4 模块接线速查表：多模块共地与电源分配（STM32G431CBU6 · R02-006） |
| [r02-stm32-g4-toolchain-001.md](./r02-stm32-g4-toolchain-001.md) | 工具链命令 | stm32-g4 | CMake/Kconfig 配置 | STM32G4 工具链命令速查表：CMake/Kconfig 配置（STM32G431CBU6 · R02-001） |
| [r02-stm32-g4-toolchain-002.md](./r02-stm32-g4-toolchain-002.md) | 工具链命令 | stm32-g4 | OpenOCD/GDB 脚本 | STM32G4 工具链命令速查表：OpenOCD/GDB 脚本（STM32G474RET6 · R02-002） |
| [r02-stm32-g4-toolchain-003.md](./r02-stm32-g4-toolchain-003.md) | 工具链命令 | stm32-g4 | USB/串口设备权限排查 | STM32G4 工具链命令速查表：USB/串口设备权限排查（STM32G474QET6 · R02-003） |
| [r02-stm32-g4-toolchain-004.md](./r02-stm32-g4-toolchain-004.md) | 工具链命令 | stm32-g4 | 批量编译与复现构建 | STM32G4 工具链命令速查表：批量编译与复现构建（Nucleo-G474RE · R02-004） |
| [r02-stm32-g4-toolchain-005.md](./r02-stm32-g4-toolchain-005.md) | 工具链命令 | stm32-g4 | 迁移后的工具链切换 | STM32G4 工具链命令速查表：迁移后的工具链切换（STM32G431RBT6 · R02-005） |
| [r02-stm32-g4-toolchain-006.md](./r02-stm32-g4-toolchain-006.md) | 工具链命令 | stm32-g4 | SDK 安装与版本检查 | STM32G4 工具链命令速查表：SDK 安装与版本检查（STM32G431CBU6 · R02-006） |
| [r02-stm32-g4-toolchain-007.md](./r02-stm32-g4-toolchain-007.md) | 工具链命令 | stm32-g4 | 目标芯片/板级选择 | STM32G4 工具链命令速查表：目标芯片/板级选择（STM32G474RET6 · R02-007） |
| [r02-stm32-g4-error-001.md](./r02-stm32-g4-error-001.md) | 错误码 | stm32-g4 | HardFault/崩溃与栈溢出 | STM32G4 错误码速查表：HardFault/崩溃与栈溢出（STM32G431CBU6 · R02-001） |
| [r02-stm32-g4-error-002.md](./r02-stm32-g4-error-002.md) | 错误码 | stm32-g4 | GPIO 输出无效/引脚占用 | STM32G4 错误码速查表：GPIO 输出无效/引脚占用（STM32G474RET6 · R02-002） |
| [r02-stm32-g4-error-003.md](./r02-stm32-g4-error-003.md) | 错误码 | stm32-g4 | 中断不进与中断风暴 | STM32G4 错误码速查表：中断不进与中断风暴（STM32G474QET6 · R02-003） |
| [r02-stm32-g4-error-004.md](./r02-stm32-g4-error-004.md) | 错误码 | stm32-g4 | 定时器/PWM 无输出 | STM32G4 错误码速查表：定时器/PWM 无输出（Nucleo-G474RE · R02-004） |
| [r02-stm32-g4-error-005.md](./r02-stm32-g4-error-005.md) | 错误码 | stm32-g4 | 时钟/波特率偏差 | STM32G4 错误码速查表：时钟/波特率偏差（STM32G431RBT6 · R02-005） |
| [r02-stm32-g4-error-006.md](./r02-stm32-g4-error-006.md) | 错误码 | stm32-g4 | 低功耗无法唤醒/电流偏高 | STM32G4 错误码速查表：低功耗无法唤醒/电流偏高（STM32G431CBU6 · R02-006） |
| [r02-stm32-g4-error-007.md](./r02-stm32-g4-error-007.md) | 错误码 | stm32-g4 | 看门狗复位循环 | STM32G4 错误码速查表：看门狗复位循环（STM32G474RET6 · R02-007） |
| [r02-stm32-g4-api-001.md](./r02-stm32-g4-api-001.md) | API 对照 | stm32-g4 | 低功耗进入与唤醒 API | STM32G4 API 对照速查表：低功耗进入与唤醒 API（STM32G431CBU6 · R02-001） |
| [r02-stm32-g4-api-002.md](./r02-stm32-g4-api-002.md) | API 对照 | stm32-g4 | 看门狗 API | STM32G4 API 对照速查表：看门狗 API（STM32G474RET6 · R02-002） |
| [r02-stm32-g4-api-003.md](./r02-stm32-g4-api-003.md) | API 对照 | stm32-g4 | RTC/低功耗定时 API | STM32G4 API 对照速查表：RTC/低功耗定时 API（STM32G474QET6 · R02-003） |
| [r02-stm32-g4-api-004.md](./r02-stm32-g4-api-004.md) | API 对照 | stm32-g4 | 外设时钟配置 API | STM32G4 API 对照速查表：外设时钟配置 API（Nucleo-G474RE · R02-004） |
| [r02-stm32-g4-api-005.md](./r02-stm32-g4-api-005.md) | API 对照 | stm32-g4 | GPIO 复用/引脚配置 API | STM32G4 API 对照速查表：GPIO 复用/引脚配置 API（STM32G431RBT6 · R02-005） |
| [r02-stm32-g4-api-006.md](./r02-stm32-g4-api-006.md) | API 对照 | stm32-g4 | 中断优先级/NVIC API | STM32G4 API 对照速查表：中断优先级/NVIC API（STM32G431CBU6 · R02-006） |
| [r02-stm32-g4-porting-001.md](./r02-stm32-g4-porting-001.md) | 移植/验证 | stm32-g4 | 引脚复用与启动约束迁移 | STM32G4 移植/验证速查表：从 STM32F2 迁到 STM32G4——引脚复用与启动约束迁移（STM32F2 → STM32G4 · R02-001） |
| [r02-stm32-g4-porting-002.md](./r02-stm32-g4-porting-002.md) | 移植/验证 | stm32-g4 | RTOS/SDK 适配迁移 | STM32G4 移植/验证速查表：从 STM32F7 迁到 STM32G4——RTOS/SDK 适配迁移（STM32F7 → STM32G4 · R02-002） |
| [r02-stm32-g4-porting-003.md](./r02-stm32-g4-porting-003.md) | 移植/验证 | stm32-g4 | 调试引脚与烧录接口迁移 | STM32G4 移植/验证速查表：从 STM32F3 迁到 STM32G4——调试引脚与烧录接口迁移（STM32F3 → STM32G4 · R02-003） |
| [r02-stm32-g4-porting-004.md](./r02-stm32-g4-porting-004.md) | 移植/验证 | stm32-g4 | RTC/低功耗定时迁移 | STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——RTC/低功耗定时迁移（STM32MP1 → STM32G4 · R02-004） |
| [r02-stm32-h5-pinout-001.md](./r02-stm32-h5-pinout-001.md) | 引脚映射 | stm32-h5 | GPIO 输入输出与上下拉 | STM32H5 引脚映射速查表：GPIO 输入输出与上下拉（STM32H563ZIT6 · R02-001） |
| [r02-stm32-h5-pinout-002.md](./r02-stm32-h5-pinout-002.md) | 引脚映射 | stm32-h5 | 中断引脚与边沿触发映射 | STM32H5 引脚映射速查表：中断引脚与边沿触发映射（STM32H503CBT6 · R02-002） |
| [r02-stm32-h5-pinout-003.md](./r02-stm32-h5-pinout-003.md) | 引脚映射 | stm32-h5 | 定时器通道与 PWM 输出引脚 | STM32H5 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32H562RGT6 · R02-003） |
| [r02-stm32-h5-pinout-004.md](./r02-stm32-h5-pinout-004.md) | 引脚映射 | stm32-h5 | GPIO 复用 AF 与调试引脚 | STM32H5 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-H563ZI · R02-004） |
| [r02-stm32-h5-pinout-005.md](./r02-stm32-h5-pinout-005.md) | 引脚映射 | stm32-h5 | 低功耗唤醒引脚 | STM32H5 引脚映射速查表：低功耗唤醒引脚（STM32H533RET6 · R02-005） |
| [r02-stm32-h5-pinout-006.md](./r02-stm32-h5-pinout-006.md) | 引脚映射 | stm32-h5 | 启动/Strapping 与复位引脚 | STM32H5 引脚映射速查表：启动/Strapping 与复位引脚（STM32H563ZIT6 · R02-006） |
| [r02-stm32-h5-pinout-007.md](./r02-stm32-h5-pinout-007.md) | 引脚映射 | stm32-h5 | ADC/模拟输入与参考电压 | STM32H5 引脚映射速查表：ADC/模拟输入与参考电压（STM32H503CBT6 · R02-007） |
| [r02-stm32-h5-periph-001.md](./r02-stm32-h5-periph-001.md) | 外设/寄存器 | stm32-h5 | TIMx PWM 通道 CCMR/CCR/CCER | STM32H5 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32H563ZIT6 · R02-001） |
| [r02-stm32-h5-periph-002.md](./r02-stm32-h5-periph-002.md) | 外设/寄存器 | stm32-h5 | 高级定时器死区与刹车 BDTR | STM32H5 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32H503CBT6 · R02-002） |
| [r02-stm32-h5-periph-003.md](./r02-stm32-h5-periph-003.md) | 外设/寄存器 | stm32-h5 | 低功耗模式与唤醒寄存器 | STM32H5 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32H562RGT6 · R02-003） |
| [r02-stm32-h5-periph-004.md](./r02-stm32-h5-periph-004.md) | 外设/寄存器 | stm32-h5 | IWDG/WWDG 看门狗寄存器 | STM32H5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-H563ZI · R02-004） |
| [r02-stm32-h5-periph-005.md](./r02-stm32-h5-periph-005.md) | 外设/寄存器 | stm32-h5 | 外设时钟使能与复位 | STM32H5 外设/寄存器速查表：外设时钟使能与复位（STM32H533RET6 · R02-005） |
| [r02-stm32-h5-periph-006.md](./r02-stm32-h5-periph-006.md) | 外设/寄存器 | stm32-h5 | 引脚复用 AFR 寄存器 | STM32H5 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32H563ZIT6 · R02-006） |
| [r02-stm32-h5-periph-007.md](./r02-stm32-h5-periph-007.md) | 外设/寄存器 | stm32-h5 | TIMx 输入捕获/编码器模式 | STM32H5 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32H503CBT6 · R02-007） |
| [r02-stm32-h5-wiring-001.md](./r02-stm32-h5-wiring-001.md) | 模块接线 | stm32-h5 | 光敏/LDR 与 ADC 分压 | STM32H5 模块接线速查表：光敏/LDR 与 ADC 分压（STM32H563ZIT6 · R02-001） |
| [r02-stm32-h5-wiring-002.md](./r02-stm32-h5-wiring-002.md) | 模块接线 | stm32-h5 | 1-Wire DS18B20 温度传感器 | STM32H5 模块接线速查表：1-Wire DS18B20 温度传感器（STM32H503CBT6 · R02-002） |
| [r02-stm32-h5-wiring-003.md](./r02-stm32-h5-wiring-003.md) | 模块接线 | stm32-h5 | 电机驱动 A4988/TB6612 | STM32H5 模块接线速查表：电机驱动 A4988/TB6612（STM32H562RGT6 · R02-003） |
| [r02-stm32-h5-wiring-004.md](./r02-stm32-h5-wiring-004.md) | 模块接线 | stm32-h5 | 旋转编码器 + 定时器正交解码 | STM32H5 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-H563ZI · R02-004） |
| [r02-stm32-h5-toolchain-001.md](./r02-stm32-h5-toolchain-001.md) | 工具链命令 | stm32-h5 | CMake/Kconfig 配置 | STM32H5 工具链命令速查表：CMake/Kconfig 配置（STM32H563ZIT6 · R02-001） |
| [r02-stm32-h5-toolchain-002.md](./r02-stm32-h5-toolchain-002.md) | 工具链命令 | stm32-h5 | OpenOCD/GDB 脚本 | STM32H5 工具链命令速查表：OpenOCD/GDB 脚本（STM32H503CBT6 · R02-002） |
| [r02-stm32-h5-toolchain-003.md](./r02-stm32-h5-toolchain-003.md) | 工具链命令 | stm32-h5 | USB/串口设备权限排查 | STM32H5 工具链命令速查表：USB/串口设备权限排查（STM32H562RGT6 · R02-003） |
| [r02-stm32-h5-toolchain-004.md](./r02-stm32-h5-toolchain-004.md) | 工具链命令 | stm32-h5 | 批量编译与复现构建 | STM32H5 工具链命令速查表：批量编译与复现构建（Nucleo-H563ZI · R02-004） |
| [r02-stm32-h5-toolchain-005.md](./r02-stm32-h5-toolchain-005.md) | 工具链命令 | stm32-h5 | 迁移后的工具链切换 | STM32H5 工具链命令速查表：迁移后的工具链切换（STM32H533RET6 · R02-005） |
| [r02-stm32-h5-error-001.md](./r02-stm32-h5-error-001.md) | 错误码 | stm32-h5 | HardFault/崩溃与栈溢出 | STM32H5 错误码速查表：HardFault/崩溃与栈溢出（STM32H563ZIT6 · R02-001） |
| [r02-stm32-h5-error-002.md](./r02-stm32-h5-error-002.md) | 错误码 | stm32-h5 | GPIO 输出无效/引脚占用 | STM32H5 错误码速查表：GPIO 输出无效/引脚占用（STM32H503CBT6 · R02-002） |
| [r02-stm32-h5-error-003.md](./r02-stm32-h5-error-003.md) | 错误码 | stm32-h5 | 中断不进与中断风暴 | STM32H5 错误码速查表：中断不进与中断风暴（STM32H562RGT6 · R02-003） |
| [r02-stm32-h5-error-004.md](./r02-stm32-h5-error-004.md) | 错误码 | stm32-h5 | 定时器/PWM 无输出 | STM32H5 错误码速查表：定时器/PWM 无输出（Nucleo-H563ZI · R02-004） |
| [r02-stm32-h5-api-001.md](./r02-stm32-h5-api-001.md) | API 对照 | stm32-h5 | 低功耗进入与唤醒 API | STM32H5 API 对照速查表：低功耗进入与唤醒 API（STM32H563ZIT6 · R02-001） |
| [r02-stm32-h5-api-002.md](./r02-stm32-h5-api-002.md) | API 对照 | stm32-h5 | 看门狗 API | STM32H5 API 对照速查表：看门狗 API（STM32H503CBT6 · R02-002） |
| [r02-stm32-h5-api-003.md](./r02-stm32-h5-api-003.md) | API 对照 | stm32-h5 | RTC/低功耗定时 API | STM32H5 API 对照速查表：RTC/低功耗定时 API（STM32H562RGT6 · R02-003） |
| [r02-stm32-h5-api-004.md](./r02-stm32-h5-api-004.md) | API 对照 | stm32-h5 | 外设时钟配置 API | STM32H5 API 对照速查表：外设时钟配置 API（Nucleo-H563ZI · R02-004） |
| [r02-stm32-h5-api-005.md](./r02-stm32-h5-api-005.md) | API 对照 | stm32-h5 | GPIO 复用/引脚配置 API | STM32H5 API 对照速查表：GPIO 复用/引脚配置 API（STM32H533RET6 · R02-005） |
| [r02-stm32-h5-porting-001.md](./r02-stm32-h5-porting-001.md) | 移植/验证 | stm32-h5 | 引脚复用与启动约束迁移 | STM32H5 移植/验证速查表：从 STM32L1 迁到 STM32H5——引脚复用与启动约束迁移（STM32L1 → STM32H5 · R02-001） |
| [r02-stm32-h5-porting-002.md](./r02-stm32-h5-porting-002.md) | 移植/验证 | stm32-h5 | RTOS/SDK 适配迁移 | STM32H5 移植/验证速查表：从 STM32U0/U5 迁到 STM32H5——RTOS/SDK 适配迁移（STM32U0/U5 → STM32H5 · R02-002） |
| [r02-stm32-h5-porting-003.md](./r02-stm32-h5-porting-003.md) | 移植/验证 | stm32-h5 | 调试引脚与烧录接口迁移 | STM32H5 移植/验证速查表：从 STM32WB/WL 迁到 STM32H5——调试引脚与烧录接口迁移（STM32WB/WL → STM32H5 · R02-003） |
| [r02-stm32-h7-pinout-001.md](./r02-stm32-h7-pinout-001.md) | 引脚映射 | stm32-h7 | GPIO 输入输出与上下拉 | STM32H7 引脚映射速查表：GPIO 输入输出与上下拉（STM32H743ZIT6 · R02-001） |
| [r02-stm32-h7-pinout-002.md](./r02-stm32-h7-pinout-002.md) | 引脚映射 | stm32-h7 | 中断引脚与边沿触发映射 | STM32H7 引脚映射速查表：中断引脚与边沿触发映射（STM32H750VBT6 · R02-002） |
| [r02-stm32-h7-pinout-003.md](./r02-stm32-h7-pinout-003.md) | 引脚映射 | stm32-h7 | 定时器通道与 PWM 输出引脚 | STM32H7 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32H723ZGT6 · R02-003） |
| [r02-stm32-h7-pinout-004.md](./r02-stm32-h7-pinout-004.md) | 引脚映射 | stm32-h7 | GPIO 复用 AF 与调试引脚 | STM32H7 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-H743ZI2 · R02-004） |
| [r02-stm32-h7-pinout-005.md](./r02-stm32-h7-pinout-005.md) | 引脚映射 | stm32-h7 | 低功耗唤醒引脚 | STM32H7 引脚映射速查表：低功耗唤醒引脚（STM32H745ZIT6（双核） · R02-005） |
| [r02-stm32-h7-pinout-006.md](./r02-stm32-h7-pinout-006.md) | 引脚映射 | stm32-h7 | 启动/Strapping 与复位引脚 | STM32H7 引脚映射速查表：启动/Strapping 与复位引脚（STM32H743ZIT6 · R02-006） |
| [r02-stm32-h7-pinout-007.md](./r02-stm32-h7-pinout-007.md) | 引脚映射 | stm32-h7 | ADC/模拟输入与参考电压 | STM32H7 引脚映射速查表：ADC/模拟输入与参考电压（STM32H750VBT6 · R02-007） |
| [r02-stm32-h7-pinout-008.md](./r02-stm32-h7-pinout-008.md) | 引脚映射 | stm32-h7 | I2C/SPI/UART 复用引脚 | STM32H7 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32H723ZGT6 · R02-008） |
| [r02-stm32-h7-pinout-009.md](./r02-stm32-h7-pinout-009.md) | 引脚映射 | stm32-h7 | 板载 LED 与按键引脚 | STM32H7 引脚映射速查表：板载 LED 与按键引脚（Nucleo-H743ZI2 · R02-009） |
| [r02-stm32-h7-pinout-010.md](./r02-stm32-h7-pinout-010.md) | 引脚映射 | stm32-h7 | 电源、地与去耦引脚 | STM32H7 引脚映射速查表：电源、地与去耦引脚（STM32H745ZIT6（双核） · R02-010） |
| [r02-stm32-h7-pinout-011.md](./r02-stm32-h7-pinout-011.md) | 引脚映射 | stm32-h7 | 晶振与时钟引脚 | STM32H7 引脚映射速查表：晶振与时钟引脚（STM32H743ZIT6 · R02-011） |
| [r02-stm32-h7-periph-001.md](./r02-stm32-h7-periph-001.md) | 外设/寄存器 | stm32-h7 | TIMx PWM 通道 CCMR/CCR/CCER | STM32H7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32H743ZIT6 · R02-001） |
| [r02-stm32-h7-periph-002.md](./r02-stm32-h7-periph-002.md) | 外设/寄存器 | stm32-h7 | 高级定时器死区与刹车 BDTR | STM32H7 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32H750VBT6 · R02-002） |
| [r02-stm32-h7-periph-003.md](./r02-stm32-h7-periph-003.md) | 外设/寄存器 | stm32-h7 | 低功耗模式与唤醒寄存器 | STM32H7 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32H723ZGT6 · R02-003） |
| [r02-stm32-h7-periph-004.md](./r02-stm32-h7-periph-004.md) | 外设/寄存器 | stm32-h7 | IWDG/WWDG 看门狗寄存器 | STM32H7 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-H743ZI2 · R02-004） |
| [r02-stm32-h7-periph-005.md](./r02-stm32-h7-periph-005.md) | 外设/寄存器 | stm32-h7 | 外设时钟使能与复位 | STM32H7 外设/寄存器速查表：外设时钟使能与复位（STM32H745ZIT6（双核） · R02-005） |
| [r02-stm32-h7-periph-006.md](./r02-stm32-h7-periph-006.md) | 外设/寄存器 | stm32-h7 | 引脚复用 AFR 寄存器 | STM32H7 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32H743ZIT6 · R02-006） |
| [r02-stm32-h7-periph-007.md](./r02-stm32-h7-periph-007.md) | 外设/寄存器 | stm32-h7 | TIMx 输入捕获/编码器模式 | STM32H7 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32H750VBT6 · R02-007） |
| [r02-stm32-h7-periph-008.md](./r02-stm32-h7-periph-008.md) | 外设/寄存器 | stm32-h7 | ADC/比较器触发与采样寄存器 | STM32H7 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32H723ZGT6 · R02-008） |
| [r02-stm32-h7-periph-009.md](./r02-stm32-h7-periph-009.md) | 外设/寄存器 | stm32-h7 | RTC 唤醒定时器寄存器 | STM32H7 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-H743ZI2 · R02-009） |
| [r02-stm32-h7-periph-010.md](./r02-stm32-h7-periph-010.md) | 外设/寄存器 | stm32-h7 | DMA 与 TIMx 更新/CC 事件联动 | STM32H7 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（STM32H745ZIT6（双核） · R02-010） |
| [r02-stm32-h7-periph-011.md](./r02-stm32-h7-periph-011.md) | 外设/寄存器 | stm32-h7 | 中断优先级与向量表配置 | STM32H7 外设/寄存器速查表：中断优先级与向量表配置（STM32H743ZIT6 · R02-011） |
| [r02-stm32-h7-wiring-001.md](./r02-stm32-h7-wiring-001.md) | 模块接线 | stm32-h7 | 光敏/LDR 与 ADC 分压 | STM32H7 模块接线速查表：光敏/LDR 与 ADC 分压（STM32H743ZIT6 · R02-001） |
| [r02-stm32-h7-wiring-002.md](./r02-stm32-h7-wiring-002.md) | 模块接线 | stm32-h7 | 1-Wire DS18B20 温度传感器 | STM32H7 模块接线速查表：1-Wire DS18B20 温度传感器（STM32H750VBT6 · R02-002） |
| [r02-stm32-h7-wiring-003.md](./r02-stm32-h7-wiring-003.md) | 模块接线 | stm32-h7 | 电机驱动 A4988/TB6612 | STM32H7 模块接线速查表：电机驱动 A4988/TB6612（STM32H723ZGT6 · R02-003） |
| [r02-stm32-h7-wiring-004.md](./r02-stm32-h7-wiring-004.md) | 模块接线 | stm32-h7 | 旋转编码器 + 定时器正交解码 | STM32H7 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-H743ZI2 · R02-004） |
| [r02-stm32-h7-wiring-005.md](./r02-stm32-h7-wiring-005.md) | 模块接线 | stm32-h7 | 中断按键与低功耗唤醒 | STM32H7 模块接线速查表：中断按键与低功耗唤醒（STM32H745ZIT6（双核） · R02-005） |
| [r02-stm32-h7-wiring-006.md](./r02-stm32-h7-wiring-006.md) | 模块接线 | stm32-h7 | 多模块共地与电源分配 | STM32H7 模块接线速查表：多模块共地与电源分配（STM32H743ZIT6 · R02-006） |
| [r02-stm32-h7-toolchain-001.md](./r02-stm32-h7-toolchain-001.md) | 工具链命令 | stm32-h7 | CMake/Kconfig 配置 | STM32H7 工具链命令速查表：CMake/Kconfig 配置（STM32H743ZIT6 · R02-001） |
| [r02-stm32-h7-toolchain-002.md](./r02-stm32-h7-toolchain-002.md) | 工具链命令 | stm32-h7 | OpenOCD/GDB 脚本 | STM32H7 工具链命令速查表：OpenOCD/GDB 脚本（STM32H750VBT6 · R02-002） |
| [r02-stm32-h7-toolchain-003.md](./r02-stm32-h7-toolchain-003.md) | 工具链命令 | stm32-h7 | USB/串口设备权限排查 | STM32H7 工具链命令速查表：USB/串口设备权限排查（STM32H723ZGT6 · R02-003） |
| [r02-stm32-h7-toolchain-004.md](./r02-stm32-h7-toolchain-004.md) | 工具链命令 | stm32-h7 | 批量编译与复现构建 | STM32H7 工具链命令速查表：批量编译与复现构建（Nucleo-H743ZI2 · R02-004） |
| [r02-stm32-h7-toolchain-005.md](./r02-stm32-h7-toolchain-005.md) | 工具链命令 | stm32-h7 | 迁移后的工具链切换 | STM32H7 工具链命令速查表：迁移后的工具链切换（STM32H745ZIT6（双核） · R02-005） |
| [r02-stm32-h7-toolchain-006.md](./r02-stm32-h7-toolchain-006.md) | 工具链命令 | stm32-h7 | SDK 安装与版本检查 | STM32H7 工具链命令速查表：SDK 安装与版本检查（STM32H743ZIT6 · R02-006） |
| [r02-stm32-h7-toolchain-007.md](./r02-stm32-h7-toolchain-007.md) | 工具链命令 | stm32-h7 | 目标芯片/板级选择 | STM32H7 工具链命令速查表：目标芯片/板级选择（STM32H750VBT6 · R02-007） |
| [r02-stm32-h7-toolchain-008.md](./r02-stm32-h7-toolchain-008.md) | 工具链命令 | stm32-h7 | 构建与编译命令 | STM32H7 工具链命令速查表：构建与编译命令（STM32H723ZGT6 · R02-008） |
| [r02-stm32-h7-error-001.md](./r02-stm32-h7-error-001.md) | 错误码 | stm32-h7 | HardFault/崩溃与栈溢出 | STM32H7 错误码速查表：HardFault/崩溃与栈溢出（STM32H743ZIT6 · R02-001） |
| [r02-stm32-h7-error-002.md](./r02-stm32-h7-error-002.md) | 错误码 | stm32-h7 | GPIO 输出无效/引脚占用 | STM32H7 错误码速查表：GPIO 输出无效/引脚占用（STM32H750VBT6 · R02-002） |
| [r02-stm32-h7-error-003.md](./r02-stm32-h7-error-003.md) | 错误码 | stm32-h7 | 中断不进与中断风暴 | STM32H7 错误码速查表：中断不进与中断风暴（STM32H723ZGT6 · R02-003） |
| [r02-stm32-h7-error-004.md](./r02-stm32-h7-error-004.md) | 错误码 | stm32-h7 | 定时器/PWM 无输出 | STM32H7 错误码速查表：定时器/PWM 无输出（Nucleo-H743ZI2 · R02-004） |
| [r02-stm32-h7-error-005.md](./r02-stm32-h7-error-005.md) | 错误码 | stm32-h7 | 时钟/波特率偏差 | STM32H7 错误码速查表：时钟/波特率偏差（STM32H745ZIT6（双核） · R02-005） |
| [r02-stm32-h7-error-006.md](./r02-stm32-h7-error-006.md) | 错误码 | stm32-h7 | 低功耗无法唤醒/电流偏高 | STM32H7 错误码速查表：低功耗无法唤醒/电流偏高（STM32H743ZIT6 · R02-006） |
| [r02-stm32-h7-error-007.md](./r02-stm32-h7-error-007.md) | 错误码 | stm32-h7 | 看门狗复位循环 | STM32H7 错误码速查表：看门狗复位循环（STM32H750VBT6 · R02-007） |
| [r02-stm32-h7-api-001.md](./r02-stm32-h7-api-001.md) | API 对照 | stm32-h7 | 低功耗进入与唤醒 API | STM32H7 API 对照速查表：低功耗进入与唤醒 API（STM32H743ZIT6 · R02-001） |
| [r02-stm32-h7-api-002.md](./r02-stm32-h7-api-002.md) | API 对照 | stm32-h7 | 看门狗 API | STM32H7 API 对照速查表：看门狗 API（STM32H750VBT6 · R02-002） |
| [r02-stm32-h7-api-003.md](./r02-stm32-h7-api-003.md) | API 对照 | stm32-h7 | RTC/低功耗定时 API | STM32H7 API 对照速查表：RTC/低功耗定时 API（STM32H723ZGT6 · R02-003） |
| [r02-stm32-h7-api-004.md](./r02-stm32-h7-api-004.md) | API 对照 | stm32-h7 | 外设时钟配置 API | STM32H7 API 对照速查表：外设时钟配置 API（Nucleo-H743ZI2 · R02-004） |
| [r02-stm32-h7-api-005.md](./r02-stm32-h7-api-005.md) | API 对照 | stm32-h7 | GPIO 复用/引脚配置 API | STM32H7 API 对照速查表：GPIO 复用/引脚配置 API（STM32H745ZIT6（双核） · R02-005） |
| [r02-stm32-h7-api-006.md](./r02-stm32-h7-api-006.md) | API 对照 | stm32-h7 | 中断优先级/NVIC API | STM32H7 API 对照速查表：中断优先级/NVIC API（STM32H743ZIT6 · R02-006） |
| [r02-stm32-h7-api-007.md](./r02-stm32-h7-api-007.md) | API 对照 | stm32-h7 | 延时/系统时基 API | STM32H7 API 对照速查表：延时/系统时基 API（STM32H750VBT6 · R02-007） |
| [r02-stm32-h7-porting-001.md](./r02-stm32-h7-porting-001.md) | 移植/验证 | stm32-h7 | 引脚复用与启动约束迁移 | STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——引脚复用与启动约束迁移（STM32U0/U5 → STM32H7 · R02-001） |
| [r02-stm32-h7-porting-002.md](./r02-stm32-h7-porting-002.md) | 移植/验证 | stm32-h7 | RTOS/SDK 适配迁移 | STM32H7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32H7——RTOS/SDK 适配迁移（STM32L4/L4+ → STM32H7 · R02-002） |
| [r02-stm32-h7-porting-003.md](./r02-stm32-h7-porting-003.md) | 移植/验证 | stm32-h7 | 调试引脚与烧录接口迁移 | STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——调试引脚与烧录接口迁移（STM32U0/U5 → STM32H7 · R02-003） |
| [r02-stm32-h7-porting-004.md](./r02-stm32-h7-porting-004.md) | 移植/验证 | stm32-h7 | RTC/低功耗定时迁移 | STM32H7 移植/验证速查表：从 STM32L0 迁到 STM32H7——RTC/低功耗定时迁移（STM32L0 → STM32H7 · R02-004） |
| [r02-stm32-h7-porting-005.md](./r02-stm32-h7-porting-005.md) | 移植/验证 | stm32-h7 | ADC/比较器迁移 | STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——ADC/比较器迁移（STM32WB/WL → STM32H7 · R02-005） |
| [r02-stm32-l0-pinout-001.md](./r02-stm32-l0-pinout-001.md) | 引脚映射 | stm32-l0 | GPIO 输入输出与上下拉 | STM32L0 引脚映射速查表：GPIO 输入输出与上下拉（STM32L053R8T6 · R02-001） |
| [r02-stm32-l0-pinout-002.md](./r02-stm32-l0-pinout-002.md) | 引脚映射 | stm32-l0 | 中断引脚与边沿触发映射 | STM32L0 引脚映射速查表：中断引脚与边沿触发映射（STM32L073RZT6 · R02-002） |
| [r02-stm32-l0-pinout-003.md](./r02-stm32-l0-pinout-003.md) | 引脚映射 | stm32-l0 | 定时器通道与 PWM 输出引脚 | STM32L0 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32L010F4P6 · R02-003） |
| [r02-stm32-l0-pinout-004.md](./r02-stm32-l0-pinout-004.md) | 引脚映射 | stm32-l0 | GPIO 复用 AF 与调试引脚 | STM32L0 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-L053R8 · R02-004） |
| [r02-stm32-l0-pinout-005.md](./r02-stm32-l0-pinout-005.md) | 引脚映射 | stm32-l0 | 低功耗唤醒引脚 | STM32L0 引脚映射速查表：低功耗唤醒引脚（STM32L031K6T6 · R02-005） |
| [r02-stm32-l0-pinout-006.md](./r02-stm32-l0-pinout-006.md) | 引脚映射 | stm32-l0 | 启动/Strapping 与复位引脚 | STM32L0 引脚映射速查表：启动/Strapping 与复位引脚（STM32L053R8T6 · R02-006） |
| [r02-stm32-l0-periph-001.md](./r02-stm32-l0-periph-001.md) | 外设/寄存器 | stm32-l0 | TIMx PWM 通道 CCMR/CCR/CCER | STM32L0 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32L053R8T6 · R02-001） |
| [r02-stm32-l0-periph-002.md](./r02-stm32-l0-periph-002.md) | 外设/寄存器 | stm32-l0 | 通用定时器 PWM 与安全停机 | STM32L0 外设/寄存器速查表：通用定时器 PWM 与安全停机（STM32L073RZT6 · R02-002） |
| [r02-stm32-l0-periph-003.md](./r02-stm32-l0-periph-003.md) | 外设/寄存器 | stm32-l0 | 低功耗模式与唤醒寄存器 | STM32L0 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32L010F4P6 · R02-003） |
| [r02-stm32-l0-periph-004.md](./r02-stm32-l0-periph-004.md) | 外设/寄存器 | stm32-l0 | IWDG/WWDG 看门狗寄存器 | STM32L0 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-L053R8 · R02-004） |
| [r02-stm32-l0-periph-005.md](./r02-stm32-l0-periph-005.md) | 外设/寄存器 | stm32-l0 | 外设时钟使能与复位 | STM32L0 外设/寄存器速查表：外设时钟使能与复位（STM32L031K6T6 · R02-005） |
| [r02-stm32-l0-periph-006.md](./r02-stm32-l0-periph-006.md) | 外设/寄存器 | stm32-l0 | 引脚复用 AFR 寄存器 | STM32L0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32L053R8T6 · R02-006） |
| [r02-stm32-l0-wiring-001.md](./r02-stm32-l0-wiring-001.md) | 模块接线 | stm32-l0 | 光敏/LDR 与 ADC 分压 | STM32L0 模块接线速查表：光敏/LDR 与 ADC 分压（STM32L053R8T6 · R02-001） |
| [r02-stm32-l0-wiring-002.md](./r02-stm32-l0-wiring-002.md) | 模块接线 | stm32-l0 | 1-Wire DS18B20 温度传感器 | STM32L0 模块接线速查表：1-Wire DS18B20 温度传感器（STM32L073RZT6 · R02-002） |
| [r02-stm32-l0-wiring-003.md](./r02-stm32-l0-wiring-003.md) | 模块接线 | stm32-l0 | 电机驱动 A4988/TB6612 | STM32L0 模块接线速查表：电机驱动 A4988/TB6612（STM32L010F4P6 · R02-003） |
| [r02-stm32-l0-toolchain-001.md](./r02-stm32-l0-toolchain-001.md) | 工具链命令 | stm32-l0 | CMake/Kconfig 配置 | STM32L0 工具链命令速查表：CMake/Kconfig 配置（STM32L053R8T6 · R02-001） |
| [r02-stm32-l0-toolchain-002.md](./r02-stm32-l0-toolchain-002.md) | 工具链命令 | stm32-l0 | OpenOCD/GDB 脚本 | STM32L0 工具链命令速查表：OpenOCD/GDB 脚本（STM32L073RZT6 · R02-002） |
| [r02-stm32-l0-toolchain-003.md](./r02-stm32-l0-toolchain-003.md) | 工具链命令 | stm32-l0 | USB/串口设备权限排查 | STM32L0 工具链命令速查表：USB/串口设备权限排查（STM32L010F4P6 · R02-003） |
| [r02-stm32-l0-toolchain-004.md](./r02-stm32-l0-toolchain-004.md) | 工具链命令 | stm32-l0 | 批量编译与复现构建 | STM32L0 工具链命令速查表：批量编译与复现构建（Nucleo-L053R8 · R02-004） |
| [r02-stm32-l0-error-001.md](./r02-stm32-l0-error-001.md) | 错误码 | stm32-l0 | HardFault/崩溃与栈溢出 | STM32L0 错误码速查表：HardFault/崩溃与栈溢出（STM32L053R8T6 · R02-001） |
| [r02-stm32-l0-error-002.md](./r02-stm32-l0-error-002.md) | 错误码 | stm32-l0 | GPIO 输出无效/引脚占用 | STM32L0 错误码速查表：GPIO 输出无效/引脚占用（STM32L073RZT6 · R02-002） |
| [r02-stm32-l0-error-003.md](./r02-stm32-l0-error-003.md) | 错误码 | stm32-l0 | 中断不进与中断风暴 | STM32L0 错误码速查表：中断不进与中断风暴（STM32L010F4P6 · R02-003） |
| [r02-stm32-l0-error-004.md](./r02-stm32-l0-error-004.md) | 错误码 | stm32-l0 | 定时器/PWM 无输出 | STM32L0 错误码速查表：定时器/PWM 无输出（Nucleo-L053R8 · R02-004） |
| [r02-stm32-l0-api-001.md](./r02-stm32-l0-api-001.md) | API 对照 | stm32-l0 | 低功耗进入与唤醒 API | STM32L0 API 对照速查表：低功耗进入与唤醒 API（STM32L053R8T6 · R02-001） |
| [r02-stm32-l0-api-002.md](./r02-stm32-l0-api-002.md) | API 对照 | stm32-l0 | 看门狗 API | STM32L0 API 对照速查表：看门狗 API（STM32L073RZT6 · R02-002） |
| [r02-stm32-l0-api-003.md](./r02-stm32-l0-api-003.md) | API 对照 | stm32-l0 | RTC/低功耗定时 API | STM32L0 API 对照速查表：RTC/低功耗定时 API（STM32L010F4P6 · R02-003） |
| [r02-stm32-l0-api-004.md](./r02-stm32-l0-api-004.md) | API 对照 | stm32-l0 | 外设时钟配置 API | STM32L0 API 对照速查表：外设时钟配置 API（Nucleo-L053R8 · R02-004） |
| [r02-stm32-l0-porting-001.md](./r02-stm32-l0-porting-001.md) | 移植/验证 | stm32-l0 | 引脚复用与启动约束迁移 | STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——引脚复用与启动约束迁移（STM32F0 → STM32L0 · R02-001） |
| [r02-stm32-l0-porting-002.md](./r02-stm32-l0-porting-002.md) | 移植/验证 | stm32-l0 | RTOS/SDK 适配迁移 | STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——RTOS/SDK 适配迁移（STM32F0 → STM32L0 · R02-002） |
| [r02-stm32-l0-porting-003.md](./r02-stm32-l0-porting-003.md) | 移植/验证 | stm32-l0 | 调试引脚与烧录接口迁移 | STM32L0 移植/验证速查表：从 STM32U0/U5 迁到 STM32L0——调试引脚与烧录接口迁移（STM32U0/U5 → STM32L0 · R02-003） |
| [r02-stm32-l1-pinout-001.md](./r02-stm32-l1-pinout-001.md) | 引脚映射 | stm32-l1 | GPIO 输入输出与上下拉 | STM32L1 引脚映射速查表：GPIO 输入输出与上下拉（STM32L151C8T6 · R02-001） |
| [r02-stm32-l1-pinout-002.md](./r02-stm32-l1-pinout-002.md) | 引脚映射 | stm32-l1 | 中断引脚与边沿触发映射 | STM32L1 引脚映射速查表：中断引脚与边沿触发映射（STM32L152RBT6 · R02-002） |
| [r02-stm32-l1-pinout-003.md](./r02-stm32-l1-pinout-003.md) | 引脚映射 | stm32-l1 | 定时器通道与 PWM 输出引脚 | STM32L1 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32L152RET6 · R02-003） |
| [r02-stm32-l1-pinout-004.md](./r02-stm32-l1-pinout-004.md) | 引脚映射 | stm32-l1 | GPIO 复用 AF 与调试引脚 | STM32L1 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-L152RE · R02-004） |
| [r02-stm32-l1-pinout-005.md](./r02-stm32-l1-pinout-005.md) | 引脚映射 | stm32-l1 | 低功耗唤醒引脚 | STM32L1 引脚映射速查表：低功耗唤醒引脚（STM32L151RCT6 · R02-005） |
| [r02-stm32-l1-pinout-006.md](./r02-stm32-l1-pinout-006.md) | 引脚映射 | stm32-l1 | 启动/Strapping 与复位引脚 | STM32L1 引脚映射速查表：启动/Strapping 与复位引脚（STM32L151C8T6 · R02-006） |
| [r02-stm32-l1-pinout-007.md](./r02-stm32-l1-pinout-007.md) | 引脚映射 | stm32-l1 | ADC/模拟输入与参考电压 | STM32L1 引脚映射速查表：ADC/模拟输入与参考电压（STM32L152RBT6 · R02-007） |
| [r02-stm32-l1-periph-001.md](./r02-stm32-l1-periph-001.md) | 外设/寄存器 | stm32-l1 | TIMx PWM 通道 CCMR/CCR/CCER | STM32L1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32L151C8T6 · R02-001） |
| [r02-stm32-l1-periph-002.md](./r02-stm32-l1-periph-002.md) | 外设/寄存器 | stm32-l1 | 通用定时器 PWM 与安全停机 | STM32L1 外设/寄存器速查表：通用定时器 PWM 与安全停机（STM32L152RBT6 · R02-002） |
| [r02-stm32-l1-periph-003.md](./r02-stm32-l1-periph-003.md) | 外设/寄存器 | stm32-l1 | 低功耗模式与唤醒寄存器 | STM32L1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32L152RET6 · R02-003） |
| [r02-stm32-l1-periph-004.md](./r02-stm32-l1-periph-004.md) | 外设/寄存器 | stm32-l1 | IWDG/WWDG 看门狗寄存器 | STM32L1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-L152RE · R02-004） |
| [r02-stm32-l1-periph-005.md](./r02-stm32-l1-periph-005.md) | 外设/寄存器 | stm32-l1 | 外设时钟使能与复位 | STM32L1 外设/寄存器速查表：外设时钟使能与复位（STM32L151RCT6 · R02-005） |
| [r02-stm32-l1-periph-006.md](./r02-stm32-l1-periph-006.md) | 外设/寄存器 | stm32-l1 | 引脚复用 AFR 寄存器 | STM32L1 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32L151C8T6 · R02-006） |
| [r02-stm32-l1-periph-007.md](./r02-stm32-l1-periph-007.md) | 外设/寄存器 | stm32-l1 | TIMx 输入捕获/编码器模式 | STM32L1 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32L152RBT6 · R02-007） |
| [r02-stm32-l1-wiring-001.md](./r02-stm32-l1-wiring-001.md) | 模块接线 | stm32-l1 | 光敏/LDR 与 ADC 分压 | STM32L1 模块接线速查表：光敏/LDR 与 ADC 分压（STM32L151C8T6 · R02-001） |
| [r02-stm32-l1-wiring-002.md](./r02-stm32-l1-wiring-002.md) | 模块接线 | stm32-l1 | 1-Wire DS18B20 温度传感器 | STM32L1 模块接线速查表：1-Wire DS18B20 温度传感器（STM32L152RBT6 · R02-002） |
| [r02-stm32-l1-wiring-003.md](./r02-stm32-l1-wiring-003.md) | 模块接线 | stm32-l1 | 电机驱动 A4988/TB6612 | STM32L1 模块接线速查表：电机驱动 A4988/TB6612（STM32L152RET6 · R02-003） |
| [r02-stm32-l1-wiring-004.md](./r02-stm32-l1-wiring-004.md) | 模块接线 | stm32-l1 | 旋转编码器 + 定时器正交解码 | STM32L1 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-L152RE · R02-004） |
| [r02-stm32-l1-toolchain-001.md](./r02-stm32-l1-toolchain-001.md) | 工具链命令 | stm32-l1 | CMake/Kconfig 配置 | STM32L1 工具链命令速查表：CMake/Kconfig 配置（STM32L151C8T6 · R02-001） |
| [r02-stm32-l1-toolchain-002.md](./r02-stm32-l1-toolchain-002.md) | 工具链命令 | stm32-l1 | OpenOCD/GDB 脚本 | STM32L1 工具链命令速查表：OpenOCD/GDB 脚本（STM32L152RBT6 · R02-002） |
| [r02-stm32-l1-toolchain-003.md](./r02-stm32-l1-toolchain-003.md) | 工具链命令 | stm32-l1 | USB/串口设备权限排查 | STM32L1 工具链命令速查表：USB/串口设备权限排查（STM32L152RET6 · R02-003） |
| [r02-stm32-l1-toolchain-004.md](./r02-stm32-l1-toolchain-004.md) | 工具链命令 | stm32-l1 | 批量编译与复现构建 | STM32L1 工具链命令速查表：批量编译与复现构建（Nucleo-L152RE · R02-004） |
| [r02-stm32-l1-toolchain-005.md](./r02-stm32-l1-toolchain-005.md) | 工具链命令 | stm32-l1 | 迁移后的工具链切换 | STM32L1 工具链命令速查表：迁移后的工具链切换（STM32L151RCT6 · R02-005） |
| [r02-stm32-l1-error-001.md](./r02-stm32-l1-error-001.md) | 错误码 | stm32-l1 | HardFault/崩溃与栈溢出 | STM32L1 错误码速查表：HardFault/崩溃与栈溢出（STM32L151C8T6 · R02-001） |
| [r02-stm32-l1-error-002.md](./r02-stm32-l1-error-002.md) | 错误码 | stm32-l1 | GPIO 输出无效/引脚占用 | STM32L1 错误码速查表：GPIO 输出无效/引脚占用（STM32L152RBT6 · R02-002） |
| [r02-stm32-l1-error-003.md](./r02-stm32-l1-error-003.md) | 错误码 | stm32-l1 | 中断不进与中断风暴 | STM32L1 错误码速查表：中断不进与中断风暴（STM32L152RET6 · R02-003） |
| [r02-stm32-l1-error-004.md](./r02-stm32-l1-error-004.md) | 错误码 | stm32-l1 | 定时器/PWM 无输出 | STM32L1 错误码速查表：定时器/PWM 无输出（Nucleo-L152RE · R02-004） |
| [r02-stm32-l1-error-005.md](./r02-stm32-l1-error-005.md) | 错误码 | stm32-l1 | 时钟/波特率偏差 | STM32L1 错误码速查表：时钟/波特率偏差（STM32L151RCT6 · R02-005） |
| [r02-stm32-l1-api-001.md](./r02-stm32-l1-api-001.md) | API 对照 | stm32-l1 | 低功耗进入与唤醒 API | STM32L1 API 对照速查表：低功耗进入与唤醒 API（STM32L151C8T6 · R02-001） |
| [r02-stm32-l1-api-002.md](./r02-stm32-l1-api-002.md) | API 对照 | stm32-l1 | 看门狗 API | STM32L1 API 对照速查表：看门狗 API（STM32L152RBT6 · R02-002） |
| [r02-stm32-l1-api-003.md](./r02-stm32-l1-api-003.md) | API 对照 | stm32-l1 | RTC/低功耗定时 API | STM32L1 API 对照速查表：RTC/低功耗定时 API（STM32L152RET6 · R02-003） |
| [r02-stm32-l1-api-004.md](./r02-stm32-l1-api-004.md) | API 对照 | stm32-l1 | 外设时钟配置 API | STM32L1 API 对照速查表：外设时钟配置 API（Nucleo-L152RE · R02-004） |
| [r02-stm32-l1-porting-001.md](./r02-stm32-l1-porting-001.md) | 移植/验证 | stm32-l1 | 引脚复用与启动约束迁移 | STM32L1 移植/验证速查表：从 STM32F0 迁到 STM32L1——引脚复用与启动约束迁移（STM32F0 → STM32L1 · R02-001） |
| [r02-stm32-l1-porting-002.md](./r02-stm32-l1-porting-002.md) | 移植/验证 | stm32-l1 | RTOS/SDK 适配迁移 | STM32L1 移植/验证速查表：从 STM32L5 迁到 STM32L1——RTOS/SDK 适配迁移（STM32L5 → STM32L1 · R02-002） |
| [r02-stm32-l1-porting-003.md](./r02-stm32-l1-porting-003.md) | 移植/验证 | stm32-l1 | 调试引脚与烧录接口迁移 | STM32L1 移植/验证速查表：从 STM32G0 迁到 STM32L1——调试引脚与烧录接口迁移（STM32G0 → STM32L1 · R02-003） |
| [r02-stm32-l4-pinout-001.md](./r02-stm32-l4-pinout-001.md) | 引脚映射 | stm32-l4 | GPIO 输入输出与上下拉 | STM32L4/L4+ 引脚映射速查表：GPIO 输入输出与上下拉（STM32L476RGT6 · R02-001） |
| [r02-stm32-l4-pinout-002.md](./r02-stm32-l4-pinout-002.md) | 引脚映射 | stm32-l4 | 中断引脚与边沿触发映射 | STM32L4/L4+ 引脚映射速查表：中断引脚与边沿触发映射（STM32L476VGT6 · R02-002） |
| [r02-stm32-l4-pinout-003.md](./r02-stm32-l4-pinout-003.md) | 引脚映射 | stm32-l4 | 定时器通道与 PWM 输出引脚 | STM32L4/L4+ 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32L431RCT6 · R02-003） |
| [r02-stm32-l4-pinout-004.md](./r02-stm32-l4-pinout-004.md) | 引脚映射 | stm32-l4 | GPIO 复用 AF 与调试引脚 | STM32L4/L4+ 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-L476RG · R02-004） |
| [r02-stm32-l4-pinout-005.md](./r02-stm32-l4-pinout-005.md) | 引脚映射 | stm32-l4 | 低功耗唤醒引脚 | STM32L4/L4+ 引脚映射速查表：低功耗唤醒引脚（STM32L4R5ZI（L4+） · R02-005） |
| [r02-stm32-l4-pinout-006.md](./r02-stm32-l4-pinout-006.md) | 引脚映射 | stm32-l4 | 启动/Strapping 与复位引脚 | STM32L4/L4+ 引脚映射速查表：启动/Strapping 与复位引脚（STM32L476RGT6 · R02-006） |
| [r02-stm32-l4-pinout-007.md](./r02-stm32-l4-pinout-007.md) | 引脚映射 | stm32-l4 | ADC/模拟输入与参考电压 | STM32L4/L4+ 引脚映射速查表：ADC/模拟输入与参考电压（STM32L476VGT6 · R02-007） |
| [r02-stm32-l4-pinout-008.md](./r02-stm32-l4-pinout-008.md) | 引脚映射 | stm32-l4 | I2C/SPI/UART 复用引脚 | STM32L4/L4+ 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32L431RCT6 · R02-008） |
| [r02-stm32-l4-pinout-009.md](./r02-stm32-l4-pinout-009.md) | 引脚映射 | stm32-l4 | 板载 LED 与按键引脚 | STM32L4/L4+ 引脚映射速查表：板载 LED 与按键引脚（Nucleo-L476RG · R02-009） |
| [r02-stm32-l4-periph-001.md](./r02-stm32-l4-periph-001.md) | 外设/寄存器 | stm32-l4 | TIMx PWM 通道 CCMR/CCR/CCER | STM32L4/L4+ 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32L476RGT6 · R02-001） |
| [r02-stm32-l4-periph-002.md](./r02-stm32-l4-periph-002.md) | 外设/寄存器 | stm32-l4 | 高级定时器死区与刹车 BDTR | STM32L4/L4+ 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32L476VGT6 · R02-002） |
| [r02-stm32-l4-periph-003.md](./r02-stm32-l4-periph-003.md) | 外设/寄存器 | stm32-l4 | 低功耗模式与唤醒寄存器 | STM32L4/L4+ 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32L431RCT6 · R02-003） |
| [r02-stm32-l4-periph-004.md](./r02-stm32-l4-periph-004.md) | 外设/寄存器 | stm32-l4 | IWDG/WWDG 看门狗寄存器 | STM32L4/L4+ 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-L476RG · R02-004） |
| [r02-stm32-l4-periph-005.md](./r02-stm32-l4-periph-005.md) | 外设/寄存器 | stm32-l4 | 外设时钟使能与复位 | STM32L4/L4+ 外设/寄存器速查表：外设时钟使能与复位（STM32L4R5ZI（L4+） · R02-005） |
| [r02-stm32-l4-periph-006.md](./r02-stm32-l4-periph-006.md) | 外设/寄存器 | stm32-l4 | 引脚复用 AFR 寄存器 | STM32L4/L4+ 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32L476RGT6 · R02-006） |
| [r02-stm32-l4-periph-007.md](./r02-stm32-l4-periph-007.md) | 外设/寄存器 | stm32-l4 | TIMx 输入捕获/编码器模式 | STM32L4/L4+ 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32L476VGT6 · R02-007） |
| [r02-stm32-l4-periph-008.md](./r02-stm32-l4-periph-008.md) | 外设/寄存器 | stm32-l4 | ADC/比较器触发与采样寄存器 | STM32L4/L4+ 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32L431RCT6 · R02-008） |
| [r02-stm32-l4-periph-009.md](./r02-stm32-l4-periph-009.md) | 外设/寄存器 | stm32-l4 | RTC 唤醒定时器寄存器 | STM32L4/L4+ 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-L476RG · R02-009） |
| [r02-stm32-l4-wiring-001.md](./r02-stm32-l4-wiring-001.md) | 模块接线 | stm32-l4 | 光敏/LDR 与 ADC 分压 | STM32L4/L4+ 模块接线速查表：光敏/LDR 与 ADC 分压（STM32L476RGT6 · R02-001） |
| [r02-stm32-l4-wiring-002.md](./r02-stm32-l4-wiring-002.md) | 模块接线 | stm32-l4 | 1-Wire DS18B20 温度传感器 | STM32L4/L4+ 模块接线速查表：1-Wire DS18B20 温度传感器（STM32L476VGT6 · R02-002） |
| [r02-stm32-l4-wiring-003.md](./r02-stm32-l4-wiring-003.md) | 模块接线 | stm32-l4 | 电机驱动 A4988/TB6612 | STM32L4/L4+ 模块接线速查表：电机驱动 A4988/TB6612（STM32L431RCT6 · R02-003） |
| [r02-stm32-l4-wiring-004.md](./r02-stm32-l4-wiring-004.md) | 模块接线 | stm32-l4 | 旋转编码器 + 定时器正交解码 | STM32L4/L4+ 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-L476RG · R02-004） |
| [r02-stm32-l4-wiring-005.md](./r02-stm32-l4-wiring-005.md) | 模块接线 | stm32-l4 | 中断按键与低功耗唤醒 | STM32L4/L4+ 模块接线速查表：中断按键与低功耗唤醒（STM32L4R5ZI（L4+） · R02-005） |
| [r02-stm32-l4-toolchain-001.md](./r02-stm32-l4-toolchain-001.md) | 工具链命令 | stm32-l4 | CMake/Kconfig 配置 | STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置（STM32L476RGT6 · R02-001） |
| [r02-stm32-l4-toolchain-002.md](./r02-stm32-l4-toolchain-002.md) | 工具链命令 | stm32-l4 | OpenOCD/GDB 脚本 | STM32L4/L4+ 工具链命令速查表：OpenOCD/GDB 脚本（STM32L476VGT6 · R02-002） |
| [r02-stm32-l4-toolchain-003.md](./r02-stm32-l4-toolchain-003.md) | 工具链命令 | stm32-l4 | USB/串口设备权限排查 | STM32L4/L4+ 工具链命令速查表：USB/串口设备权限排查（STM32L431RCT6 · R02-003） |
| [r02-stm32-l4-toolchain-004.md](./r02-stm32-l4-toolchain-004.md) | 工具链命令 | stm32-l4 | 批量编译与复现构建 | STM32L4/L4+ 工具链命令速查表：批量编译与复现构建（Nucleo-L476RG · R02-004） |
| [r02-stm32-l4-toolchain-005.md](./r02-stm32-l4-toolchain-005.md) | 工具链命令 | stm32-l4 | 迁移后的工具链切换 | STM32L4/L4+ 工具链命令速查表：迁移后的工具链切换（STM32L4R5ZI（L4+） · R02-005） |
| [r02-stm32-l4-toolchain-006.md](./r02-stm32-l4-toolchain-006.md) | 工具链命令 | stm32-l4 | SDK 安装与版本检查 | STM32L4/L4+ 工具链命令速查表：SDK 安装与版本检查（STM32L476RGT6 · R02-006） |
| [r02-stm32-l4-error-001.md](./r02-stm32-l4-error-001.md) | 错误码 | stm32-l4 | HardFault/崩溃与栈溢出 | STM32L4/L4+ 错误码速查表：HardFault/崩溃与栈溢出（STM32L476RGT6 · R02-001） |
| [r02-stm32-l4-error-002.md](./r02-stm32-l4-error-002.md) | 错误码 | stm32-l4 | GPIO 输出无效/引脚占用 | STM32L4/L4+ 错误码速查表：GPIO 输出无效/引脚占用（STM32L476VGT6 · R02-002） |
| [r02-stm32-l4-error-003.md](./r02-stm32-l4-error-003.md) | 错误码 | stm32-l4 | 中断不进与中断风暴 | STM32L4/L4+ 错误码速查表：中断不进与中断风暴（STM32L431RCT6 · R02-003） |
| [r02-stm32-l4-error-004.md](./r02-stm32-l4-error-004.md) | 错误码 | stm32-l4 | 定时器/PWM 无输出 | STM32L4/L4+ 错误码速查表：定时器/PWM 无输出（Nucleo-L476RG · R02-004） |
| [r02-stm32-l4-error-005.md](./r02-stm32-l4-error-005.md) | 错误码 | stm32-l4 | 时钟/波特率偏差 | STM32L4/L4+ 错误码速查表：时钟/波特率偏差（STM32L4R5ZI（L4+） · R02-005） |
| [r02-stm32-l4-error-006.md](./r02-stm32-l4-error-006.md) | 错误码 | stm32-l4 | 低功耗无法唤醒/电流偏高 | STM32L4/L4+ 错误码速查表：低功耗无法唤醒/电流偏高（STM32L476RGT6 · R02-006） |
| [r02-stm32-l4-api-001.md](./r02-stm32-l4-api-001.md) | API 对照 | stm32-l4 | 低功耗进入与唤醒 API | STM32L4/L4+ API 对照速查表：低功耗进入与唤醒 API（STM32L476RGT6 · R02-001） |
| [r02-stm32-l4-api-002.md](./r02-stm32-l4-api-002.md) | API 对照 | stm32-l4 | 看门狗 API | STM32L4/L4+ API 对照速查表：看门狗 API（STM32L476VGT6 · R02-002） |
| [r02-stm32-l4-api-003.md](./r02-stm32-l4-api-003.md) | API 对照 | stm32-l4 | RTC/低功耗定时 API | STM32L4/L4+ API 对照速查表：RTC/低功耗定时 API（STM32L431RCT6 · R02-003） |
| [r02-stm32-l4-api-004.md](./r02-stm32-l4-api-004.md) | API 对照 | stm32-l4 | 外设时钟配置 API | STM32L4/L4+ API 对照速查表：外设时钟配置 API（Nucleo-L476RG · R02-004） |
| [r02-stm32-l4-api-005.md](./r02-stm32-l4-api-005.md) | API 对照 | stm32-l4 | GPIO 复用/引脚配置 API | STM32L4/L4+ API 对照速查表：GPIO 复用/引脚配置 API（STM32L4R5ZI（L4+） · R02-005） |
| [r02-stm32-l4-api-006.md](./r02-stm32-l4-api-006.md) | API 对照 | stm32-l4 | 中断优先级/NVIC API | STM32L4/L4+ API 对照速查表：中断优先级/NVIC API（STM32L476RGT6 · R02-006） |
| [r02-stm32-l4-porting-001.md](./r02-stm32-l4-porting-001.md) | 移植/验证 | stm32-l4 | 引脚复用与启动约束迁移 | STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——引脚复用与启动约束迁移（STM32H7 → STM32L4/L4+ · R02-001） |
| [r02-stm32-l4-porting-002.md](./r02-stm32-l4-porting-002.md) | 移植/验证 | stm32-l4 | RTOS/SDK 适配迁移 | STM32L4/L4+ 移植/验证速查表：从 STM32L1 迁到 STM32L4/L4+——RTOS/SDK 适配迁移（STM32L1 → STM32L4/L4+ · R02-002） |
| [r02-stm32-l4-porting-003.md](./r02-stm32-l4-porting-003.md) | 移植/验证 | stm32-l4 | 调试引脚与烧录接口迁移 | STM32L4/L4+ 移植/验证速查表：从 STM32L1 迁到 STM32L4/L4+——调试引脚与烧录接口迁移（STM32L1 → STM32L4/L4+ · R02-003） |
| [r02-stm32-l4-porting-004.md](./r02-stm32-l4-porting-004.md) | 移植/验证 | stm32-l4 | RTC/低功耗定时迁移 | STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——RTC/低功耗定时迁移（STM32G0 → STM32L4/L4+ · R02-004） |
| [r02-stm32-l5-pinout-001.md](./r02-stm32-l5-pinout-001.md) | 引脚映射 | stm32-l5 | GPIO 输入输出与上下拉 | STM32L5 引脚映射速查表：GPIO 输入输出与上下拉（STM32L552ZET6 · R02-001） |
| [r02-stm32-l5-pinout-002.md](./r02-stm32-l5-pinout-002.md) | 引脚映射 | stm32-l5 | 中断引脚与边沿触发映射 | STM32L5 引脚映射速查表：中断引脚与边沿触发映射（STM32L562QEI6 · R02-002） |
| [r02-stm32-l5-pinout-003.md](./r02-stm32-l5-pinout-003.md) | 引脚映射 | stm32-l5 | 定时器通道与 PWM 输出引脚 | STM32L5 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32L552CET6 · R02-003） |
| [r02-stm32-l5-pinout-004.md](./r02-stm32-l5-pinout-004.md) | 引脚映射 | stm32-l5 | GPIO 复用 AF 与调试引脚 | STM32L5 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-L552ZE-Q · R02-004） |
| [r02-stm32-l5-pinout-005.md](./r02-stm32-l5-pinout-005.md) | 引脚映射 | stm32-l5 | 低功耗唤醒引脚 | STM32L5 引脚映射速查表：低功耗唤醒引脚（STM32L562RET6 · R02-005） |
| [r02-stm32-l5-pinout-006.md](./r02-stm32-l5-pinout-006.md) | 引脚映射 | stm32-l5 | 启动/Strapping 与复位引脚 | STM32L5 引脚映射速查表：启动/Strapping 与复位引脚（STM32L552ZET6 · R02-006） |
| [r02-stm32-l5-periph-001.md](./r02-stm32-l5-periph-001.md) | 外设/寄存器 | stm32-l5 | TIMx PWM 通道 CCMR/CCR/CCER | STM32L5 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32L552ZET6 · R02-001） |
| [r02-stm32-l5-periph-002.md](./r02-stm32-l5-periph-002.md) | 外设/寄存器 | stm32-l5 | 高级定时器死区与刹车 BDTR | STM32L5 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32L562QEI6 · R02-002） |
| [r02-stm32-l5-periph-003.md](./r02-stm32-l5-periph-003.md) | 外设/寄存器 | stm32-l5 | 低功耗模式与唤醒寄存器 | STM32L5 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32L552CET6 · R02-003） |
| [r02-stm32-l5-periph-004.md](./r02-stm32-l5-periph-004.md) | 外设/寄存器 | stm32-l5 | IWDG/WWDG 看门狗寄存器 | STM32L5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-L552ZE-Q · R02-004） |
| [r02-stm32-l5-periph-005.md](./r02-stm32-l5-periph-005.md) | 外设/寄存器 | stm32-l5 | 外设时钟使能与复位 | STM32L5 外设/寄存器速查表：外设时钟使能与复位（STM32L562RET6 · R02-005） |
| [r02-stm32-l5-periph-006.md](./r02-stm32-l5-periph-006.md) | 外设/寄存器 | stm32-l5 | 引脚复用 AFR 寄存器 | STM32L5 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32L552ZET6 · R02-006） |
| [r02-stm32-l5-wiring-001.md](./r02-stm32-l5-wiring-001.md) | 模块接线 | stm32-l5 | 光敏/LDR 与 ADC 分压 | STM32L5 模块接线速查表：光敏/LDR 与 ADC 分压（STM32L552ZET6 · R02-001） |
| [r02-stm32-l5-wiring-002.md](./r02-stm32-l5-wiring-002.md) | 模块接线 | stm32-l5 | 1-Wire DS18B20 温度传感器 | STM32L5 模块接线速查表：1-Wire DS18B20 温度传感器（STM32L562QEI6 · R02-002） |
| [r02-stm32-l5-wiring-003.md](./r02-stm32-l5-wiring-003.md) | 模块接线 | stm32-l5 | 电机驱动 A4988/TB6612 | STM32L5 模块接线速查表：电机驱动 A4988/TB6612（STM32L552CET6 · R02-003） |
| [r02-stm32-l5-toolchain-001.md](./r02-stm32-l5-toolchain-001.md) | 工具链命令 | stm32-l5 | CMake/Kconfig 配置 | STM32L5 工具链命令速查表：CMake/Kconfig 配置（STM32L552ZET6 · R02-001） |
| [r02-stm32-l5-toolchain-002.md](./r02-stm32-l5-toolchain-002.md) | 工具链命令 | stm32-l5 | OpenOCD/GDB 脚本 | STM32L5 工具链命令速查表：OpenOCD/GDB 脚本（STM32L562QEI6 · R02-002） |
| [r02-stm32-l5-toolchain-003.md](./r02-stm32-l5-toolchain-003.md) | 工具链命令 | stm32-l5 | USB/串口设备权限排查 | STM32L5 工具链命令速查表：USB/串口设备权限排查（STM32L552CET6 · R02-003） |
| [r02-stm32-l5-toolchain-004.md](./r02-stm32-l5-toolchain-004.md) | 工具链命令 | stm32-l5 | 批量编译与复现构建 | STM32L5 工具链命令速查表：批量编译与复现构建（Nucleo-L552ZE-Q · R02-004） |
| [r02-stm32-l5-error-001.md](./r02-stm32-l5-error-001.md) | 错误码 | stm32-l5 | HardFault/崩溃与栈溢出 | STM32L5 错误码速查表：HardFault/崩溃与栈溢出（STM32L552ZET6 · R02-001） |
| [r02-stm32-l5-error-002.md](./r02-stm32-l5-error-002.md) | 错误码 | stm32-l5 | GPIO 输出无效/引脚占用 | STM32L5 错误码速查表：GPIO 输出无效/引脚占用（STM32L562QEI6 · R02-002） |
| [r02-stm32-l5-error-003.md](./r02-stm32-l5-error-003.md) | 错误码 | stm32-l5 | 中断不进与中断风暴 | STM32L5 错误码速查表：中断不进与中断风暴（STM32L552CET6 · R02-003） |
| [r02-stm32-l5-error-004.md](./r02-stm32-l5-error-004.md) | 错误码 | stm32-l5 | 定时器/PWM 无输出 | STM32L5 错误码速查表：定时器/PWM 无输出（Nucleo-L552ZE-Q · R02-004） |
| [r02-stm32-l5-api-001.md](./r02-stm32-l5-api-001.md) | API 对照 | stm32-l5 | 低功耗进入与唤醒 API | STM32L5 API 对照速查表：低功耗进入与唤醒 API（STM32L552ZET6 · R02-001） |
| [r02-stm32-l5-api-002.md](./r02-stm32-l5-api-002.md) | API 对照 | stm32-l5 | 看门狗 API | STM32L5 API 对照速查表：看门狗 API（STM32L562QEI6 · R02-002） |
| [r02-stm32-l5-api-003.md](./r02-stm32-l5-api-003.md) | API 对照 | stm32-l5 | RTC/低功耗定时 API | STM32L5 API 对照速查表：RTC/低功耗定时 API（STM32L552CET6 · R02-003） |
| [r02-stm32-l5-api-004.md](./r02-stm32-l5-api-004.md) | API 对照 | stm32-l5 | 外设时钟配置 API | STM32L5 API 对照速查表：外设时钟配置 API（Nucleo-L552ZE-Q · R02-004） |
| [r02-stm32-l5-porting-001.md](./r02-stm32-l5-porting-001.md) | 移植/验证 | stm32-l5 | 引脚复用与启动约束迁移 | STM32L5 移植/验证速查表：从 STM32F0 迁到 STM32L5——引脚复用与启动约束迁移（STM32F0 → STM32L5 · R02-001） |
| [r02-stm32-l5-porting-002.md](./r02-stm32-l5-porting-002.md) | 移植/验证 | stm32-l5 | RTOS/SDK 适配迁移 | STM32L5 移植/验证速查表：从 STM32L1 迁到 STM32L5——RTOS/SDK 适配迁移（STM32L1 → STM32L5 · R02-002） |
| [r02-stm32-l5-porting-003.md](./r02-stm32-l5-porting-003.md) | 移植/验证 | stm32-l5 | 调试引脚与烧录接口迁移 | STM32L5 移植/验证速查表：从 STM32F7 迁到 STM32L5——调试引脚与烧录接口迁移（STM32F7 → STM32L5 · R02-003） |
| [r02-stm32-mp1-pinout-001.md](./r02-stm32-mp1-pinout-001.md) | 引脚映射 | stm32-mp1 | GPIO 输入输出与上下拉 | STM32MP1 引脚映射速查表：GPIO 输入输出与上下拉（STM32MP157A-DK1 · R02-001） |
| [r02-stm32-mp1-pinout-002.md](./r02-stm32-mp1-pinout-002.md) | 引脚映射 | stm32-mp1 | 中断引脚与边沿触发映射 | STM32MP1 引脚映射速查表：中断引脚与边沿触发映射（STM32MP157C-DK2 · R02-002） |
| [r02-stm32-mp1-pinout-003.md](./r02-stm32-mp1-pinout-003.md) | 引脚映射 | stm32-mp1 | 定时器通道与 PWM 输出引脚 | STM32MP1 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32MP157F-DK2 · R02-003） |
| [r02-stm32-mp1-pinout-004.md](./r02-stm32-mp1-pinout-004.md) | 引脚映射 | stm32-mp1 | GPIO 复用 AF 与调试引脚 | STM32MP1 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32MP135F-DK · R02-004） |
| [r02-stm32-mp1-pinout-005.md](./r02-stm32-mp1-pinout-005.md) | 引脚映射 | stm32-mp1 | 低功耗唤醒引脚 | STM32MP1 引脚映射速查表：低功耗唤醒引脚（STM32MP157AAC · R02-005） |
| [r02-stm32-mp1-periph-001.md](./r02-stm32-mp1-periph-001.md) | 外设/寄存器 | stm32-mp1 | TIMx PWM 通道 CCMR/CCR/CCER | STM32MP1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32MP157A-DK1 · R02-001） |
| [r02-stm32-mp1-periph-002.md](./r02-stm32-mp1-periph-002.md) | 外设/寄存器 | stm32-mp1 | 高级定时器死区与刹车 BDTR | STM32MP1 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32MP157C-DK2 · R02-002） |
| [r02-stm32-mp1-periph-003.md](./r02-stm32-mp1-periph-003.md) | 外设/寄存器 | stm32-mp1 | 低功耗模式与唤醒寄存器 | STM32MP1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32MP157F-DK2 · R02-003） |
| [r02-stm32-mp1-periph-004.md](./r02-stm32-mp1-periph-004.md) | 外设/寄存器 | stm32-mp1 | IWDG/WWDG 看门狗寄存器 | STM32MP1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32MP135F-DK · R02-004） |
| [r02-stm32-mp1-periph-005.md](./r02-stm32-mp1-periph-005.md) | 外设/寄存器 | stm32-mp1 | 外设时钟使能与复位 | STM32MP1 外设/寄存器速查表：外设时钟使能与复位（STM32MP157AAC · R02-005） |
| [r02-stm32-mp1-wiring-001.md](./r02-stm32-mp1-wiring-001.md) | 模块接线 | stm32-mp1 | 光敏/LDR 与 ADC 分压 | STM32MP1 模块接线速查表：光敏/LDR 与 ADC 分压（STM32MP157A-DK1 · R02-001） |
| [r02-stm32-mp1-wiring-002.md](./r02-stm32-mp1-wiring-002.md) | 模块接线 | stm32-mp1 | 1-Wire DS18B20 温度传感器 | STM32MP1 模块接线速查表：1-Wire DS18B20 温度传感器（STM32MP157C-DK2 · R02-002） |
| [r02-stm32-mp1-wiring-003.md](./r02-stm32-mp1-wiring-003.md) | 模块接线 | stm32-mp1 | 电机驱动 A4988/TB6612 | STM32MP1 模块接线速查表：电机驱动 A4988/TB6612（STM32MP157F-DK2 · R02-003） |
| [r02-stm32-mp1-toolchain-001.md](./r02-stm32-mp1-toolchain-001.md) | 工具链命令 | stm32-mp1 | CMake/Kconfig 配置 | STM32MP1 工具链命令速查表：CMake/Kconfig 配置（STM32MP157A-DK1 · R02-001） |
| [r02-stm32-mp1-toolchain-002.md](./r02-stm32-mp1-toolchain-002.md) | 工具链命令 | stm32-mp1 | OpenOCD/GDB 脚本 | STM32MP1 工具链命令速查表：OpenOCD/GDB 脚本（STM32MP157C-DK2 · R02-002） |
| [r02-stm32-mp1-toolchain-003.md](./r02-stm32-mp1-toolchain-003.md) | 工具链命令 | stm32-mp1 | USB/串口设备权限排查 | STM32MP1 工具链命令速查表：USB/串口设备权限排查（STM32MP157F-DK2 · R02-003） |
| [r02-stm32-mp1-toolchain-004.md](./r02-stm32-mp1-toolchain-004.md) | 工具链命令 | stm32-mp1 | 批量编译与复现构建 | STM32MP1 工具链命令速查表：批量编译与复现构建（STM32MP135F-DK · R02-004） |
| [r02-stm32-mp1-error-001.md](./r02-stm32-mp1-error-001.md) | 错误码 | stm32-mp1 | HardFault/崩溃与栈溢出 | STM32MP1 错误码速查表：HardFault/崩溃与栈溢出（STM32MP157A-DK1 · R02-001） |
| [r02-stm32-mp1-error-002.md](./r02-stm32-mp1-error-002.md) | 错误码 | stm32-mp1 | GPIO 输出无效/引脚占用 | STM32MP1 错误码速查表：GPIO 输出无效/引脚占用（STM32MP157C-DK2 · R02-002） |
| [r02-stm32-mp1-error-003.md](./r02-stm32-mp1-error-003.md) | 错误码 | stm32-mp1 | 中断不进与中断风暴 | STM32MP1 错误码速查表：中断不进与中断风暴（STM32MP157F-DK2 · R02-003） |
| [r02-stm32-mp1-api-001.md](./r02-stm32-mp1-api-001.md) | API 对照 | stm32-mp1 | 低功耗进入与唤醒 API | STM32MP1 API 对照速查表：低功耗进入与唤醒 API（STM32MP157A-DK1 · R02-001） |
| [r02-stm32-mp1-api-002.md](./r02-stm32-mp1-api-002.md) | API 对照 | stm32-mp1 | 看门狗 API | STM32MP1 API 对照速查表：看门狗 API（STM32MP157C-DK2 · R02-002） |
| [r02-stm32-mp1-api-003.md](./r02-stm32-mp1-api-003.md) | API 对照 | stm32-mp1 | RTC/低功耗定时 API | STM32MP1 API 对照速查表：RTC/低功耗定时 API（STM32MP157F-DK2 · R02-003） |
| [r02-stm32-mp1-porting-001.md](./r02-stm32-mp1-porting-001.md) | 移植/验证 | stm32-mp1 | 引脚复用与启动约束迁移 | STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——引脚复用与启动约束迁移（STM32L5 → STM32MP1 · R02-001） |
| [r02-stm32-mp1-porting-002.md](./r02-stm32-mp1-porting-002.md) | 移植/验证 | stm32-mp1 | RTOS/SDK 适配迁移 | STM32MP1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32MP1——RTOS/SDK 适配迁移（STM32L4/L4+ → STM32MP1 · R02-002） |
| [r02-stm32-u0-u5-pinout-001.md](./r02-stm32-u0-u5-pinout-001.md) | 引脚映射 | stm32-u0-u5 | GPIO 输入输出与上下拉 | STM32U0/U5 引脚映射速查表：GPIO 输入输出与上下拉（STM32U083RCT6 · R02-001） |
| [r02-stm32-u0-u5-pinout-002.md](./r02-stm32-u0-u5-pinout-002.md) | 引脚映射 | stm32-u0-u5 | 中断引脚与边沿触发映射 | STM32U0/U5 引脚映射速查表：中断引脚与边沿触发映射（STM32U545CET6 · R02-002） |
| [r02-stm32-u0-u5-pinout-003.md](./r02-stm32-u0-u5-pinout-003.md) | 引脚映射 | stm32-u0-u5 | 定时器通道与 PWM 输出引脚 | STM32U0/U5 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32U575ZIT6 · R02-003） |
| [r02-stm32-u0-u5-pinout-004.md](./r02-stm32-u0-u5-pinout-004.md) | 引脚映射 | stm32-u0-u5 | GPIO 复用 AF 与调试引脚 | STM32U0/U5 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32U599J-DK · R02-004） |
| [r02-stm32-u0-u5-pinout-005.md](./r02-stm32-u0-u5-pinout-005.md) | 引脚映射 | stm32-u0-u5 | 低功耗唤醒引脚 | STM32U0/U5 引脚映射速查表：低功耗唤醒引脚（Nucleo-U575ZI-Q · R02-005） |
| [r02-stm32-u0-u5-pinout-006.md](./r02-stm32-u0-u5-pinout-006.md) | 引脚映射 | stm32-u0-u5 | 启动/Strapping 与复位引脚 | STM32U0/U5 引脚映射速查表：启动/Strapping 与复位引脚（STM32U083RCT6 · R02-006） |
| [r02-stm32-u0-u5-pinout-007.md](./r02-stm32-u0-u5-pinout-007.md) | 引脚映射 | stm32-u0-u5 | ADC/模拟输入与参考电压 | STM32U0/U5 引脚映射速查表：ADC/模拟输入与参考电压（STM32U545CET6 · R02-007） |
| [r02-stm32-u0-u5-periph-001.md](./r02-stm32-u0-u5-periph-001.md) | 外设/寄存器 | stm32-u0-u5 | TIMx PWM 通道 CCMR/CCR/CCER | STM32U0/U5 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32U083RCT6 · R02-001） |
| [r02-stm32-u0-u5-periph-002.md](./r02-stm32-u0-u5-periph-002.md) | 外设/寄存器 | stm32-u0-u5 | 高级定时器死区与刹车 BDTR | STM32U0/U5 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32U545CET6 · R02-002） |
| [r02-stm32-u0-u5-periph-003.md](./r02-stm32-u0-u5-periph-003.md) | 外设/寄存器 | stm32-u0-u5 | 低功耗模式与唤醒寄存器 | STM32U0/U5 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32U575ZIT6 · R02-003） |
| [r02-stm32-u0-u5-periph-004.md](./r02-stm32-u0-u5-periph-004.md) | 外设/寄存器 | stm32-u0-u5 | IWDG/WWDG 看门狗寄存器 | STM32U0/U5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32U599J-DK · R02-004） |
| [r02-stm32-u0-u5-periph-005.md](./r02-stm32-u0-u5-periph-005.md) | 外设/寄存器 | stm32-u0-u5 | 外设时钟使能与复位 | STM32U0/U5 外设/寄存器速查表：外设时钟使能与复位（Nucleo-U575ZI-Q · R02-005） |
| [r02-stm32-u0-u5-periph-006.md](./r02-stm32-u0-u5-periph-006.md) | 外设/寄存器 | stm32-u0-u5 | 引脚复用 AFR 寄存器 | STM32U0/U5 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32U083RCT6 · R02-006） |
| [r02-stm32-u0-u5-periph-007.md](./r02-stm32-u0-u5-periph-007.md) | 外设/寄存器 | stm32-u0-u5 | TIMx 输入捕获/编码器模式 | STM32U0/U5 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32U545CET6 · R02-007） |
| [r02-stm32-u0-u5-wiring-001.md](./r02-stm32-u0-u5-wiring-001.md) | 模块接线 | stm32-u0-u5 | 光敏/LDR 与 ADC 分压 | STM32U0/U5 模块接线速查表：光敏/LDR 与 ADC 分压（STM32U083RCT6 · R02-001） |
| [r02-stm32-u0-u5-wiring-002.md](./r02-stm32-u0-u5-wiring-002.md) | 模块接线 | stm32-u0-u5 | 1-Wire DS18B20 温度传感器 | STM32U0/U5 模块接线速查表：1-Wire DS18B20 温度传感器（STM32U545CET6 · R02-002） |
| [r02-stm32-u0-u5-wiring-003.md](./r02-stm32-u0-u5-wiring-003.md) | 模块接线 | stm32-u0-u5 | 电机驱动 A4988/TB6612 | STM32U0/U5 模块接线速查表：电机驱动 A4988/TB6612（STM32U575ZIT6 · R02-003） |
| [r02-stm32-u0-u5-wiring-004.md](./r02-stm32-u0-u5-wiring-004.md) | 模块接线 | stm32-u0-u5 | 旋转编码器 + 定时器正交解码 | STM32U0/U5 模块接线速查表：旋转编码器 + 定时器正交解码（STM32U599J-DK · R02-004） |
| [r02-stm32-u0-u5-toolchain-001.md](./r02-stm32-u0-u5-toolchain-001.md) | 工具链命令 | stm32-u0-u5 | CMake/Kconfig 配置 | STM32U0/U5 工具链命令速查表：CMake/Kconfig 配置（STM32U083RCT6 · R02-001） |
| [r02-stm32-u0-u5-toolchain-002.md](./r02-stm32-u0-u5-toolchain-002.md) | 工具链命令 | stm32-u0-u5 | OpenOCD/GDB 脚本 | STM32U0/U5 工具链命令速查表：OpenOCD/GDB 脚本（STM32U545CET6 · R02-002） |
| [r02-stm32-u0-u5-toolchain-003.md](./r02-stm32-u0-u5-toolchain-003.md) | 工具链命令 | stm32-u0-u5 | USB/串口设备权限排查 | STM32U0/U5 工具链命令速查表：USB/串口设备权限排查（STM32U575ZIT6 · R02-003） |
| [r02-stm32-u0-u5-toolchain-004.md](./r02-stm32-u0-u5-toolchain-004.md) | 工具链命令 | stm32-u0-u5 | 批量编译与复现构建 | STM32U0/U5 工具链命令速查表：批量编译与复现构建（STM32U599J-DK · R02-004） |
| [r02-stm32-u0-u5-toolchain-005.md](./r02-stm32-u0-u5-toolchain-005.md) | 工具链命令 | stm32-u0-u5 | 迁移后的工具链切换 | STM32U0/U5 工具链命令速查表：迁移后的工具链切换（Nucleo-U575ZI-Q · R02-005） |
| [r02-stm32-u0-u5-error-001.md](./r02-stm32-u0-u5-error-001.md) | 错误码 | stm32-u0-u5 | HardFault/崩溃与栈溢出 | STM32U0/U5 错误码速查表：HardFault/崩溃与栈溢出（STM32U083RCT6 · R02-001） |
| [r02-stm32-u0-u5-error-002.md](./r02-stm32-u0-u5-error-002.md) | 错误码 | stm32-u0-u5 | GPIO 输出无效/引脚占用 | STM32U0/U5 错误码速查表：GPIO 输出无效/引脚占用（STM32U545CET6 · R02-002） |
| [r02-stm32-u0-u5-error-003.md](./r02-stm32-u0-u5-error-003.md) | 错误码 | stm32-u0-u5 | 中断不进与中断风暴 | STM32U0/U5 错误码速查表：中断不进与中断风暴（STM32U575ZIT6 · R02-003） |
| [r02-stm32-u0-u5-error-004.md](./r02-stm32-u0-u5-error-004.md) | 错误码 | stm32-u0-u5 | 定时器/PWM 无输出 | STM32U0/U5 错误码速查表：定时器/PWM 无输出（STM32U599J-DK · R02-004） |
| [r02-stm32-u0-u5-api-001.md](./r02-stm32-u0-u5-api-001.md) | API 对照 | stm32-u0-u5 | 低功耗进入与唤醒 API | STM32U0/U5 API 对照速查表：低功耗进入与唤醒 API（STM32U083RCT6 · R02-001） |
| [r02-stm32-u0-u5-api-002.md](./r02-stm32-u0-u5-api-002.md) | API 对照 | stm32-u0-u5 | 看门狗 API | STM32U0/U5 API 对照速查表：看门狗 API（STM32U545CET6 · R02-002） |
| [r02-stm32-u0-u5-api-003.md](./r02-stm32-u0-u5-api-003.md) | API 对照 | stm32-u0-u5 | RTC/低功耗定时 API | STM32U0/U5 API 对照速查表：RTC/低功耗定时 API（STM32U575ZIT6 · R02-003） |
| [r02-stm32-u0-u5-api-004.md](./r02-stm32-u0-u5-api-004.md) | API 对照 | stm32-u0-u5 | 外设时钟配置 API | STM32U0/U5 API 对照速查表：外设时钟配置 API（STM32U599J-DK · R02-004） |
| [r02-stm32-u0-u5-api-005.md](./r02-stm32-u0-u5-api-005.md) | API 对照 | stm32-u0-u5 | GPIO 复用/引脚配置 API | STM32U0/U5 API 对照速查表：GPIO 复用/引脚配置 API（Nucleo-U575ZI-Q · R02-005） |
| [r02-stm32-u0-u5-porting-001.md](./r02-stm32-u0-u5-porting-001.md) | 移植/验证 | stm32-u0-u5 | 引脚复用与启动约束迁移 | STM32U0/U5 移植/验证速查表：从 STM32F2 迁到 STM32U0/U5——引脚复用与启动约束迁移（STM32F2 → STM32U0/U5 · R02-001） |
| [r02-stm32-u0-u5-porting-002.md](./r02-stm32-u0-u5-porting-002.md) | 移植/验证 | stm32-u0-u5 | RTOS/SDK 适配迁移 | STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5——RTOS/SDK 适配迁移（STM32WB/WL → STM32U0/U5 · R02-002） |
| [r02-stm32-u0-u5-porting-003.md](./r02-stm32-u0-u5-porting-003.md) | 移植/验证 | stm32-u0-u5 | 调试引脚与烧录接口迁移 | STM32U0/U5 移植/验证速查表：从 STM32F7 迁到 STM32U0/U5——调试引脚与烧录接口迁移（STM32F7 → STM32U0/U5 · R02-003） |
| [r02-stm32-wb-wl-pinout-001.md](./r02-stm32-wb-wl-pinout-001.md) | 引脚映射 | stm32-wb-wl | GPIO 输入输出与上下拉 | STM32WB/WL 引脚映射速查表：GPIO 输入输出与上下拉（STM32WB55RGV6 · R02-001） |
| [r02-stm32-wb-wl-pinout-002.md](./r02-stm32-wb-wl-pinout-002.md) | 引脚映射 | stm32-wb-wl | 中断引脚与边沿触发映射 | STM32WB/WL 引脚映射速查表：中断引脚与边沿触发映射（STM32WB55CGU6 · R02-002） |
| [r02-stm32-wb-wl-pinout-003.md](./r02-stm32-wb-wl-pinout-003.md) | 引脚映射 | stm32-wb-wl | 定时器通道与 PWM 输出引脚 | STM32WB/WL 引脚映射速查表：定时器通道与 PWM 输出引脚（Nucleo-WB55RG · R02-003） |
| [r02-stm32-wb-wl-pinout-004.md](./r02-stm32-wb-wl-pinout-004.md) | 引脚映射 | stm32-wb-wl | GPIO 复用 AF 与调试引脚 | STM32WB/WL 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32WL55JCI6 · R02-004） |
| [r02-stm32-wb-wl-pinout-005.md](./r02-stm32-wb-wl-pinout-005.md) | 引脚映射 | stm32-wb-wl | 低功耗唤醒引脚 | STM32WB/WL 引脚映射速查表：低功耗唤醒引脚（STM32WL55JCI7 · R02-005） |
| [r02-stm32-wb-wl-pinout-006.md](./r02-stm32-wb-wl-pinout-006.md) | 引脚映射 | stm32-wb-wl | 启动/Strapping 与复位引脚 | STM32WB/WL 引脚映射速查表：启动/Strapping 与复位引脚（STM32WB55RGV6 · R02-006） |
| [r02-stm32-wb-wl-pinout-007.md](./r02-stm32-wb-wl-pinout-007.md) | 引脚映射 | stm32-wb-wl | ADC/模拟输入与参考电压 | STM32WB/WL 引脚映射速查表：ADC/模拟输入与参考电压（STM32WB55CGU6 · R02-007） |
| [r02-stm32-wb-wl-periph-001.md](./r02-stm32-wb-wl-periph-001.md) | 外设/寄存器 | stm32-wb-wl | TIMx PWM 通道 CCMR/CCR/CCER | STM32WB/WL 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32WB55RGV6 · R02-001） |
| [r02-stm32-wb-wl-periph-002.md](./r02-stm32-wb-wl-periph-002.md) | 外设/寄存器 | stm32-wb-wl | 高级定时器死区与刹车 BDTR | STM32WB/WL 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32WB55CGU6 · R02-002） |
| [r02-stm32-wb-wl-periph-003.md](./r02-stm32-wb-wl-periph-003.md) | 外设/寄存器 | stm32-wb-wl | 低功耗模式与唤醒寄存器 | STM32WB/WL 外设/寄存器速查表：低功耗模式与唤醒寄存器（Nucleo-WB55RG · R02-003） |
| [r02-stm32-wb-wl-periph-004.md](./r02-stm32-wb-wl-periph-004.md) | 外设/寄存器 | stm32-wb-wl | IWDG/WWDG 看门狗寄存器 | STM32WB/WL 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32WL55JCI6 · R02-004） |
| [r02-stm32-wb-wl-periph-005.md](./r02-stm32-wb-wl-periph-005.md) | 外设/寄存器 | stm32-wb-wl | 外设时钟使能与复位 | STM32WB/WL 外设/寄存器速查表：外设时钟使能与复位（STM32WL55JCI7 · R02-005） |
| [r02-stm32-wb-wl-periph-006.md](./r02-stm32-wb-wl-periph-006.md) | 外设/寄存器 | stm32-wb-wl | 引脚复用 AFR 寄存器 | STM32WB/WL 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32WB55RGV6 · R02-006） |
| [r02-stm32-wb-wl-periph-007.md](./r02-stm32-wb-wl-periph-007.md) | 外设/寄存器 | stm32-wb-wl | TIMx 输入捕获/编码器模式 | STM32WB/WL 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32WB55CGU6 · R02-007） |
| [r02-stm32-wb-wl-wiring-001.md](./r02-stm32-wb-wl-wiring-001.md) | 模块接线 | stm32-wb-wl | 光敏/LDR 与 ADC 分压 | STM32WB/WL 模块接线速查表：光敏/LDR 与 ADC 分压（STM32WB55RGV6 · R02-001） |
| [r02-stm32-wb-wl-wiring-002.md](./r02-stm32-wb-wl-wiring-002.md) | 模块接线 | stm32-wb-wl | 1-Wire DS18B20 温度传感器 | STM32WB/WL 模块接线速查表：1-Wire DS18B20 温度传感器（STM32WB55CGU6 · R02-002） |
| [r02-stm32-wb-wl-wiring-003.md](./r02-stm32-wb-wl-wiring-003.md) | 模块接线 | stm32-wb-wl | 电机驱动 A4988/TB6612 | STM32WB/WL 模块接线速查表：电机驱动 A4988/TB6612（Nucleo-WB55RG · R02-003） |
| [r02-stm32-wb-wl-wiring-004.md](./r02-stm32-wb-wl-wiring-004.md) | 模块接线 | stm32-wb-wl | 旋转编码器 + 定时器正交解码 | STM32WB/WL 模块接线速查表：旋转编码器 + 定时器正交解码（STM32WL55JCI6 · R02-004） |
| [r02-stm32-wb-wl-toolchain-001.md](./r02-stm32-wb-wl-toolchain-001.md) | 工具链命令 | stm32-wb-wl | CMake/Kconfig 配置 | STM32WB/WL 工具链命令速查表：CMake/Kconfig 配置（STM32WB55RGV6 · R02-001） |
| [r02-stm32-wb-wl-toolchain-002.md](./r02-stm32-wb-wl-toolchain-002.md) | 工具链命令 | stm32-wb-wl | OpenOCD/GDB 脚本 | STM32WB/WL 工具链命令速查表：OpenOCD/GDB 脚本（STM32WB55CGU6 · R02-002） |
| [r02-stm32-wb-wl-toolchain-003.md](./r02-stm32-wb-wl-toolchain-003.md) | 工具链命令 | stm32-wb-wl | USB/串口设备权限排查 | STM32WB/WL 工具链命令速查表：USB/串口设备权限排查（Nucleo-WB55RG · R02-003） |
| [r02-stm32-wb-wl-toolchain-004.md](./r02-stm32-wb-wl-toolchain-004.md) | 工具链命令 | stm32-wb-wl | 批量编译与复现构建 | STM32WB/WL 工具链命令速查表：批量编译与复现构建（STM32WL55JCI6 · R02-004） |
| [r02-stm32-wb-wl-toolchain-005.md](./r02-stm32-wb-wl-toolchain-005.md) | 工具链命令 | stm32-wb-wl | 迁移后的工具链切换 | STM32WB/WL 工具链命令速查表：迁移后的工具链切换（STM32WL55JCI7 · R02-005） |
| [r02-stm32-wb-wl-toolchain-006.md](./r02-stm32-wb-wl-toolchain-006.md) | 工具链命令 | stm32-wb-wl | SDK 安装与版本检查 | STM32WB/WL 工具链命令速查表：SDK 安装与版本检查（STM32WB55RGV6 · R02-006） |
| [r02-stm32-wb-wl-error-001.md](./r02-stm32-wb-wl-error-001.md) | 错误码 | stm32-wb-wl | HardFault/崩溃与栈溢出 | STM32WB/WL 错误码速查表：HardFault/崩溃与栈溢出（STM32WB55RGV6 · R02-001） |
| [r02-stm32-wb-wl-error-002.md](./r02-stm32-wb-wl-error-002.md) | 错误码 | stm32-wb-wl | GPIO 输出无效/引脚占用 | STM32WB/WL 错误码速查表：GPIO 输出无效/引脚占用（STM32WB55CGU6 · R02-002） |
| [r02-stm32-wb-wl-error-003.md](./r02-stm32-wb-wl-error-003.md) | 错误码 | stm32-wb-wl | 中断不进与中断风暴 | STM32WB/WL 错误码速查表：中断不进与中断风暴（Nucleo-WB55RG · R02-003） |
| [r02-stm32-wb-wl-error-004.md](./r02-stm32-wb-wl-error-004.md) | 错误码 | stm32-wb-wl | 定时器/PWM 无输出 | STM32WB/WL 错误码速查表：定时器/PWM 无输出（STM32WL55JCI6 · R02-004） |
| [r02-stm32-wb-wl-api-001.md](./r02-stm32-wb-wl-api-001.md) | API 对照 | stm32-wb-wl | 低功耗进入与唤醒 API | STM32WB/WL API 对照速查表：低功耗进入与唤醒 API（STM32WB55RGV6 · R02-001） |
| [r02-stm32-wb-wl-api-002.md](./r02-stm32-wb-wl-api-002.md) | API 对照 | stm32-wb-wl | 看门狗 API | STM32WB/WL API 对照速查表：看门狗 API（STM32WB55CGU6 · R02-002） |
| [r02-stm32-wb-wl-api-003.md](./r02-stm32-wb-wl-api-003.md) | API 对照 | stm32-wb-wl | RTC/低功耗定时 API | STM32WB/WL API 对照速查表：RTC/低功耗定时 API（Nucleo-WB55RG · R02-003） |
| [r02-stm32-wb-wl-api-004.md](./r02-stm32-wb-wl-api-004.md) | API 对照 | stm32-wb-wl | 外设时钟配置 API | STM32WB/WL API 对照速查表：外设时钟配置 API（STM32WL55JCI6 · R02-004） |
| [r02-stm32-wb-wl-porting-001.md](./r02-stm32-wb-wl-porting-001.md) | 移植/验证 | stm32-wb-wl | 引脚复用与启动约束迁移 | STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——引脚复用与启动约束迁移（STM32H5 → STM32WB/WL · R02-001） |
| [r02-stm32-wb-wl-porting-002.md](./r02-stm32-wb-wl-porting-002.md) | 移植/验证 | stm32-wb-wl | RTOS/SDK 适配迁移 | STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——RTOS/SDK 适配迁移（STM32H5 → STM32WB/WL · R02-002） |
| [r02-stm32-wb-wl-porting-003.md](./r02-stm32-wb-wl-porting-003.md) | 移植/验证 | stm32-wb-wl | 调试引脚与烧录接口迁移 | STM32WB/WL 移植/验证速查表：从 STM32L5 迁到 STM32WB/WL——调试引脚与烧录接口迁移（STM32L5 → STM32WB/WL · R02-003） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 700 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 18 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| stm32-f0 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f1 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 6、API 对照 7、移植/验证 4 |
| stm32-f2 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-f3 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f4 | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 8、移植/验证 5 |
| stm32-f7 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-g0 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |
| stm32-g4 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 7、API 对照 6、移植/验证 4 |
| stm32-h5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-h7 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 6、工具链命令 8、错误码 7、API 对照 7、移植/验证 5 |
| stm32-l0 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-l1 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-l4 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-l5 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-u0-u5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-wb-wl | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 6、错误码 4、API 对照 4、移植/验证 3 |
| stm32-mp1 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 4、错误码 3、API 对照 3、移植/验证 2 |
| stm32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 4、工具链命令 4、错误码 4、API 对照 4、移植/验证 2 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-stm32-cross-pinout-001.md](./r03-stm32-cross-pinout-001.md) | 引脚映射 | stm32-cross | CAN：CAN 错误帧与总线故障引脚排查 | STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：CAN 错误帧与总线故障引脚排查（STM32F1 ↔ STM32F4 · R03-001） |
| [r03-stm32-cross-pinout-002.md](./r03-stm32-cross-pinout-002.md) | 引脚映射 | stm32-cross | I2C：I2C SDA/SCL 引脚映射与上拉位置 | STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（STM32F1 ↔ STM32G4 · R03-002） |
| [r03-stm32-cross-pinout-003.md](./r03-stm32-cross-pinout-003.md) | 引脚映射 | stm32-cross | I2C：I2C 多实例引脚复用与重映射 | STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：I2C 多实例引脚复用与重映射（STM32F1 ↔ STM32H7 · R03-003） |
| [r03-stm32-cross-pinout-004.md](./r03-stm32-cross-pinout-004.md) | 引脚映射 | stm32-cross | I2C：I2C 开漏输出与 5V 电平转换引脚 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（STM32F1 ↔ STM32L4/L4+ · R03-004） |
| [r03-stm32-cross-pinout-005.md](./r03-stm32-cross-pinout-005.md) | 引脚映射 | stm32-cross | I2C：I2C 时钟拉伸与总线恢复引脚 | STM32 跨系列｜STM32F1 ↔ STM32G0 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（STM32F1 ↔ STM32G0 · R03-005） |
| [r03-stm32-cross-pinout-006.md](./r03-stm32-cross-pinout-006.md) | 引脚映射 | stm32-cross | I2C：I2C 地址扫描与冲突排查引脚 | STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32F4 ↔ STM32G4 · R03-006） |
| [r03-stm32-cross-periph-001.md](./r03-stm32-cross-periph-001.md) | 外设/寄存器 | stm32-cross | I2C：I2C 从机地址过滤与双地址配置 | STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（STM32F1 ↔ STM32H7 · R03-001） |
| [r03-stm32-cross-periph-002.md](./r03-stm32-cross-periph-002.md) | 外设/寄存器 | stm32-cross | SPI：SPI 控制寄存器 CR1/CR2 配置 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（STM32F1 ↔ STM32L4/L4+ · R03-002） |
| [r03-stm32-cross-periph-003.md](./r03-stm32-cross-periph-003.md) | 外设/寄存器 | stm32-cross | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STM32F1 ↔ STM32G0 · R03-003） |
| [r03-stm32-cross-periph-004.md](./r03-stm32-cross-periph-004.md) | 外设/寄存器 | stm32-cross | SPI：SPI 波特率预分频与时钟模式 | STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：SPI 波特率预分频与时钟模式（STM32F4 ↔ STM32G4 · R03-004） |
| [r03-stm32-cross-periph-005.md](./r03-stm32-cross-periph-005.md) | 外设/寄存器 | stm32-cross | SPI：SPI 数据寄存器与 8/16 位帧 | STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（STM32F4 ↔ STM32H7 · R03-005） |
| [r03-stm32-cross-periph-006.md](./r03-stm32-cross-periph-006.md) | 外设/寄存器 | stm32-cross | SPI：SPI DMA 发送/接收与中断标志 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32F4 ↔ STM32L4/L4+ · R03-006） |
| [r03-stm32-cross-wiring-001.md](./r03-stm32-cross-wiring-001.md) | 模块接线 | stm32-cross | SPI：SPI SD 卡模块接线与电平 | STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：SPI SD 卡模块接线与电平（STM32F1 ↔ STM32G0 · R03-001） |
| [r03-stm32-cross-wiring-002.md](./r03-stm32-cross-wiring-002.md) | 模块接线 | stm32-cross | UART：USB-TTL 串口模块接线与共地 | STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：USB-TTL 串口模块接线与共地（STM32F4 ↔ STM32G4 · R03-002） |
| [r03-stm32-cross-wiring-003.md](./r03-stm32-cross-wiring-003.md) | 模块接线 | stm32-cross | UART：UART GPS/蓝牙模块接线 | STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：UART GPS/蓝牙模块接线（STM32F4 ↔ STM32H7 · R03-003） |
| [r03-stm32-cross-wiring-004.md](./r03-stm32-cross-wiring-004.md) | 模块接线 | stm32-cross | UART：UART RS232 电平转换接线 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：UART RS232 电平转换接线（STM32F4 ↔ STM32L4/L4+ · R03-004） |
| [r03-stm32-cross-toolchain-001.md](./r03-stm32-cross-toolchain-001.md) | 工具链命令 | stm32-cross | UART：UART 协议解析与校验脚本命令 | STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：UART 协议解析与校验脚本命令（STM32F4 ↔ STM32H7 · R03-001） |
| [r03-stm32-cross-toolchain-002.md](./r03-stm32-cross-toolchain-002.md) | 工具链命令 | stm32-cross | CAN：CAN 接口配置与 bitrate 设置命令 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32F4 ↔ STM32L4/L4+ · R03-002） |
| [r03-stm32-cross-toolchain-003.md](./r03-stm32-cross-toolchain-003.md) | 工具链命令 | stm32-cross | CAN：CAN 报文收发 candump/cansend 命令 | STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32F4 ↔ STM32G0 · R03-003） |
| [r03-stm32-cross-toolchain-004.md](./r03-stm32-cross-toolchain-004.md) | 工具链命令 | stm32-cross | CAN：CAN 错误计数与状态查询命令 | STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：CAN 错误计数与状态查询命令（STM32G4 ↔ STM32H7 · R03-004） |
| [r03-stm32-cross-error-001.md](./r03-stm32-cross-error-001.md) | 错误码 | stm32-cross | CAN：CAN 隔离器/共模干扰错误 | STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：CAN 隔离器/共模干扰错误（STM32F4 ↔ STM32G0 · R03-001） |
| [r03-stm32-cross-error-002.md](./r03-stm32-cross-error-002.md) | 错误码 | stm32-cross | I2C：I2C NACK/地址无应答错误 | STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：I2C NACK/地址无应答错误（STM32G4 ↔ STM32H7 · R03-002） |
| [r03-stm32-cross-error-003.md](./r03-stm32-cross-error-003.md) | 错误码 | stm32-cross | I2C：I2C 仲裁丢失与多主冲突 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：I2C 仲裁丢失与多主冲突（STM32G4 ↔ STM32L4/L4+ · R03-003） |
| [r03-stm32-cross-error-004.md](./r03-stm32-cross-error-004.md) | 错误码 | stm32-cross | I2C：I2C 总线忙/SCL 被拉低超时 | STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：I2C 总线忙/SCL 被拉低超时（STM32G4 ↔ STM32G0 · R03-004） |
| [r03-stm32-cross-api-001.md](./r03-stm32-cross-api-001.md) | API 对照 | stm32-cross | I2C：I2C 不同 SDK 版本 API 差异 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32G4 ↔ STM32L4/L4+ · R03-001） |
| [r03-stm32-cross-api-002.md](./r03-stm32-cross-api-002.md) | API 对照 | stm32-cross | SPI：SPI 主机初始化与模式 API | STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：SPI 主机初始化与模式 API（STM32G4 ↔ STM32G0 · R03-002） |
| [r03-stm32-cross-api-003.md](./r03-stm32-cross-api-003.md) | API 对照 | stm32-cross | SPI：SPI 阻塞发送/接收/全双工 API | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32H7 ↔ STM32L4/L4+ · R03-003） |
| [r03-stm32-cross-api-004.md](./r03-stm32-cross-api-004.md) | API 对照 | stm32-cross | SPI：SPI DMA/中断传输 API | STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：SPI DMA/中断传输 API（STM32H7 ↔ STM32G0 · R03-004） |
| [r03-stm32-cross-porting-001.md](./r03-stm32-cross-porting-001.md) | 移植/验证 | stm32-cross | SPI：SPI 四线 QSPI 迁移 | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——SPI 四线 QSPI 迁移（STM32H7 ↔ STM32L4/L4+ · R03-001） |
| [r03-stm32-cross-porting-002.md](./r03-stm32-cross-porting-002.md) | 移植/验证 | stm32-cross | UART：UART 初始化/波特率迁移 | STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——UART 初始化/波特率迁移（STM32H7 ↔ STM32G0 · R03-002） |
| [r03-stm32-f0-pinout-001.md](./r03-stm32-f0-pinout-001.md) | 引脚映射 | stm32-f0 | UART：LPUART/低功耗串口引脚与唤醒 | STM32F0 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（STM32F030F4P6 · R03-001） |
| [r03-stm32-f0-pinout-002.md](./r03-stm32-f0-pinout-002.md) | 引脚映射 | stm32-f0 | UART：UART 多实例复用与引脚重映射 | STM32F0 引脚映射速查表：UART 多实例复用与引脚重映射（STM32F030C8T6 · R03-002） |
| [r03-stm32-f0-pinout-003.md](./r03-stm32-f0-pinout-003.md) | 引脚映射 | stm32-f0 | UART：UART 隔离/浪涌保护与共地引脚 | STM32F0 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STM32F072CBT6 · R03-003） |
| [r03-stm32-f0-pinout-004.md](./r03-stm32-f0-pinout-004.md) | 引脚映射 | stm32-f0 | UART：UART 波特率误差与晶振时钟引脚 | STM32F0 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Nucleo-F030R8 · R03-004） |
| [r03-stm32-f0-pinout-005.md](./r03-stm32-f0-pinout-005.md) | 引脚映射 | stm32-f0 | CAN：CAN TX/RX 收发器引脚与终端电阻 | STM32F0 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（STM32F070F6P6 · R03-005） |
| [r03-stm32-f0-pinout-006.md](./r03-stm32-f0-pinout-006.md) | 引脚映射 | stm32-f0 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | STM32F0 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（STM32F030F4P6 · R03-006） |
| [r03-stm32-f0-pinout-007.md](./r03-stm32-f0-pinout-007.md) | 引脚映射 | stm32-f0 | CAN：CAN 隔离收发器与共模电感引脚 | STM32F0 引脚映射速查表：CAN 隔离收发器与共模电感引脚（STM32F030C8T6 · R03-007） |
| [r03-stm32-f0-periph-001.md](./r03-stm32-f0-periph-001.md) | 外设/寄存器 | stm32-f0 | CAN：CAN 中断使能与错误状态寄存器 | STM32F0 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（STM32F030F4P6 · R03-001） |
| [r03-stm32-f0-periph-002.md](./r03-stm32-f0-periph-002.md) | 外设/寄存器 | stm32-f0 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | STM32F0 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STM32F030C8T6 · R03-002） |
| [r03-stm32-f0-periph-003.md](./r03-stm32-f0-periph-003.md) | 外设/寄存器 | stm32-f0 | CAN：CAN 2.0B 位定时与帧格式 | STM32F0 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STM32F072CBT6 · R03-003） |
| [r03-stm32-f0-periph-004.md](./r03-stm32-f0-periph-004.md) | 外设/寄存器 | stm32-f0 | CAN：CAN 收发器待机/使能与唤醒寄存器 | STM32F0 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（Nucleo-F030R8 · R03-004） |
| [r03-stm32-f0-periph-005.md](./r03-stm32-f0-periph-005.md) | 外设/寄存器 | stm32-f0 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | STM32F0 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（STM32F070F6P6 · R03-005） |
| [r03-stm32-f0-periph-006.md](./r03-stm32-f0-periph-006.md) | 外设/寄存器 | stm32-f0 | I2C：I2C 地址寄存器与读写位配置 | STM32F0 外设/寄存器速查表：I2C 地址寄存器与读写位配置（STM32F030F4P6 · R03-006） |
| [r03-stm32-f0-periph-007.md](./r03-stm32-f0-periph-007.md) | 外设/寄存器 | stm32-f0 | I2C：I2C 时钟分频/时序寄存器计算 | STM32F0 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（STM32F030C8T6 · R03-007） |
| [r03-stm32-f0-wiring-001.md](./r03-stm32-f0-wiring-001.md) | 模块接线 | stm32-f0 | I2C：I2C 隔离器与共地处理 | STM32F0 模块接线速查表：I2C 隔离器与共地处理（STM32F030F4P6 · R03-001） |
| [r03-stm32-f0-wiring-002.md](./r03-stm32-f0-wiring-002.md) | 模块接线 | stm32-f0 | I2C：I2C 时钟拉伸模块与挂死恢复 | STM32F0 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（STM32F030C8T6 · R03-002） |
| [r03-stm32-f0-wiring-003.md](./r03-stm32-f0-wiring-003.md) | 模块接线 | stm32-f0 | I2C：I2C 上拉电阻选型与总线电容 | STM32F0 模块接线速查表：I2C 上拉电阻选型与总线电容（STM32F072CBT6 · R03-003） |
| [r03-stm32-f0-wiring-004.md](./r03-stm32-f0-wiring-004.md) | 模块接线 | stm32-f0 | I2C：I2C 逻辑分析仪抓包接线 | STM32F0 模块接线速查表：I2C 逻辑分析仪抓包接线（Nucleo-F030R8 · R03-004） |
| [r03-stm32-f0-toolchain-001.md](./r03-stm32-f0-toolchain-001.md) | 工具链命令 | stm32-f0 | SPI：SPI 时钟/CS 波形与示波器测量 | STM32F0 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STM32F030F4P6 · R03-001） |
| [r03-stm32-f0-toolchain-002.md](./r03-stm32-f0-toolchain-002.md) | 工具链命令 | stm32-f0 | SPI：SPI DMA 吞吐测试与性能命令 | STM32F0 工具链命令速查表：SPI DMA 吞吐测试与性能命令（STM32F030C8T6 · R03-002） |
| [r03-stm32-f0-toolchain-003.md](./r03-stm32-f0-toolchain-003.md) | 工具链命令 | stm32-f0 | SPI：SPI 设备树/spidev 测试命令 | STM32F0 工具链命令速查表：SPI 设备树/spidev 测试命令（STM32F072CBT6 · R03-003） |
| [r03-stm32-f0-toolchain-004.md](./r03-stm32-f0-toolchain-004.md) | 工具链命令 | stm32-f0 | SPI：SPI 错误日志与寄存器 dump 命令 | STM32F0 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（Nucleo-F030R8 · R03-004） |
| [r03-stm32-f0-toolchain-005.md](./r03-stm32-f0-toolchain-005.md) | 工具链命令 | stm32-f0 | UART：UART 串口工具与波特率测试命令 | STM32F0 工具链命令速查表：UART 串口工具与波特率测试命令（STM32F070F6P6 · R03-005） |
| [r03-stm32-f0-error-001.md](./r03-stm32-f0-error-001.md) | 错误码 | stm32-f0 | UART：UART TX/RX 接反/未共地错误 | STM32F0 错误码速查表：UART TX/RX 接反/未共地错误（STM32F030F4P6 · R03-001） |
| [r03-stm32-f0-error-002.md](./r03-stm32-f0-error-002.md) | 错误码 | stm32-f0 | UART：UART 流控 CTS 阻塞/死锁 | STM32F0 错误码速查表：UART 流控 CTS 阻塞/死锁（STM32F030C8T6 · R03-002） |
| [r03-stm32-f0-error-003.md](./r03-stm32-f0-error-003.md) | 错误码 | stm32-f0 | UART：UART DMA+IDLE 丢帧/分包错误 | STM32F0 错误码速查表：UART DMA+IDLE 丢帧/分包错误（STM32F072CBT6 · R03-003） |
| [r03-stm32-f0-error-004.md](./r03-stm32-f0-error-004.md) | 错误码 | stm32-f0 | UART：UART RS485 方向切换丢包错误 | STM32F0 错误码速查表：UART RS485 方向切换丢包错误（Nucleo-F030R8 · R03-004） |
| [r03-stm32-f0-error-005.md](./r03-stm32-f0-error-005.md) | 错误码 | stm32-f0 | CAN：CAN 无 ACK/错误帧与总线关闭 | STM32F0 错误码速查表：CAN 无 ACK/错误帧与总线关闭（STM32F070F6P6 · R03-005） |
| [r03-stm32-f0-api-001.md](./r03-stm32-f0-api-001.md) | API 对照 | stm32-f0 | CAN：CAN 错误状态/恢复 API | STM32F0 API 对照速查表：CAN 错误状态/恢复 API（STM32F030F4P6 · R03-001） |
| [r03-stm32-f0-api-002.md](./r03-stm32-f0-api-002.md) | API 对照 | stm32-f0 | CAN：CAN 2.0B 帧格式与发送 API | STM32F0 API 对照速查表：CAN 2.0B 帧格式与发送 API（STM32F030C8T6 · R03-002） |
| [r03-stm32-f0-api-003.md](./r03-stm32-f0-api-003.md) | API 对照 | stm32-f0 | CAN：CAN 收发器控制/低功耗 API | STM32F0 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F072CBT6 · R03-003） |
| [r03-stm32-f0-api-004.md](./r03-stm32-f0-api-004.md) | API 对照 | stm32-f0 | CAN：CAN 不同 SDK/协议栈 API 差异 | STM32F0 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（Nucleo-F030R8 · R03-004） |
| [r03-stm32-f0-porting-001.md](./r03-stm32-f0-porting-001.md) | 移植/验证 | stm32-f0 | I2C：I2C 错误码与恢复逻辑迁移 | STM32F0 移植/验证速查表：从 STM32L1 迁到 STM32F0——I2C 错误码与恢复逻辑迁移（STM32L1 → STM32F0 · R03-001） |
| [r03-stm32-f0-porting-002.md](./r03-stm32-f0-porting-002.md) | 移植/验证 | stm32-f0 | I2C：I2C 从机模式迁移 | STM32F0 移植/验证速查表：从 STM32G4 迁到 STM32F0——I2C 从机模式迁移（STM32G4 → STM32F0 · R03-002） |
| [r03-stm32-f0-porting-003.md](./r03-stm32-f0-porting-003.md) | 移植/验证 | stm32-f0 | I2C：I2C 驱动分层与测试迁移 | STM32F0 移植/验证速查表：从 STM32F2 迁到 STM32F0——I2C 驱动分层与测试迁移（STM32F2 → STM32F0 · R03-003） |
| [r03-stm32-f1-pinout-001.md](./r03-stm32-f1-pinout-001.md) | 引脚映射 | stm32-f1 | UART：UART 隔离/浪涌保护与共地引脚 | STM32F1 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STM32F103C8T6 · R03-001） |
| [r03-stm32-f1-pinout-002.md](./r03-stm32-f1-pinout-002.md) | 引脚映射 | stm32-f1 | UART：UART 波特率误差与晶振时钟引脚 | STM32F1 引脚映射速查表：UART 波特率误差与晶振时钟引脚（STM32F103RBT6 · R03-002） |
| [r03-stm32-f1-pinout-003.md](./r03-stm32-f1-pinout-003.md) | 引脚映射 | stm32-f1 | CAN：CAN TX/RX 收发器引脚与终端电阻 | STM32F1 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（STM32F103ZET6 · R03-003） |
| [r03-stm32-f1-pinout-004.md](./r03-stm32-f1-pinout-004.md) | 引脚映射 | stm32-f1 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | STM32F1 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（Blue Pill F103C8T6 · R03-004） |
| [r03-stm32-f1-pinout-005.md](./r03-stm32-f1-pinout-005.md) | 引脚映射 | stm32-f1 | CAN：CAN 隔离收发器与共模电感引脚 | STM32F1 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Nucleo-F103RB · R03-005） |
| [r03-stm32-f1-pinout-006.md](./r03-stm32-f1-pinout-006.md) | 引脚映射 | stm32-f1 | CAN：CAN 位定时与采样点时钟源引脚 | STM32F1 引脚映射速查表：CAN 位定时与采样点时钟源引脚（STM32F103C8T6 · R03-006） |
| [r03-stm32-f1-pinout-007.md](./r03-stm32-f1-pinout-007.md) | 引脚映射 | stm32-f1 | CAN：CAN 过滤器与接收引脚复用 | STM32F1 引脚映射速查表：CAN 过滤器与接收引脚复用（STM32F103RBT6 · R03-007） |
| [r03-stm32-f1-pinout-008.md](./r03-stm32-f1-pinout-008.md) | 引脚映射 | stm32-f1 | CAN：CAN 低功耗唤醒与待机控制引脚 | STM32F1 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（STM32F103ZET6 · R03-008） |
| [r03-stm32-f1-pinout-009.md](./r03-stm32-f1-pinout-009.md) | 引脚映射 | stm32-f1 | CAN：CAN 总线拓扑、分支长度与终端测量 | STM32F1 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（Blue Pill F103C8T6 · R03-009） |
| [r03-stm32-f1-pinout-010.md](./r03-stm32-f1-pinout-010.md) | 引脚映射 | stm32-f1 | CAN：CAN 错误帧与总线故障引脚排查 | STM32F1 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Nucleo-F103RB · R03-010） |
| [r03-stm32-f1-periph-001.md](./r03-stm32-f1-periph-001.md) | 外设/寄存器 | stm32-f1 | CAN：CAN 2.0B 位定时与帧格式 | STM32F1 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STM32F103C8T6 · R03-001） |
| [r03-stm32-f1-periph-002.md](./r03-stm32-f1-periph-002.md) | 外设/寄存器 | stm32-f1 | CAN：CAN 收发器待机/使能与唤醒寄存器 | STM32F1 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（STM32F103RBT6 · R03-002） |
| [r03-stm32-f1-periph-003.md](./r03-stm32-f1-periph-003.md) | 外设/寄存器 | stm32-f1 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | STM32F1 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（STM32F103ZET6 · R03-003） |
| [r03-stm32-f1-periph-004.md](./r03-stm32-f1-periph-004.md) | 外设/寄存器 | stm32-f1 | I2C：I2C 地址寄存器与读写位配置 | STM32F1 外设/寄存器速查表：I2C 地址寄存器与读写位配置（Blue Pill F103C8T6 · R03-004） |
| [r03-stm32-f1-periph-005.md](./r03-stm32-f1-periph-005.md) | 外设/寄存器 | stm32-f1 | I2C：I2C 时钟分频/时序寄存器计算 | STM32F1 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（Nucleo-F103RB · R03-005） |
| [r03-stm32-f1-periph-006.md](./r03-stm32-f1-periph-006.md) | 外设/寄存器 | stm32-f1 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | STM32F1 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（STM32F103C8T6 · R03-006） |
| [r03-stm32-f1-periph-007.md](./r03-stm32-f1-periph-007.md) | 外设/寄存器 | stm32-f1 | I2C：I2C 中断使能、标志清除与服务函数 | STM32F1 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（STM32F103RBT6 · R03-007） |
| [r03-stm32-f1-periph-008.md](./r03-stm32-f1-periph-008.md) | 外设/寄存器 | stm32-f1 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | STM32F1 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（STM32F103ZET6 · R03-008） |
| [r03-stm32-f1-periph-009.md](./r03-stm32-f1-periph-009.md) | 外设/寄存器 | stm32-f1 | I2C：I2C 时钟拉伸与超时恢复寄存器 | STM32F1 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（Blue Pill F103C8T6 · R03-009） |
| [r03-stm32-f1-periph-010.md](./r03-stm32-f1-periph-010.md) | 外设/寄存器 | stm32-f1 | I2C：I2C 从机地址过滤与双地址配置 | STM32F1 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（Nucleo-F103RB · R03-010） |
| [r03-stm32-f1-wiring-001.md](./r03-stm32-f1-wiring-001.md) | 模块接线 | stm32-f1 | I2C：I2C 上拉电阻选型与总线电容 | STM32F1 模块接线速查表：I2C 上拉电阻选型与总线电容（STM32F103C8T6 · R03-001） |
| [r03-stm32-f1-wiring-002.md](./r03-stm32-f1-wiring-002.md) | 模块接线 | stm32-f1 | I2C：I2C 逻辑分析仪抓包接线 | STM32F1 模块接线速查表：I2C 逻辑分析仪抓包接线（STM32F103RBT6 · R03-002） |
| [r03-stm32-f1-wiring-003.md](./r03-stm32-f1-wiring-003.md) | 模块接线 | stm32-f1 | SPI：SPI TFT/OLED 屏模块接线 | STM32F1 模块接线速查表：SPI TFT/OLED 屏模块接线（STM32F103ZET6 · R03-003） |
| [r03-stm32-f1-wiring-004.md](./r03-stm32-f1-wiring-004.md) | 模块接线 | stm32-f1 | SPI：SPI Flash/EEPROM 模块接线 | STM32F1 模块接线速查表：SPI Flash/EEPROM 模块接线（Blue Pill F103C8T6 · R03-004） |
| [r03-stm32-f1-wiring-005.md](./r03-stm32-f1-wiring-005.md) | 模块接线 | stm32-f1 | SPI：SPI 多从机片选与共用总线 | STM32F1 模块接线速查表：SPI 多从机片选与共用总线（Nucleo-F103RB · R03-005） |
| [r03-stm32-f1-wiring-006.md](./r03-stm32-f1-wiring-006.md) | 模块接线 | stm32-f1 | SPI：SPI 电平转换与串联电阻接线 | STM32F1 模块接线速查表：SPI 电平转换与串联电阻接线（STM32F103C8T6 · R03-006） |
| [r03-stm32-f1-toolchain-001.md](./r03-stm32-f1-toolchain-001.md) | 工具链命令 | stm32-f1 | SPI：SPI 设备树/spidev 测试命令 | STM32F1 工具链命令速查表：SPI 设备树/spidev 测试命令（STM32F103C8T6 · R03-001） |
| [r03-stm32-f1-toolchain-002.md](./r03-stm32-f1-toolchain-002.md) | 工具链命令 | stm32-f1 | SPI：SPI 错误日志与寄存器 dump 命令 | STM32F1 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（STM32F103RBT6 · R03-002） |
| [r03-stm32-f1-toolchain-003.md](./r03-stm32-f1-toolchain-003.md) | 工具链命令 | stm32-f1 | UART：UART 串口工具与波特率测试命令 | STM32F1 工具链命令速查表：UART 串口工具与波特率测试命令（STM32F103ZET6 · R03-003） |
| [r03-stm32-f1-toolchain-004.md](./r03-stm32-f1-toolchain-004.md) | 工具链命令 | stm32-f1 | UART：UART 日志捕获与时间戳命令 | STM32F1 工具链命令速查表：UART 日志捕获与时间戳命令（Blue Pill F103C8T6 · R03-004） |
| [r03-stm32-f1-toolchain-005.md](./r03-stm32-f1-toolchain-005.md) | 工具链命令 | stm32-f1 | UART：UART 回环/收发压力测试命令 | STM32F1 工具链命令速查表：UART 回环/收发压力测试命令（Nucleo-F103RB · R03-005） |
| [r03-stm32-f1-toolchain-006.md](./r03-stm32-f1-toolchain-006.md) | 工具链命令 | stm32-f1 | UART：UART RS485 方向切换测试命令 | STM32F1 工具链命令速查表：UART RS485 方向切换测试命令（STM32F103C8T6 · R03-006） |
| [r03-stm32-f1-toolchain-007.md](./r03-stm32-f1-toolchain-007.md) | 工具链命令 | stm32-f1 | UART：UART DMA/中断吞吐测试命令 | STM32F1 工具链命令速查表：UART DMA/中断吞吐测试命令（STM32F103RBT6 · R03-007） |
| [r03-stm32-f1-error-001.md](./r03-stm32-f1-error-001.md) | 错误码 | stm32-f1 | UART：UART DMA+IDLE 丢帧/分包错误 | STM32F1 错误码速查表：UART DMA+IDLE 丢帧/分包错误（STM32F103C8T6 · R03-001） |
| [r03-stm32-f1-error-002.md](./r03-stm32-f1-error-002.md) | 错误码 | stm32-f1 | UART：UART RS485 方向切换丢包错误 | STM32F1 错误码速查表：UART RS485 方向切换丢包错误（STM32F103RBT6 · R03-002） |
| [r03-stm32-f1-error-003.md](./r03-stm32-f1-error-003.md) | 错误码 | stm32-f1 | CAN：CAN 无 ACK/错误帧与总线关闭 | STM32F1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（STM32F103ZET6 · R03-003） |
| [r03-stm32-f1-error-004.md](./r03-stm32-f1-error-004.md) | 错误码 | stm32-f1 | CAN：CAN 终端缺失与反射错误 | STM32F1 错误码速查表：CAN 终端缺失与反射错误（Blue Pill F103C8T6 · R03-004） |
| [r03-stm32-f1-error-005.md](./r03-stm32-f1-error-005.md) | 错误码 | stm32-f1 | CAN：CAN 位定时/采样点不匹配错误 | STM32F1 错误码速查表：CAN 位定时/采样点不匹配错误（Nucleo-F103RB · R03-005） |
| [r03-stm32-f1-error-006.md](./r03-stm32-f1-error-006.md) | 错误码 | stm32-f1 | CAN：CAN 波特率不匹配与错误被动 | STM32F1 错误码速查表：CAN 波特率不匹配与错误被动（STM32F103C8T6 · R03-006） |
| [r03-stm32-f1-api-001.md](./r03-stm32-f1-api-001.md) | API 对照 | stm32-f1 | CAN：CAN 收发器控制/低功耗 API | STM32F1 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F103C8T6 · R03-001） |
| [r03-stm32-f1-api-002.md](./r03-stm32-f1-api-002.md) | API 对照 | stm32-f1 | CAN：CAN 不同 SDK/协议栈 API 差异 | STM32F1 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F103RBT6 · R03-002） |
| [r03-stm32-f1-api-003.md](./r03-stm32-f1-api-003.md) | API 对照 | stm32-f1 | I2C：I2C 主机初始化与写寄存器 API | STM32F1 API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F103ZET6 · R03-003） |
| [r03-stm32-f1-api-004.md](./r03-stm32-f1-api-004.md) | API 对照 | stm32-f1 | I2C：I2C 读寄存器/批量读写 API | STM32F1 API 对照速查表：I2C 读寄存器/批量读写 API（Blue Pill F103C8T6 · R03-004） |
| [r03-stm32-f1-api-005.md](./r03-stm32-f1-api-005.md) | API 对照 | stm32-f1 | I2C：I2C 设备探测/地址扫描 API | STM32F1 API 对照速查表：I2C 设备探测/地址扫描 API（Nucleo-F103RB · R03-005） |
| [r03-stm32-f1-api-006.md](./r03-stm32-f1-api-006.md) | API 对照 | stm32-f1 | I2C：I2C 中断/回调与异步传输 API | STM32F1 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F103C8T6 · R03-006） |
| [r03-stm32-f1-api-007.md](./r03-stm32-f1-api-007.md) | API 对照 | stm32-f1 | I2C：I2C DMA 传输与超时 API | STM32F1 API 对照速查表：I2C DMA 传输与超时 API（STM32F103RBT6 · R03-007） |
| [r03-stm32-f1-porting-001.md](./r03-stm32-f1-porting-001.md) | 移植/验证 | stm32-f1 | I2C：I2C 驱动分层与测试迁移 | STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——I2C 驱动分层与测试迁移（STM32L0 → STM32F1 · R03-001） |
| [r03-stm32-f1-porting-002.md](./r03-stm32-f1-porting-002.md) | 移植/验证 | stm32-f1 | I2C：I2C 多从机/总线拓扑迁移 | STM32F1 移植/验证速查表：从 STM32G0 迁到 STM32F1——I2C 多从机/总线拓扑迁移（STM32G0 → STM32F1 · R03-002） |
| [r03-stm32-f1-porting-003.md](./r03-stm32-f1-porting-003.md) | 移植/验证 | stm32-f1 | SPI：SPI 主机/模式配置迁移 | STM32F1 移植/验证速查表：从 STM32F4 迁到 STM32F1——SPI 主机/模式配置迁移（STM32F4 → STM32F1 · R03-003） |
| [r03-stm32-f1-porting-004.md](./r03-stm32-f1-porting-004.md) | 移植/验证 | stm32-f1 | SPI：SPI 引脚/CS/电平迁移 | STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——SPI 引脚/CS/电平迁移（STM32L5 → STM32F1 · R03-004） |
| [r03-stm32-f2-pinout-001.md](./r03-stm32-f2-pinout-001.md) | 引脚映射 | stm32-f2 | CAN：CAN 错误帧与总线故障引脚排查 | STM32F2 引脚映射速查表：CAN 错误帧与总线故障引脚排查（STM32F205RGT6 · R03-001） |
| [r03-stm32-f2-pinout-002.md](./r03-stm32-f2-pinout-002.md) | 引脚映射 | stm32-f2 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | STM32F2 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（STM32F207ZGT6 · R03-002） |
| [r03-stm32-f2-pinout-003.md](./r03-stm32-f2-pinout-003.md) | 引脚映射 | stm32-f2 | I2C：I2C 多实例引脚复用与重映射 | STM32F2 引脚映射速查表：I2C 多实例引脚复用与重映射（STM32F215RET6 · R03-003） |
| [r03-stm32-f2-pinout-004.md](./r03-stm32-f2-pinout-004.md) | 引脚映射 | stm32-f2 | I2C：I2C 开漏输出与 5V 电平转换引脚 | STM32F2 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（STM32F205RBT6 · R03-004） |
| [r03-stm32-f2-pinout-005.md](./r03-stm32-f2-pinout-005.md) | 引脚映射 | stm32-f2 | I2C：I2C 时钟拉伸与总线恢复引脚 | STM32F2 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（STM32F207VGT6 · R03-005） |
| [r03-stm32-f2-pinout-006.md](./r03-stm32-f2-pinout-006.md) | 引脚映射 | stm32-f2 | I2C：I2C 地址扫描与冲突排查引脚 | STM32F2 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32F205RGT6 · R03-006） |
| [r03-stm32-f2-periph-001.md](./r03-stm32-f2-periph-001.md) | 外设/寄存器 | stm32-f2 | I2C：I2C 从机地址过滤与双地址配置 | STM32F2 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（STM32F205RGT6 · R03-001） |
| [r03-stm32-f2-periph-002.md](./r03-stm32-f2-periph-002.md) | 外设/寄存器 | stm32-f2 | SPI：SPI 控制寄存器 CR1/CR2 配置 | STM32F2 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（STM32F207ZGT6 · R03-002） |
| [r03-stm32-f2-periph-003.md](./r03-stm32-f2-periph-003.md) | 外设/寄存器 | stm32-f2 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | STM32F2 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STM32F215RET6 · R03-003） |
| [r03-stm32-f2-periph-004.md](./r03-stm32-f2-periph-004.md) | 外设/寄存器 | stm32-f2 | SPI：SPI 波特率预分频与时钟模式 | STM32F2 外设/寄存器速查表：SPI 波特率预分频与时钟模式（STM32F205RBT6 · R03-004） |
| [r03-stm32-f2-periph-005.md](./r03-stm32-f2-periph-005.md) | 外设/寄存器 | stm32-f2 | SPI：SPI 数据寄存器与 8/16 位帧 | STM32F2 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（STM32F207VGT6 · R03-005） |
| [r03-stm32-f2-periph-006.md](./r03-stm32-f2-periph-006.md) | 外设/寄存器 | stm32-f2 | SPI：SPI DMA 发送/接收与中断标志 | STM32F2 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32F205RGT6 · R03-006） |
| [r03-stm32-f2-wiring-001.md](./r03-stm32-f2-wiring-001.md) | 模块接线 | stm32-f2 | SPI：SPI SD 卡模块接线与电平 | STM32F2 模块接线速查表：SPI SD 卡模块接线与电平（STM32F205RGT6 · R03-001） |
| [r03-stm32-f2-wiring-002.md](./r03-stm32-f2-wiring-002.md) | 模块接线 | stm32-f2 | UART：USB-TTL 串口模块接线与共地 | STM32F2 模块接线速查表：USB-TTL 串口模块接线与共地（STM32F207ZGT6 · R03-002） |
| [r03-stm32-f2-wiring-003.md](./r03-stm32-f2-wiring-003.md) | 模块接线 | stm32-f2 | UART：UART GPS/蓝牙模块接线 | STM32F2 模块接线速查表：UART GPS/蓝牙模块接线（STM32F215RET6 · R03-003） |
| [r03-stm32-f2-toolchain-001.md](./r03-stm32-f2-toolchain-001.md) | 工具链命令 | stm32-f2 | UART：UART 协议解析与校验脚本命令 | STM32F2 工具链命令速查表：UART 协议解析与校验脚本命令（STM32F205RGT6 · R03-001） |
| [r03-stm32-f2-toolchain-002.md](./r03-stm32-f2-toolchain-002.md) | 工具链命令 | stm32-f2 | CAN：CAN 接口配置与 bitrate 设置命令 | STM32F2 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32F207ZGT6 · R03-002） |
| [r03-stm32-f2-toolchain-003.md](./r03-stm32-f2-toolchain-003.md) | 工具链命令 | stm32-f2 | CAN：CAN 报文收发 candump/cansend 命令 | STM32F2 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32F215RET6 · R03-003） |
| [r03-stm32-f2-toolchain-004.md](./r03-stm32-f2-toolchain-004.md) | 工具链命令 | stm32-f2 | CAN：CAN 错误计数与状态查询命令 | STM32F2 工具链命令速查表：CAN 错误计数与状态查询命令（STM32F205RBT6 · R03-004） |
| [r03-stm32-f2-error-001.md](./r03-stm32-f2-error-001.md) | 错误码 | stm32-f2 | CAN：CAN 隔离器/共模干扰错误 | STM32F2 错误码速查表：CAN 隔离器/共模干扰错误（STM32F205RGT6 · R03-001） |
| [r03-stm32-f2-error-002.md](./r03-stm32-f2-error-002.md) | 错误码 | stm32-f2 | I2C：I2C NACK/地址无应答错误 | STM32F2 错误码速查表：I2C NACK/地址无应答错误（STM32F207ZGT6 · R03-002） |
| [r03-stm32-f2-error-003.md](./r03-stm32-f2-error-003.md) | 错误码 | stm32-f2 | I2C：I2C 仲裁丢失与多主冲突 | STM32F2 错误码速查表：I2C 仲裁丢失与多主冲突（STM32F215RET6 · R03-003） |
| [r03-stm32-f2-error-004.md](./r03-stm32-f2-error-004.md) | 错误码 | stm32-f2 | I2C：I2C 总线忙/SCL 被拉低超时 | STM32F2 错误码速查表：I2C 总线忙/SCL 被拉低超时（STM32F205RBT6 · R03-004） |
| [r03-stm32-f2-api-001.md](./r03-stm32-f2-api-001.md) | API 对照 | stm32-f2 | I2C：I2C 不同 SDK 版本 API 差异 | STM32F2 API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32F205RGT6 · R03-001） |
| [r03-stm32-f2-api-002.md](./r03-stm32-f2-api-002.md) | API 对照 | stm32-f2 | SPI：SPI 主机初始化与模式 API | STM32F2 API 对照速查表：SPI 主机初始化与模式 API（STM32F207ZGT6 · R03-002） |
| [r03-stm32-f2-api-003.md](./r03-stm32-f2-api-003.md) | API 对照 | stm32-f2 | SPI：SPI 阻塞发送/接收/全双工 API | STM32F2 API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32F215RET6 · R03-003） |
| [r03-stm32-f2-api-004.md](./r03-stm32-f2-api-004.md) | API 对照 | stm32-f2 | SPI：SPI DMA/中断传输 API | STM32F2 API 对照速查表：SPI DMA/中断传输 API（STM32F205RBT6 · R03-004） |
| [r03-stm32-f2-porting-001.md](./r03-stm32-f2-porting-001.md) | 移植/验证 | stm32-f2 | SPI：SPI 四线 QSPI 迁移 | STM32F2 移植/验证速查表：从 STM32WB/WL 迁到 STM32F2——SPI 四线 QSPI 迁移（STM32WB/WL → STM32F2 · R03-001） |
| [r03-stm32-f2-porting-002.md](./r03-stm32-f2-porting-002.md) | 移植/验证 | stm32-f2 | UART：UART 初始化/波特率迁移 | STM32F2 移植/验证速查表：从 STM32H7 迁到 STM32F2——UART 初始化/波特率迁移（STM32H7 → STM32F2 · R03-002） |
| [r03-stm32-f2-porting-003.md](./r03-stm32-f2-porting-003.md) | 移植/验证 | stm32-f2 | UART：UART 引脚/流控迁移 | STM32F2 移植/验证速查表：从 STM32F1 迁到 STM32F2——UART 引脚/流控迁移（STM32F1 → STM32F2 · R03-003） |
| [r03-stm32-f3-pinout-001.md](./r03-stm32-f3-pinout-001.md) | 引脚映射 | stm32-f3 | UART：UART RTS/CTS 硬件流控引脚 | STM32F3 引脚映射速查表：UART RTS/CTS 硬件流控引脚（STM32F303RCT6 · R03-001） |
| [r03-stm32-f3-pinout-002.md](./r03-stm32-f3-pinout-002.md) | 引脚映射 | stm32-f3 | UART：UART RS232/RS485 收发器与方向引脚 | STM32F3 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（STM32F303VCT6 · R03-002） |
| [r03-stm32-f3-pinout-003.md](./r03-stm32-f3-pinout-003.md) | 引脚映射 | stm32-f3 | UART：UART 自动下载与 BOOT 控制引脚 | STM32F3 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（STM32F334R8T6 · R03-003） |
| [r03-stm32-f3-pinout-004.md](./r03-stm32-f3-pinout-004.md) | 引脚映射 | stm32-f3 | UART：LPUART/低功耗串口引脚与唤醒 | STM32F3 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（Nucleo-F303RE · R03-004） |
| [r03-stm32-f3-pinout-005.md](./r03-stm32-f3-pinout-005.md) | 引脚映射 | stm32-f3 | UART：UART 多实例复用与引脚重映射 | STM32F3 引脚映射速查表：UART 多实例复用与引脚重映射（STM32F302R8T6 · R03-005） |
| [r03-stm32-f3-pinout-006.md](./r03-stm32-f3-pinout-006.md) | 引脚映射 | stm32-f3 | UART：UART 隔离/浪涌保护与共地引脚 | STM32F3 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STM32F303RCT6 · R03-006） |
| [r03-stm32-f3-pinout-007.md](./r03-stm32-f3-pinout-007.md) | 引脚映射 | stm32-f3 | UART：UART 波特率误差与晶振时钟引脚 | STM32F3 引脚映射速查表：UART 波特率误差与晶振时钟引脚（STM32F303VCT6 · R03-007） |
| [r03-stm32-f3-periph-001.md](./r03-stm32-f3-periph-001.md) | 外设/寄存器 | stm32-f3 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | STM32F3 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（STM32F303RCT6 · R03-001） |
| [r03-stm32-f3-periph-002.md](./r03-stm32-f3-periph-002.md) | 外设/寄存器 | stm32-f3 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | STM32F3 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STM32F303VCT6 · R03-002） |
| [r03-stm32-f3-periph-003.md](./r03-stm32-f3-periph-003.md) | 外设/寄存器 | stm32-f3 | CAN：CAN 接收过滤器与 FIFO 寄存器 | STM32F3 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（STM32F334R8T6 · R03-003） |
| [r03-stm32-f3-periph-004.md](./r03-stm32-f3-periph-004.md) | 外设/寄存器 | stm32-f3 | CAN：CAN 中断使能与错误状态寄存器 | STM32F3 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（Nucleo-F303RE · R03-004） |
| [r03-stm32-f3-periph-005.md](./r03-stm32-f3-periph-005.md) | 外设/寄存器 | stm32-f3 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | STM32F3 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STM32F302R8T6 · R03-005） |
| [r03-stm32-f3-periph-006.md](./r03-stm32-f3-periph-006.md) | 外设/寄存器 | stm32-f3 | CAN：CAN 2.0B 位定时与帧格式 | STM32F3 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STM32F303RCT6 · R03-006） |
| [r03-stm32-f3-periph-007.md](./r03-stm32-f3-periph-007.md) | 外设/寄存器 | stm32-f3 | CAN：CAN 收发器待机/使能与唤醒寄存器 | STM32F3 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（STM32F303VCT6 · R03-007） |
| [r03-stm32-f3-wiring-001.md](./r03-stm32-f3-wiring-001.md) | 模块接线 | stm32-f3 | I2C：I2C 多从机并联与地址冲突 | STM32F3 模块接线速查表：I2C 多从机并联与地址冲突（STM32F303RCT6 · R03-001） |
| [r03-stm32-f3-wiring-002.md](./r03-stm32-f3-wiring-002.md) | 模块接线 | stm32-f3 | I2C：I2C 电平转换模块 3.3V/5V 接线 | STM32F3 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（STM32F303VCT6 · R03-002） |
| [r03-stm32-f3-wiring-003.md](./r03-stm32-f3-wiring-003.md) | 模块接线 | stm32-f3 | I2C：I2C 长线延长器/缓冲器接线 | STM32F3 模块接线速查表：I2C 长线延长器/缓冲器接线（STM32F334R8T6 · R03-003） |
| [r03-stm32-f3-wiring-004.md](./r03-stm32-f3-wiring-004.md) | 模块接线 | stm32-f3 | I2C：I2C 隔离器与共地处理 | STM32F3 模块接线速查表：I2C 隔离器与共地处理（Nucleo-F303RE · R03-004） |
| [r03-stm32-f3-toolchain-001.md](./r03-stm32-f3-toolchain-001.md) | 工具链命令 | stm32-f3 | SPI：SPI SDK 主机初始化与传输命令 | STM32F3 工具链命令速查表：SPI SDK 主机初始化与传输命令（STM32F303RCT6 · R03-001） |
| [r03-stm32-f3-toolchain-002.md](./r03-stm32-f3-toolchain-002.md) | 工具链命令 | stm32-f3 | SPI：SPI 逻辑分析仪模式解码命令 | STM32F3 工具链命令速查表：SPI 逻辑分析仪模式解码命令（STM32F303VCT6 · R03-002） |
| [r03-stm32-f3-toolchain-003.md](./r03-stm32-f3-toolchain-003.md) | 工具链命令 | stm32-f3 | SPI：SPI Flash ID/读写擦除命令 | STM32F3 工具链命令速查表：SPI Flash ID/读写擦除命令（STM32F334R8T6 · R03-003） |
| [r03-stm32-f3-toolchain-004.md](./r03-stm32-f3-toolchain-004.md) | 工具链命令 | stm32-f3 | SPI：SPI 时钟/CS 波形与示波器测量 | STM32F3 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（Nucleo-F303RE · R03-004） |
| [r03-stm32-f3-toolchain-005.md](./r03-stm32-f3-toolchain-005.md) | 工具链命令 | stm32-f3 | SPI：SPI DMA 吞吐测试与性能命令 | STM32F3 工具链命令速查表：SPI DMA 吞吐测试与性能命令（STM32F302R8T6 · R03-005） |
| [r03-stm32-f3-error-001.md](./r03-stm32-f3-error-001.md) | 错误码 | stm32-f3 | UART：UART 溢出 ORE/接收丢失 | STM32F3 错误码速查表：UART 溢出 ORE/接收丢失（STM32F303RCT6 · R03-001） |
| [r03-stm32-f3-error-002.md](./r03-stm32-f3-error-002.md) | 错误码 | stm32-f3 | UART：UART 校验错误 PE 与配置不匹配 | STM32F3 错误码速查表：UART 校验错误 PE 与配置不匹配（STM32F303VCT6 · R03-002） |
| [r03-stm32-f3-error-003.md](./r03-stm32-f3-error-003.md) | 错误码 | stm32-f3 | UART：UART 波特率误差/乱码错误 | STM32F3 错误码速查表：UART 波特率误差/乱码错误（STM32F334R8T6 · R03-003） |
| [r03-stm32-f3-error-004.md](./r03-stm32-f3-error-004.md) | 错误码 | stm32-f3 | UART：UART TX/RX 接反/未共地错误 | STM32F3 错误码速查表：UART TX/RX 接反/未共地错误（Nucleo-F303RE · R03-004） |
| [r03-stm32-f3-error-005.md](./r03-stm32-f3-error-005.md) | 错误码 | stm32-f3 | UART：UART 流控 CTS 阻塞/死锁 | STM32F3 错误码速查表：UART 流控 CTS 阻塞/死锁（STM32F302R8T6 · R03-005） |
| [r03-stm32-f3-api-001.md](./r03-stm32-f3-api-001.md) | API 对照 | stm32-f3 | CAN：CAN 报文发送 API | STM32F3 API 对照速查表：CAN 报文发送 API（STM32F303RCT6 · R03-001） |
| [r03-stm32-f3-api-002.md](./r03-stm32-f3-api-002.md) | API 对照 | stm32-f3 | CAN：CAN 报文接收与过滤器 API | STM32F3 API 对照速查表：CAN 报文接收与过滤器 API（STM32F303VCT6 · R03-002） |
| [r03-stm32-f3-api-003.md](./r03-stm32-f3-api-003.md) | API 对照 | stm32-f3 | CAN：CAN 中断/回调与错误处理 API | STM32F3 API 对照速查表：CAN 中断/回调与错误处理 API（STM32F334R8T6 · R03-003） |
| [r03-stm32-f3-api-004.md](./r03-stm32-f3-api-004.md) | API 对照 | stm32-f3 | CAN：CAN 错误状态/恢复 API | STM32F3 API 对照速查表：CAN 错误状态/恢复 API（Nucleo-F303RE · R03-004） |
| [r03-stm32-f3-porting-001.md](./r03-stm32-f3-porting-001.md) | 移植/验证 | stm32-f3 | I2C：I2C 引脚/上拉/电平迁移 | STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——I2C 引脚/上拉/电平迁移（STM32WB/WL → STM32F3 · R03-001） |
| [r03-stm32-f3-porting-002.md](./r03-stm32-f3-porting-002.md) | 移植/验证 | stm32-f3 | I2C：I2C 时钟/时序与地址迁移 | STM32F3 移植/验证速查表：从 STM32H7 迁到 STM32F3——I2C 时钟/时序与地址迁移（STM32H7 → STM32F3 · R03-002） |
| [r03-stm32-f3-porting-003.md](./r03-stm32-f3-porting-003.md) | 移植/验证 | stm32-f3 | I2C：I2C 中断/DMA 迁移 | STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——I2C 中断/DMA 迁移（STM32WB/WL → STM32F3 · R03-003） |
| [r03-stm32-f4-pinout-001.md](./r03-stm32-f4-pinout-001.md) | 引脚映射 | stm32-f4 | UART：LPUART/低功耗串口引脚与唤醒 | STM32F4 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（STM32F407VGT6 · R03-001） |
| [r03-stm32-f4-pinout-002.md](./r03-stm32-f4-pinout-002.md) | 引脚映射 | stm32-f4 | UART：UART 多实例复用与引脚重映射 | STM32F4 引脚映射速查表：UART 多实例复用与引脚重映射（STM32F405RGT6 · R03-002） |
| [r03-stm32-f4-pinout-003.md](./r03-stm32-f4-pinout-003.md) | 引脚映射 | stm32-f4 | UART：UART 隔离/浪涌保护与共地引脚 | STM32F4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STM32F411CEU6 · R03-003） |
| [r03-stm32-f4-pinout-004.md](./r03-stm32-f4-pinout-004.md) | 引脚映射 | stm32-f4 | UART：UART 波特率误差与晶振时钟引脚 | STM32F4 引脚映射速查表：UART 波特率误差与晶振时钟引脚（STM32F429IGT6 · R03-004） |
| [r03-stm32-f4-pinout-005.md](./r03-stm32-f4-pinout-005.md) | 引脚映射 | stm32-f4 | CAN：CAN TX/RX 收发器引脚与终端电阻 | STM32F4 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（Discovery STM32F407G-DISC1 · R03-005） |
| [r03-stm32-f4-pinout-006.md](./r03-stm32-f4-pinout-006.md) | 引脚映射 | stm32-f4 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | STM32F4 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（STM32F407VGT6 · R03-006） |
| [r03-stm32-f4-pinout-007.md](./r03-stm32-f4-pinout-007.md) | 引脚映射 | stm32-f4 | CAN：CAN 隔离收发器与共模电感引脚 | STM32F4 引脚映射速查表：CAN 隔离收发器与共模电感引脚（STM32F405RGT6 · R03-007） |
| [r03-stm32-f4-pinout-008.md](./r03-stm32-f4-pinout-008.md) | 引脚映射 | stm32-f4 | CAN：CAN 位定时与采样点时钟源引脚 | STM32F4 引脚映射速查表：CAN 位定时与采样点时钟源引脚（STM32F411CEU6 · R03-008） |
| [r03-stm32-f4-pinout-009.md](./r03-stm32-f4-pinout-009.md) | 引脚映射 | stm32-f4 | CAN：CAN 过滤器与接收引脚复用 | STM32F4 引脚映射速查表：CAN 过滤器与接收引脚复用（STM32F429IGT6 · R03-009） |
| [r03-stm32-f4-pinout-010.md](./r03-stm32-f4-pinout-010.md) | 引脚映射 | stm32-f4 | CAN：CAN 低功耗唤醒与待机控制引脚 | STM32F4 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Discovery STM32F407G-DISC1 · R03-010） |
| [r03-stm32-f4-pinout-011.md](./r03-stm32-f4-pinout-011.md) | 引脚映射 | stm32-f4 | CAN：CAN 总线拓扑、分支长度与终端测量 | STM32F4 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（STM32F407VGT6 · R03-011） |
| [r03-stm32-f4-pinout-012.md](./r03-stm32-f4-pinout-012.md) | 引脚映射 | stm32-f4 | CAN：CAN 错误帧与总线故障引脚排查 | STM32F4 引脚映射速查表：CAN 错误帧与总线故障引脚排查（STM32F405RGT6 · R03-012） |
| [r03-stm32-f4-periph-001.md](./r03-stm32-f4-periph-001.md) | 外设/寄存器 | stm32-f4 | CAN：CAN 中断使能与错误状态寄存器 | STM32F4 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（STM32F407VGT6 · R03-001） |
| [r03-stm32-f4-periph-002.md](./r03-stm32-f4-periph-002.md) | 外设/寄存器 | stm32-f4 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | STM32F4 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STM32F405RGT6 · R03-002） |
| [r03-stm32-f4-periph-003.md](./r03-stm32-f4-periph-003.md) | 外设/寄存器 | stm32-f4 | CAN：CAN 2.0B 位定时与帧格式 | STM32F4 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STM32F411CEU6 · R03-003） |
| [r03-stm32-f4-periph-004.md](./r03-stm32-f4-periph-004.md) | 外设/寄存器 | stm32-f4 | CAN：CAN 收发器待机/使能与唤醒寄存器 | STM32F4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（STM32F429IGT6 · R03-004） |
| [r03-stm32-f4-periph-005.md](./r03-stm32-f4-periph-005.md) | 外设/寄存器 | stm32-f4 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | STM32F4 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（Discovery STM32F407G-DISC1 · R03-005） |
| [r03-stm32-f4-periph-006.md](./r03-stm32-f4-periph-006.md) | 外设/寄存器 | stm32-f4 | I2C：I2C 地址寄存器与读写位配置 | STM32F4 外设/寄存器速查表：I2C 地址寄存器与读写位配置（STM32F407VGT6 · R03-006） |
| [r03-stm32-f4-periph-007.md](./r03-stm32-f4-periph-007.md) | 外设/寄存器 | stm32-f4 | I2C：I2C 时钟分频/时序寄存器计算 | STM32F4 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（STM32F405RGT6 · R03-007） |
| [r03-stm32-f4-periph-008.md](./r03-stm32-f4-periph-008.md) | 外设/寄存器 | stm32-f4 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | STM32F4 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（STM32F411CEU6 · R03-008） |
| [r03-stm32-f4-periph-009.md](./r03-stm32-f4-periph-009.md) | 外设/寄存器 | stm32-f4 | I2C：I2C 中断使能、标志清除与服务函数 | STM32F4 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（STM32F429IGT6 · R03-009） |
| [r03-stm32-f4-periph-010.md](./r03-stm32-f4-periph-010.md) | 外设/寄存器 | stm32-f4 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | STM32F4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（Discovery STM32F407G-DISC1 · R03-010） |
| [r03-stm32-f4-periph-011.md](./r03-stm32-f4-periph-011.md) | 外设/寄存器 | stm32-f4 | I2C：I2C 时钟拉伸与超时恢复寄存器 | STM32F4 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（STM32F407VGT6 · R03-011） |
| [r03-stm32-f4-periph-012.md](./r03-stm32-f4-periph-012.md) | 外设/寄存器 | stm32-f4 | I2C：I2C 从机地址过滤与双地址配置 | STM32F4 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（STM32F405RGT6 · R03-012） |
| [r03-stm32-f4-wiring-001.md](./r03-stm32-f4-wiring-001.md) | 模块接线 | stm32-f4 | I2C：I2C 隔离器与共地处理 | STM32F4 模块接线速查表：I2C 隔离器与共地处理（STM32F407VGT6 · R03-001） |
| [r03-stm32-f4-wiring-002.md](./r03-stm32-f4-wiring-002.md) | 模块接线 | stm32-f4 | I2C：I2C 时钟拉伸模块与挂死恢复 | STM32F4 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（STM32F405RGT6 · R03-002） |
| [r03-stm32-f4-wiring-003.md](./r03-stm32-f4-wiring-003.md) | 模块接线 | stm32-f4 | I2C：I2C 上拉电阻选型与总线电容 | STM32F4 模块接线速查表：I2C 上拉电阻选型与总线电容（STM32F411CEU6 · R03-003） |
| [r03-stm32-f4-wiring-004.md](./r03-stm32-f4-wiring-004.md) | 模块接线 | stm32-f4 | I2C：I2C 逻辑分析仪抓包接线 | STM32F4 模块接线速查表：I2C 逻辑分析仪抓包接线（STM32F429IGT6 · R03-004） |
| [r03-stm32-f4-wiring-005.md](./r03-stm32-f4-wiring-005.md) | 模块接线 | stm32-f4 | SPI：SPI TFT/OLED 屏模块接线 | STM32F4 模块接线速查表：SPI TFT/OLED 屏模块接线（Discovery STM32F407G-DISC1 · R03-005） |
| [r03-stm32-f4-wiring-006.md](./r03-stm32-f4-wiring-006.md) | 模块接线 | stm32-f4 | SPI：SPI Flash/EEPROM 模块接线 | STM32F4 模块接线速查表：SPI Flash/EEPROM 模块接线（STM32F407VGT6 · R03-006） |
| [r03-stm32-f4-wiring-007.md](./r03-stm32-f4-wiring-007.md) | 模块接线 | stm32-f4 | SPI：SPI 多从机片选与共用总线 | STM32F4 模块接线速查表：SPI 多从机片选与共用总线（STM32F405RGT6 · R03-007） |
| [r03-stm32-f4-toolchain-001.md](./r03-stm32-f4-toolchain-001.md) | 工具链命令 | stm32-f4 | SPI：SPI 时钟/CS 波形与示波器测量 | STM32F4 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STM32F407VGT6 · R03-001） |
| [r03-stm32-f4-toolchain-002.md](./r03-stm32-f4-toolchain-002.md) | 工具链命令 | stm32-f4 | SPI：SPI DMA 吞吐测试与性能命令 | STM32F4 工具链命令速查表：SPI DMA 吞吐测试与性能命令（STM32F405RGT6 · R03-002） |
| [r03-stm32-f4-toolchain-003.md](./r03-stm32-f4-toolchain-003.md) | 工具链命令 | stm32-f4 | SPI：SPI 设备树/spidev 测试命令 | STM32F4 工具链命令速查表：SPI 设备树/spidev 测试命令（STM32F411CEU6 · R03-003） |
| [r03-stm32-f4-toolchain-004.md](./r03-stm32-f4-toolchain-004.md) | 工具链命令 | stm32-f4 | SPI：SPI 错误日志与寄存器 dump 命令 | STM32F4 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（STM32F429IGT6 · R03-004） |
| [r03-stm32-f4-toolchain-005.md](./r03-stm32-f4-toolchain-005.md) | 工具链命令 | stm32-f4 | UART：UART 串口工具与波特率测试命令 | STM32F4 工具链命令速查表：UART 串口工具与波特率测试命令（Discovery STM32F407G-DISC1 · R03-005） |
| [r03-stm32-f4-toolchain-006.md](./r03-stm32-f4-toolchain-006.md) | 工具链命令 | stm32-f4 | UART：UART 日志捕获与时间戳命令 | STM32F4 工具链命令速查表：UART 日志捕获与时间戳命令（STM32F407VGT6 · R03-006） |
| [r03-stm32-f4-toolchain-007.md](./r03-stm32-f4-toolchain-007.md) | 工具链命令 | stm32-f4 | UART：UART 回环/收发压力测试命令 | STM32F4 工具链命令速查表：UART 回环/收发压力测试命令（STM32F405RGT6 · R03-007） |
| [r03-stm32-f4-toolchain-008.md](./r03-stm32-f4-toolchain-008.md) | 工具链命令 | stm32-f4 | UART：UART RS485 方向切换测试命令 | STM32F4 工具链命令速查表：UART RS485 方向切换测试命令（STM32F411CEU6 · R03-008） |
| [r03-stm32-f4-toolchain-009.md](./r03-stm32-f4-toolchain-009.md) | 工具链命令 | stm32-f4 | UART：UART DMA/中断吞吐测试命令 | STM32F4 工具链命令速查表：UART DMA/中断吞吐测试命令（STM32F429IGT6 · R03-009） |
| [r03-stm32-f4-error-001.md](./r03-stm32-f4-error-001.md) | 错误码 | stm32-f4 | UART：UART TX/RX 接反/未共地错误 | STM32F4 错误码速查表：UART TX/RX 接反/未共地错误（STM32F407VGT6 · R03-001） |
| [r03-stm32-f4-error-002.md](./r03-stm32-f4-error-002.md) | 错误码 | stm32-f4 | UART：UART 流控 CTS 阻塞/死锁 | STM32F4 错误码速查表：UART 流控 CTS 阻塞/死锁（STM32F405RGT6 · R03-002） |
| [r03-stm32-f4-error-003.md](./r03-stm32-f4-error-003.md) | 错误码 | stm32-f4 | UART：UART DMA+IDLE 丢帧/分包错误 | STM32F4 错误码速查表：UART DMA+IDLE 丢帧/分包错误（STM32F411CEU6 · R03-003） |
| [r03-stm32-f4-error-004.md](./r03-stm32-f4-error-004.md) | 错误码 | stm32-f4 | UART：UART RS485 方向切换丢包错误 | STM32F4 错误码速查表：UART RS485 方向切换丢包错误（STM32F429IGT6 · R03-004） |
| [r03-stm32-f4-error-005.md](./r03-stm32-f4-error-005.md) | 错误码 | stm32-f4 | CAN：CAN 无 ACK/错误帧与总线关闭 | STM32F4 错误码速查表：CAN 无 ACK/错误帧与总线关闭（Discovery STM32F407G-DISC1 · R03-005） |
| [r03-stm32-f4-error-006.md](./r03-stm32-f4-error-006.md) | 错误码 | stm32-f4 | CAN：CAN 终端缺失与反射错误 | STM32F4 错误码速查表：CAN 终端缺失与反射错误（STM32F407VGT6 · R03-006） |
| [r03-stm32-f4-error-007.md](./r03-stm32-f4-error-007.md) | 错误码 | stm32-f4 | CAN：CAN 位定时/采样点不匹配错误 | STM32F4 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F405RGT6 · R03-007） |
| [r03-stm32-f4-api-001.md](./r03-stm32-f4-api-001.md) | API 对照 | stm32-f4 | CAN：CAN 错误状态/恢复 API | STM32F4 API 对照速查表：CAN 错误状态/恢复 API（STM32F407VGT6 · R03-001） |
| [r03-stm32-f4-api-002.md](./r03-stm32-f4-api-002.md) | API 对照 | stm32-f4 | CAN：CAN 2.0B 帧格式与发送 API | STM32F4 API 对照速查表：CAN 2.0B 帧格式与发送 API（STM32F405RGT6 · R03-002） |
| [r03-stm32-f4-api-003.md](./r03-stm32-f4-api-003.md) | API 对照 | stm32-f4 | CAN：CAN 收发器控制/低功耗 API | STM32F4 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F411CEU6 · R03-003） |
| [r03-stm32-f4-api-004.md](./r03-stm32-f4-api-004.md) | API 对照 | stm32-f4 | CAN：CAN 不同 SDK/协议栈 API 差异 | STM32F4 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F429IGT6 · R03-004） |
| [r03-stm32-f4-api-005.md](./r03-stm32-f4-api-005.md) | API 对照 | stm32-f4 | I2C：I2C 主机初始化与写寄存器 API | STM32F4 API 对照速查表：I2C 主机初始化与写寄存器 API（Discovery STM32F407G-DISC1 · R03-005） |
| [r03-stm32-f4-api-006.md](./r03-stm32-f4-api-006.md) | API 对照 | stm32-f4 | I2C：I2C 读寄存器/批量读写 API | STM32F4 API 对照速查表：I2C 读寄存器/批量读写 API（STM32F407VGT6 · R03-006） |
| [r03-stm32-f4-api-007.md](./r03-stm32-f4-api-007.md) | API 对照 | stm32-f4 | I2C：I2C 设备探测/地址扫描 API | STM32F4 API 对照速查表：I2C 设备探测/地址扫描 API（STM32F405RGT6 · R03-007） |
| [r03-stm32-f4-api-008.md](./r03-stm32-f4-api-008.md) | API 对照 | stm32-f4 | I2C：I2C 中断/回调与异步传输 API | STM32F4 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F411CEU6 · R03-008） |
| [r03-stm32-f4-porting-001.md](./r03-stm32-f4-porting-001.md) | 移植/验证 | stm32-f4 | I2C：I2C 错误码与恢复逻辑迁移 | STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——I2C 错误码与恢复逻辑迁移（STM32L5 → STM32F4 · R03-001） |
| [r03-stm32-f4-porting-002.md](./r03-stm32-f4-porting-002.md) | 移植/验证 | stm32-f4 | I2C：I2C 从机模式迁移 | STM32F4 移植/验证速查表：从 STM32F3 迁到 STM32F4——I2C 从机模式迁移（STM32F3 → STM32F4 · R03-002） |
| [r03-stm32-f4-porting-003.md](./r03-stm32-f4-porting-003.md) | 移植/验证 | stm32-f4 | I2C：I2C 驱动分层与测试迁移 | STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——I2C 驱动分层与测试迁移（STM32MP1 → STM32F4 · R03-003） |
| [r03-stm32-f4-porting-004.md](./r03-stm32-f4-porting-004.md) | 移植/验证 | stm32-f4 | I2C：I2C 多从机/总线拓扑迁移 | STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——I2C 多从机/总线拓扑迁移（STM32MP1 → STM32F4 · R03-004） |
| [r03-stm32-f4-porting-005.md](./r03-stm32-f4-porting-005.md) | 移植/验证 | stm32-f4 | SPI：SPI 主机/模式配置迁移 | STM32F4 移植/验证速查表：从 STM32L0 迁到 STM32F4——SPI 主机/模式配置迁移（STM32L0 → STM32F4 · R03-005） |
| [r03-stm32-f7-pinout-001.md](./r03-stm32-f7-pinout-001.md) | 引脚映射 | stm32-f7 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | STM32F7 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（STM32F746ZGT6 · R03-001） |
| [r03-stm32-f7-pinout-002.md](./r03-stm32-f7-pinout-002.md) | 引脚映射 | stm32-f7 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | STM32F7 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32F767ZIT6 · R03-002） |
| [r03-stm32-f7-pinout-003.md](./r03-stm32-f7-pinout-003.md) | 引脚映射 | stm32-f7 | SPI：SPI 多从机 CS 引脚与片选扩展 | STM32F7 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（STM32F722RET6 · R03-003） |
| [r03-stm32-f7-pinout-004.md](./r03-stm32-f7-pinout-004.md) | 引脚映射 | stm32-f7 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | STM32F7 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32F746G-DISCO · R03-004） |
| [r03-stm32-f7-pinout-005.md](./r03-stm32-f7-pinout-005.md) | 引脚映射 | stm32-f7 | SPI：SPI DMA 通道与引脚复用 | STM32F7 引脚映射速查表：SPI DMA 通道与引脚复用（Nucleo-F767ZI · R03-005） |
| [r03-stm32-f7-pinout-006.md](./r03-stm32-f7-pinout-006.md) | 引脚映射 | stm32-f7 | SPI：SPI Flash/存储启动占用引脚避让 | STM32F7 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32F746ZGT6 · R03-006） |
| [r03-stm32-f7-pinout-007.md](./r03-stm32-f7-pinout-007.md) | 引脚映射 | stm32-f7 | SPI：SPI 串联电阻与电平转换引脚 | STM32F7 引脚映射速查表：SPI 串联电阻与电平转换引脚（STM32F767ZIT6 · R03-007） |
| [r03-stm32-f7-pinout-008.md](./r03-stm32-f7-pinout-008.md) | 引脚映射 | stm32-f7 | SPI：SPI 菊花链与移位寄存器接线引脚 | STM32F7 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（STM32F722RET6 · R03-008） |
| [r03-stm32-f7-pinout-009.md](./r03-stm32-f7-pinout-009.md) | 引脚映射 | stm32-f7 | UART：UART TX/RX 交叉与调试串口引脚 | STM32F7 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STM32F746G-DISCO · R03-009） |
| [r03-stm32-f7-periph-001.md](./r03-stm32-f7-periph-001.md) | 外设/寄存器 | stm32-f7 | UART：UART 控制寄存器与使能位配置 | STM32F7 外设/寄存器速查表：UART 控制寄存器与使能位配置（STM32F746ZGT6 · R03-001） |
| [r03-stm32-f7-periph-002.md](./r03-stm32-f7-periph-002.md) | 外设/寄存器 | stm32-f7 | UART：UART 波特率寄存器与误差计算 | STM32F7 外设/寄存器速查表：UART 波特率寄存器与误差计算（STM32F767ZIT6 · R03-002） |
| [r03-stm32-f7-periph-003.md](./r03-stm32-f7-periph-003.md) | 外设/寄存器 | stm32-f7 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | STM32F7 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（STM32F722RET6 · R03-003） |
| [r03-stm32-f7-periph-004.md](./r03-stm32-f7-periph-004.md) | 外设/寄存器 | stm32-f7 | UART：UART 中断使能与接收/发送中断 | STM32F7 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32F746G-DISCO · R03-004） |
| [r03-stm32-f7-periph-005.md](./r03-stm32-f7-periph-005.md) | 外设/寄存器 | stm32-f7 | UART：UART DMA 与 IDLE 断帧寄存器 | STM32F7 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Nucleo-F767ZI · R03-005） |
| [r03-stm32-f7-periph-006.md](./r03-stm32-f7-periph-006.md) | 外设/寄存器 | stm32-f7 | UART：UART 硬件流控 RTS/CTS 寄存器 | STM32F7 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（STM32F746ZGT6 · R03-006） |
| [r03-stm32-f7-periph-007.md](./r03-stm32-f7-periph-007.md) | 外设/寄存器 | stm32-f7 | UART：UART RS485 方向控制寄存器 | STM32F7 外设/寄存器速查表：UART RS485 方向控制寄存器（STM32F767ZIT6 · R03-007） |
| [r03-stm32-f7-periph-008.md](./r03-stm32-f7-periph-008.md) | 外设/寄存器 | stm32-f7 | UART：LPUART 低功耗时钟与唤醒寄存器 | STM32F7 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（STM32F722RET6 · R03-008） |
| [r03-stm32-f7-periph-009.md](./r03-stm32-f7-periph-009.md) | 外设/寄存器 | stm32-f7 | CAN：CAN 模式寄存器与初始化/正常模式 | STM32F7 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STM32F746G-DISCO · R03-009） |
| [r03-stm32-f7-wiring-001.md](./r03-stm32-f7-wiring-001.md) | 模块接线 | stm32-f7 | CAN：CAN 收发器模块与 120Ω 终端 | STM32F7 模块接线速查表：CAN 收发器模块与 120Ω 终端（STM32F746ZGT6 · R03-001） |
| [r03-stm32-f7-wiring-002.md](./r03-stm32-f7-wiring-002.md) | 模块接线 | stm32-f7 | CAN：CAN 2.0B 收发器与分裂终端接线 | STM32F7 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（STM32F767ZIT6 · R03-002） |
| [r03-stm32-f7-wiring-003.md](./r03-stm32-f7-wiring-003.md) | 模块接线 | stm32-f7 | CAN：CAN 隔离收发器与隔离电源接线 | STM32F7 模块接线速查表：CAN 隔离收发器与隔离电源接线（STM32F722RET6 · R03-003） |
| [r03-stm32-f7-wiring-004.md](./r03-stm32-f7-wiring-004.md) | 模块接线 | stm32-f7 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | STM32F7 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（STM32F746G-DISCO · R03-004） |
| [r03-stm32-f7-wiring-005.md](./r03-stm32-f7-wiring-005.md) | 模块接线 | stm32-f7 | CAN：CAN 分支拓扑与终端电阻测量 | STM32F7 模块接线速查表：CAN 分支拓扑与终端电阻测量（Nucleo-F767ZI · R03-005） |
| [r03-stm32-f7-toolchain-001.md](./r03-stm32-f7-toolchain-001.md) | 工具链命令 | stm32-f7 | I2C：I2C 扫描与寄存器读写命令 | STM32F7 工具链命令速查表：I2C 扫描与寄存器读写命令（STM32F746ZGT6 · R03-001） |
| [r03-stm32-f7-toolchain-002.md](./r03-stm32-f7-toolchain-002.md) | 工具链命令 | stm32-f7 | I2C：I2C SDK 初始化与设备探测命令 | STM32F7 工具链命令速查表：I2C SDK 初始化与设备探测命令（STM32F767ZIT6 · R03-002） |
| [r03-stm32-f7-toolchain-003.md](./r03-stm32-f7-toolchain-003.md) | 工具链命令 | stm32-f7 | I2C：I2C 时钟/上拉测量与波形捕获 | STM32F7 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（STM32F722RET6 · R03-003） |
| [r03-stm32-f7-toolchain-004.md](./r03-stm32-f7-toolchain-004.md) | 工具链命令 | stm32-f7 | I2C：I2C 总线恢复 9 时钟命令与脚本 | STM32F7 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（STM32F746G-DISCO · R03-004） |
| [r03-stm32-f7-toolchain-005.md](./r03-stm32-f7-toolchain-005.md) | 工具链命令 | stm32-f7 | I2C：I2C 逻辑分析仪解码与导出 | STM32F7 工具链命令速查表：I2C 逻辑分析仪解码与导出（Nucleo-F767ZI · R03-005） |
| [r03-stm32-f7-toolchain-006.md](./r03-stm32-f7-toolchain-006.md) | 工具链命令 | stm32-f7 | I2C：I2C 驱动编译与日志过滤命令 | STM32F7 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32F746ZGT6 · R03-006） |
| [r03-stm32-f7-error-001.md](./r03-stm32-f7-error-001.md) | 错误码 | stm32-f7 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | STM32F7 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（STM32F746ZGT6 · R03-001） |
| [r03-stm32-f7-error-002.md](./r03-stm32-f7-error-002.md) | 错误码 | stm32-f7 | SPI：SPI 片选 CS 错误与 MODF | STM32F7 错误码速查表：SPI 片选 CS 错误与 MODF（STM32F767ZIT6 · R03-002） |
| [r03-stm32-f7-error-003.md](./r03-stm32-f7-error-003.md) | 错误码 | stm32-f7 | SPI：SPI 时钟过高/走线导致的误码 | STM32F7 错误码速查表：SPI 时钟过高/走线导致的误码（STM32F722RET6 · R03-003） |
| [r03-stm32-f7-error-004.md](./r03-stm32-f7-error-004.md) | 错误码 | stm32-f7 | SPI：SPI 接收溢出 OVR 与数据丢失 | STM32F7 错误码速查表：SPI 接收溢出 OVR 与数据丢失（STM32F746G-DISCO · R03-004） |
| [r03-stm32-f7-error-005.md](./r03-stm32-f7-error-005.md) | 错误码 | stm32-f7 | SPI：SPI DMA 缓冲/缓存一致性错误 | STM32F7 错误码速查表：SPI DMA 缓冲/缓存一致性错误（Nucleo-F767ZI · R03-005） |
| [r03-stm32-f7-error-006.md](./r03-stm32-f7-error-006.md) | 错误码 | stm32-f7 | SPI：SPI 多从机冲突与 MISO 争用 | STM32F7 错误码速查表：SPI 多从机冲突与 MISO 争用（STM32F746ZGT6 · R03-006） |
| [r03-stm32-f7-api-001.md](./r03-stm32-f7-api-001.md) | API 对照 | stm32-f7 | UART：UART 初始化与引脚配置 API | STM32F7 API 对照速查表：UART 初始化与引脚配置 API（STM32F746ZGT6 · R03-001） |
| [r03-stm32-f7-api-002.md](./r03-stm32-f7-api-002.md) | API 对照 | stm32-f7 | UART：UART 轮询/中断收发 API | STM32F7 API 对照速查表：UART 轮询/中断收发 API（STM32F767ZIT6 · R03-002） |
| [r03-stm32-f7-api-003.md](./r03-stm32-f7-api-003.md) | API 对照 | stm32-f7 | UART：UART DMA 收发与空闲检测 API | STM32F7 API 对照速查表：UART DMA 收发与空闲检测 API（STM32F722RET6 · R03-003） |
| [r03-stm32-f7-api-004.md](./r03-stm32-f7-api-004.md) | API 对照 | stm32-f7 | UART：UART 流控/RS485 方向 API | STM32F7 API 对照速查表：UART 流控/RS485 方向 API（STM32F746G-DISCO · R03-004） |
| [r03-stm32-f7-api-005.md](./r03-stm32-f7-api-005.md) | API 对照 | stm32-f7 | UART：UART 错误回调与标志清除 API | STM32F7 API 对照速查表：UART 错误回调与标志清除 API（Nucleo-F767ZI · R03-005） |
| [r03-stm32-f7-api-006.md](./r03-stm32-f7-api-006.md) | API 对照 | stm32-f7 | UART：UART 环形缓冲/非阻塞 API | STM32F7 API 对照速查表：UART 环形缓冲/非阻塞 API（STM32F746ZGT6 · R03-006） |
| [r03-stm32-f7-porting-001.md](./r03-stm32-f7-porting-001.md) | 移植/验证 | stm32-f7 | CAN：CAN 控制器/BTR 位定时迁移 | STM32F7 移植/验证速查表：从 STM32MP1 迁到 STM32F7——CAN 控制器/BTR 位定时迁移（STM32MP1 → STM32F7 · R03-001） |
| [r03-stm32-f7-porting-002.md](./r03-stm32-f7-porting-002.md) | 移植/验证 | stm32-f7 | CAN：CAN 过滤器/邮箱/FIFO 迁移 | STM32F7 移植/验证速查表：从 STM32U0/U5 迁到 STM32F7——CAN 过滤器/邮箱/FIFO 迁移（STM32U0/U5 → STM32F7 · R03-002） |
| [r03-stm32-f7-porting-003.md](./r03-stm32-f7-porting-003.md) | 移植/验证 | stm32-f7 | CAN：CAN 收发器/终端/隔离迁移 | STM32F7 移植/验证速查表：从 STM32G4 迁到 STM32F7——CAN 收发器/终端/隔离迁移（STM32G4 → STM32F7 · R03-003） |
| [r03-stm32-f7-porting-004.md](./r03-stm32-f7-porting-004.md) | 移植/验证 | stm32-f7 | CAN：CAN 中断/错误状态迁移 | STM32F7 移植/验证速查表：从 STM32G4 迁到 STM32F7——CAN 中断/错误状态迁移（STM32G4 → STM32F7 · R03-004） |
| [r03-stm32-g0-pinout-001.md](./r03-stm32-g0-pinout-001.md) | 引脚映射 | stm32-g0 | SPI：SPI 菊花链与移位寄存器接线引脚 | STM32G0 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（STM32G030F6P6 · R03-001） |
| [r03-stm32-g0-pinout-002.md](./r03-stm32-g0-pinout-002.md) | 引脚映射 | stm32-g0 | UART：UART TX/RX 交叉与调试串口引脚 | STM32G0 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STM32G071RBT6 · R03-002） |
| [r03-stm32-g0-pinout-003.md](./r03-stm32-g0-pinout-003.md) | 引脚映射 | stm32-g0 | UART：UART RTS/CTS 硬件流控引脚 | STM32G0 引脚映射速查表：UART RTS/CTS 硬件流控引脚（STM32G0B1RET6 · R03-003） |
| [r03-stm32-g0-pinout-004.md](./r03-stm32-g0-pinout-004.md) | 引脚映射 | stm32-g0 | UART：UART RS232/RS485 收发器与方向引脚 | STM32G0 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Nucleo-G071RB · R03-004） |
| [r03-stm32-g0-pinout-005.md](./r03-stm32-g0-pinout-005.md) | 引脚映射 | stm32-g0 | UART：UART 自动下载与 BOOT 控制引脚 | STM32G0 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（STM32G031K8T6 · R03-005） |
| [r03-stm32-g0-pinout-006.md](./r03-stm32-g0-pinout-006.md) | 引脚映射 | stm32-g0 | UART：LPUART/低功耗串口引脚与唤醒 | STM32G0 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（STM32G030F6P6 · R03-006） |
| [r03-stm32-g0-pinout-007.md](./r03-stm32-g0-pinout-007.md) | 引脚映射 | stm32-g0 | UART：UART 多实例复用与引脚重映射 | STM32G0 引脚映射速查表：UART 多实例复用与引脚重映射（STM32G071RBT6 · R03-007） |
| [r03-stm32-g0-pinout-008.md](./r03-stm32-g0-pinout-008.md) | 引脚映射 | stm32-g0 | UART：UART 隔离/浪涌保护与共地引脚 | STM32G0 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STM32G0B1RET6 · R03-008） |
| [r03-stm32-g0-periph-001.md](./r03-stm32-g0-periph-001.md) | 外设/寄存器 | stm32-g0 | UART：LPUART 低功耗时钟与唤醒寄存器 | STM32G0 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（STM32G030F6P6 · R03-001） |
| [r03-stm32-g0-periph-002.md](./r03-stm32-g0-periph-002.md) | 外设/寄存器 | stm32-g0 | CAN：CAN 模式寄存器与初始化/正常模式 | STM32G0 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STM32G071RBT6 · R03-002） |
| [r03-stm32-g0-periph-003.md](./r03-stm32-g0-periph-003.md) | 外设/寄存器 | stm32-g0 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | STM32G0 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（STM32G0B1RET6 · R03-003） |
| [r03-stm32-g0-periph-004.md](./r03-stm32-g0-periph-004.md) | 外设/寄存器 | stm32-g0 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | STM32G0 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（Nucleo-G071RB · R03-004） |
| [r03-stm32-g0-periph-005.md](./r03-stm32-g0-periph-005.md) | 外设/寄存器 | stm32-g0 | CAN：CAN 接收过滤器与 FIFO 寄存器 | STM32G0 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（STM32G031K8T6 · R03-005） |
| [r03-stm32-g0-periph-006.md](./r03-stm32-g0-periph-006.md) | 外设/寄存器 | stm32-g0 | CAN：CAN 中断使能与错误状态寄存器 | STM32G0 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（STM32G030F6P6 · R03-006） |
| [r03-stm32-g0-periph-007.md](./r03-stm32-g0-periph-007.md) | 外设/寄存器 | stm32-g0 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | STM32G0 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STM32G071RBT6 · R03-007） |
| [r03-stm32-g0-periph-008.md](./r03-stm32-g0-periph-008.md) | 外设/寄存器 | stm32-g0 | CAN：CAN FD 数据段位定时与帧格式 | STM32G0 外设/寄存器速查表：CAN FD 数据段位定时与帧格式（STM32G0B1RET6 · R03-008） |
| [r03-stm32-g0-wiring-001.md](./r03-stm32-g0-wiring-001.md) | 模块接线 | stm32-g0 | CAN：CAN 唤醒/待机控制脚接线 | STM32G0 模块接线速查表：CAN 唤醒/待机控制脚接线（STM32G030F6P6 · R03-001） |
| [r03-stm32-g0-wiring-002.md](./r03-stm32-g0-wiring-002.md) | 模块接线 | stm32-g0 | I2C：I2C OLED/传感器模块接线与上拉 | STM32G0 模块接线速查表：I2C OLED/传感器模块接线与上拉（STM32G071RBT6 · R03-002） |
| [r03-stm32-g0-wiring-003.md](./r03-stm32-g0-wiring-003.md) | 模块接线 | stm32-g0 | I2C：I2C 多从机并联与地址冲突 | STM32G0 模块接线速查表：I2C 多从机并联与地址冲突（STM32G0B1RET6 · R03-003） |
| [r03-stm32-g0-wiring-004.md](./r03-stm32-g0-wiring-004.md) | 模块接线 | stm32-g0 | I2C：I2C 电平转换模块 3.3V/5V 接线 | STM32G0 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（Nucleo-G071RB · R03-004） |
| [r03-stm32-g0-wiring-005.md](./r03-stm32-g0-wiring-005.md) | 模块接线 | stm32-g0 | I2C：I2C 长线延长器/缓冲器接线 | STM32G0 模块接线速查表：I2C 长线延长器/缓冲器接线（STM32G031K8T6 · R03-005） |
| [r03-stm32-g0-toolchain-001.md](./r03-stm32-g0-toolchain-001.md) | 工具链命令 | stm32-g0 | I2C：I2C 超时/错误码回归测试命令 | STM32G0 工具链命令速查表：I2C 超时/错误码回归测试命令（STM32G030F6P6 · R03-001） |
| [r03-stm32-g0-toolchain-002.md](./r03-stm32-g0-toolchain-002.md) | 工具链命令 | stm32-g0 | SPI：SPI 回环/读写测试命令 | STM32G0 工具链命令速查表：SPI 回环/读写测试命令（STM32G071RBT6 · R03-002） |
| [r03-stm32-g0-toolchain-003.md](./r03-stm32-g0-toolchain-003.md) | 工具链命令 | stm32-g0 | SPI：SPI SDK 主机初始化与传输命令 | STM32G0 工具链命令速查表：SPI SDK 主机初始化与传输命令（STM32G0B1RET6 · R03-003） |
| [r03-stm32-g0-toolchain-004.md](./r03-stm32-g0-toolchain-004.md) | 工具链命令 | stm32-g0 | SPI：SPI 逻辑分析仪模式解码命令 | STM32G0 工具链命令速查表：SPI 逻辑分析仪模式解码命令（Nucleo-G071RB · R03-004） |
| [r03-stm32-g0-toolchain-005.md](./r03-stm32-g0-toolchain-005.md) | 工具链命令 | stm32-g0 | SPI：SPI Flash ID/读写擦除命令 | STM32G0 工具链命令速查表：SPI Flash ID/读写擦除命令（STM32G031K8T6 · R03-005） |
| [r03-stm32-g0-toolchain-006.md](./r03-stm32-g0-toolchain-006.md) | 工具链命令 | stm32-g0 | SPI：SPI 时钟/CS 波形与示波器测量 | STM32G0 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STM32G030F6P6 · R03-006） |
| [r03-stm32-g0-error-001.md](./r03-stm32-g0-error-001.md) | 错误码 | stm32-g0 | SPI：SPI 电平转换/供电导致读回 0xFF | STM32G0 错误码速查表：SPI 电平转换/供电导致读回 0xFF（STM32G030F6P6 · R03-001） |
| [r03-stm32-g0-error-002.md](./r03-stm32-g0-error-002.md) | 错误码 | stm32-g0 | UART：UART 帧错误 FE/噪声 NE 错误 | STM32G0 错误码速查表：UART 帧错误 FE/噪声 NE 错误（STM32G071RBT6 · R03-002） |
| [r03-stm32-g0-error-003.md](./r03-stm32-g0-error-003.md) | 错误码 | stm32-g0 | UART：UART 溢出 ORE/接收丢失 | STM32G0 错误码速查表：UART 溢出 ORE/接收丢失（STM32G0B1RET6 · R03-003） |
| [r03-stm32-g0-error-004.md](./r03-stm32-g0-error-004.md) | 错误码 | stm32-g0 | UART：UART 校验错误 PE 与配置不匹配 | STM32G0 错误码速查表：UART 校验错误 PE 与配置不匹配（Nucleo-G071RB · R03-004） |
| [r03-stm32-g0-error-005.md](./r03-stm32-g0-error-005.md) | 错误码 | stm32-g0 | UART：UART 波特率误差/乱码错误 | STM32G0 错误码速查表：UART 波特率误差/乱码错误（STM32G031K8T6 · R03-005） |
| [r03-stm32-g0-api-001.md](./r03-stm32-g0-api-001.md) | API 对照 | stm32-g0 | UART：UART 不同 SDK 版本 API 差异 | STM32G0 API 对照速查表：UART 不同 SDK 版本 API 差异（STM32G030F6P6 · R03-001） |
| [r03-stm32-g0-api-002.md](./r03-stm32-g0-api-002.md) | API 对照 | stm32-g0 | CAN：CAN 控制器初始化与位定时 API | STM32G0 API 对照速查表：CAN 控制器初始化与位定时 API（STM32G071RBT6 · R03-002） |
| [r03-stm32-g0-api-003.md](./r03-stm32-g0-api-003.md) | API 对照 | stm32-g0 | CAN：CAN 报文发送 API | STM32G0 API 对照速查表：CAN 报文发送 API（STM32G0B1RET6 · R03-003） |
| [r03-stm32-g0-api-004.md](./r03-stm32-g0-api-004.md) | API 对照 | stm32-g0 | CAN：CAN 报文接收与过滤器 API | STM32G0 API 对照速查表：CAN 报文接收与过滤器 API（Nucleo-G071RB · R03-004） |
| [r03-stm32-g0-api-005.md](./r03-stm32-g0-api-005.md) | API 对照 | stm32-g0 | CAN：CAN 中断/回调与错误处理 API | STM32G0 API 对照速查表：CAN 中断/回调与错误处理 API（STM32G031K8T6 · R03-005） |
| [r03-stm32-g0-porting-001.md](./r03-stm32-g0-porting-001.md) | 移植/验证 | stm32-g0 | CAN：CAN 错误恢复/总线关闭迁移 | STM32G0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G0——CAN 错误恢复/总线关闭迁移（STM32L4/L4+ → STM32G0 · R03-001） |
| [r03-stm32-g0-porting-002.md](./r03-stm32-g0-porting-002.md) | 移植/验证 | stm32-g0 | I2C：I2C 主机 API/寄存器迁移 | STM32G0 移植/验证速查表：从 STM32L1 迁到 STM32G0——I2C 主机 API/寄存器迁移（STM32L1 → STM32G0 · R03-002） |
| [r03-stm32-g0-porting-003.md](./r03-stm32-g0-porting-003.md) | 移植/验证 | stm32-g0 | I2C：I2C 引脚/上拉/电平迁移 | STM32G0 移植/验证速查表：从 STM32F0 迁到 STM32G0——I2C 引脚/上拉/电平迁移（STM32F0 → STM32G0 · R03-003） |
| [r03-stm32-g4-pinout-001.md](./r03-stm32-g4-pinout-001.md) | 引脚映射 | stm32-g4 | I2C：I2C 时钟拉伸与总线恢复引脚 | STM32G4 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（STM32G431CBU6 · R03-001） |
| [r03-stm32-g4-pinout-002.md](./r03-stm32-g4-pinout-002.md) | 引脚映射 | stm32-g4 | I2C：I2C 地址扫描与冲突排查引脚 | STM32G4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32G474RET6 · R03-002） |
| [r03-stm32-g4-pinout-003.md](./r03-stm32-g4-pinout-003.md) | 引脚映射 | stm32-g4 | I2C：I2C 主机/从机引脚角色与地址脚 | STM32G4 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（STM32G474QET6 · R03-003） |
| [r03-stm32-g4-pinout-004.md](./r03-stm32-g4-pinout-004.md) | 引脚映射 | stm32-g4 | I2C：I2C 总线电容与上拉电阻核算 | STM32G4 引脚映射速查表：I2C 总线电容与上拉电阻核算（Nucleo-G474RE · R03-004） |
| [r03-stm32-g4-pinout-005.md](./r03-stm32-g4-pinout-005.md) | 引脚映射 | stm32-g4 | I2C：I2C 400kHz/1MHz 模式引脚电气 | STM32G4 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（STM32G431RBT6 · R03-005） |
| [r03-stm32-g4-pinout-006.md](./r03-stm32-g4-pinout-006.md) | 引脚映射 | stm32-g4 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | STM32G4 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（STM32G431CBU6 · R03-006） |
| [r03-stm32-g4-pinout-007.md](./r03-stm32-g4-pinout-007.md) | 引脚映射 | stm32-g4 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | STM32G4 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32G474RET6 · R03-007） |
| [r03-stm32-g4-pinout-008.md](./r03-stm32-g4-pinout-008.md) | 引脚映射 | stm32-g4 | SPI：SPI 多从机 CS 引脚与片选扩展 | STM32G4 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（STM32G474QET6 · R03-008） |
| [r03-stm32-g4-pinout-009.md](./r03-stm32-g4-pinout-009.md) | 引脚映射 | stm32-g4 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | STM32G4 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Nucleo-G474RE · R03-009） |
| [r03-stm32-g4-pinout-010.md](./r03-stm32-g4-pinout-010.md) | 引脚映射 | stm32-g4 | SPI：SPI DMA 通道与引脚复用 | STM32G4 引脚映射速查表：SPI DMA 通道与引脚复用（STM32G431RBT6 · R03-010） |
| [r03-stm32-g4-periph-001.md](./r03-stm32-g4-periph-001.md) | 外设/寄存器 | stm32-g4 | SPI：SPI 数据寄存器与 8/16 位帧 | STM32G4 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（STM32G431CBU6 · R03-001） |
| [r03-stm32-g4-periph-002.md](./r03-stm32-g4-periph-002.md) | 外设/寄存器 | stm32-g4 | SPI：SPI DMA 发送/接收与中断标志 | STM32G4 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32G474RET6 · R03-002） |
| [r03-stm32-g4-periph-003.md](./r03-stm32-g4-periph-003.md) | 外设/寄存器 | stm32-g4 | SPI：SPI 片选软件/硬件管理与 MODF | STM32G4 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（STM32G474QET6 · R03-003） |
| [r03-stm32-g4-periph-004.md](./r03-stm32-g4-periph-004.md) | 外设/寄存器 | stm32-g4 | SPI：SPI CRC/校验与错误标志寄存器 | STM32G4 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（Nucleo-G474RE · R03-004） |
| [r03-stm32-g4-periph-005.md](./r03-stm32-g4-periph-005.md) | 外设/寄存器 | stm32-g4 | SPI：SPI 四线 QSPI 控制与地址模式 | STM32G4 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（STM32G431RBT6 · R03-005） |
| [r03-stm32-g4-periph-006.md](./r03-stm32-g4-periph-006.md) | 外设/寄存器 | stm32-g4 | UART：UART 控制寄存器与使能位配置 | STM32G4 外设/寄存器速查表：UART 控制寄存器与使能位配置（STM32G431CBU6 · R03-006） |
| [r03-stm32-g4-periph-007.md](./r03-stm32-g4-periph-007.md) | 外设/寄存器 | stm32-g4 | UART：UART 波特率寄存器与误差计算 | STM32G4 外设/寄存器速查表：UART 波特率寄存器与误差计算（STM32G474RET6 · R03-007） |
| [r03-stm32-g4-periph-008.md](./r03-stm32-g4-periph-008.md) | 外设/寄存器 | stm32-g4 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | STM32G4 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（STM32G474QET6 · R03-008） |
| [r03-stm32-g4-periph-009.md](./r03-stm32-g4-periph-009.md) | 外设/寄存器 | stm32-g4 | UART：UART 中断使能与接收/发送中断 | STM32G4 外设/寄存器速查表：UART 中断使能与接收/发送中断（Nucleo-G474RE · R03-009） |
| [r03-stm32-g4-periph-010.md](./r03-stm32-g4-periph-010.md) | 外设/寄存器 | stm32-g4 | UART：UART DMA 与 IDLE 断帧寄存器 | STM32G4 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（STM32G431RBT6 · R03-010） |
| [r03-stm32-g4-wiring-001.md](./r03-stm32-g4-wiring-001.md) | 模块接线 | stm32-g4 | UART：UART RS485 半双工接线与终端 | STM32G4 模块接线速查表：UART RS485 半双工接线与终端（STM32G431CBU6 · R03-001） |
| [r03-stm32-g4-wiring-002.md](./r03-stm32-g4-wiring-002.md) | 模块接线 | stm32-g4 | UART：UART 自动下载/一键烧录接线 | STM32G4 模块接线速查表：UART 自动下载/一键烧录接线（STM32G474RET6 · R03-002） |
| [r03-stm32-g4-wiring-003.md](./r03-stm32-g4-wiring-003.md) | 模块接线 | stm32-g4 | UART：UART 隔离串口与浪涌保护 | STM32G4 模块接线速查表：UART 隔离串口与浪涌保护（STM32G474QET6 · R03-003） |
| [r03-stm32-g4-wiring-004.md](./r03-stm32-g4-wiring-004.md) | 模块接线 | stm32-g4 | UART：UART 逻辑分析仪解码接线 | STM32G4 模块接线速查表：UART 逻辑分析仪解码接线（Nucleo-G474RE · R03-004） |
| [r03-stm32-g4-wiring-005.md](./r03-stm32-g4-wiring-005.md) | 模块接线 | stm32-g4 | UART：UART 多机通信与地址接线 | STM32G4 模块接线速查表：UART 多机通信与地址接线（STM32G431RBT6 · R03-005） |
| [r03-stm32-g4-wiring-006.md](./r03-stm32-g4-wiring-006.md) | 模块接线 | stm32-g4 | CAN：CAN 收发器模块与 120Ω 终端 | STM32G4 模块接线速查表：CAN 收发器模块与 120Ω 终端（STM32G431CBU6 · R03-006） |
| [r03-stm32-g4-toolchain-001.md](./r03-stm32-g4-toolchain-001.md) | 工具链命令 | stm32-g4 | CAN：CAN FD 配置与 mtu 设置命令 | STM32G4 工具链命令速查表：CAN FD 配置与 mtu 设置命令（STM32G431CBU6 · R03-001） |
| [r03-stm32-g4-toolchain-002.md](./r03-stm32-g4-toolchain-002.md) | 工具链命令 | stm32-g4 | CAN：CAN 位定时/采样点计算命令 | STM32G4 工具链命令速查表：CAN 位定时/采样点计算命令（STM32G474RET6 · R03-002） |
| [r03-stm32-g4-toolchain-003.md](./r03-stm32-g4-toolchain-003.md) | 工具链命令 | stm32-g4 | CAN：CAN 终端电阻测量与拓扑检查 | STM32G4 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32G474QET6 · R03-003） |
| [r03-stm32-g4-toolchain-004.md](./r03-stm32-g4-toolchain-004.md) | 工具链命令 | stm32-g4 | CAN：CAN 日志回放与总线负载测试 | STM32G4 工具链命令速查表：CAN 日志回放与总线负载测试（Nucleo-G474RE · R03-004） |
| [r03-stm32-g4-toolchain-005.md](./r03-stm32-g4-toolchain-005.md) | 工具链命令 | stm32-g4 | CAN：CAN 固件烧录与回环测试命令 | STM32G4 工具链命令速查表：CAN 固件烧录与回环测试命令（STM32G431RBT6 · R03-005） |
| [r03-stm32-g4-toolchain-006.md](./r03-stm32-g4-toolchain-006.md) | 工具链命令 | stm32-g4 | I2C：I2C 扫描与寄存器读写命令 | STM32G4 工具链命令速查表：I2C 扫描与寄存器读写命令（STM32G431CBU6 · R03-006） |
| [r03-stm32-g4-toolchain-007.md](./r03-stm32-g4-toolchain-007.md) | 工具链命令 | stm32-g4 | I2C：I2C SDK 初始化与设备探测命令 | STM32G4 工具链命令速查表：I2C SDK 初始化与设备探测命令（STM32G474RET6 · R03-007） |
| [r03-stm32-g4-error-001.md](./r03-stm32-g4-error-001.md) | 错误码 | stm32-g4 | I2C：I2C 时钟拉伸超时与恢复失败 | STM32G4 错误码速查表：I2C 时钟拉伸超时与恢复失败（STM32G431CBU6 · R03-001） |
| [r03-stm32-g4-error-002.md](./r03-stm32-g4-error-002.md) | 错误码 | stm32-g4 | I2C：I2C FIFO 溢出/接收丢失 | STM32G4 错误码速查表：I2C FIFO 溢出/接收丢失（STM32G474RET6 · R03-002） |
| [r03-stm32-g4-error-003.md](./r03-stm32-g4-error-003.md) | 错误码 | stm32-g4 | I2C：I2C 引脚复用/上拉导致的电平错误 | STM32G4 错误码速查表：I2C 引脚复用/上拉导致的电平错误（STM32G474QET6 · R03-003） |
| [r03-stm32-g4-error-004.md](./r03-stm32-g4-error-004.md) | 错误码 | stm32-g4 | I2C：I2C DMA/中断标志未清错误 | STM32G4 错误码速查表：I2C DMA/中断标志未清错误（Nucleo-G474RE · R03-004） |
| [r03-stm32-g4-error-005.md](./r03-stm32-g4-error-005.md) | 错误码 | stm32-g4 | I2C：I2C 电平/ESD 导致的随机错误 | STM32G4 错误码速查表：I2C 电平/ESD 导致的随机错误（STM32G431RBT6 · R03-005） |
| [r03-stm32-g4-error-006.md](./r03-stm32-g4-error-006.md) | 错误码 | stm32-g4 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | STM32G4 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（STM32G431CBU6 · R03-006） |
| [r03-stm32-g4-error-007.md](./r03-stm32-g4-error-007.md) | 错误码 | stm32-g4 | SPI：SPI 片选 CS 错误与 MODF | STM32G4 错误码速查表：SPI 片选 CS 错误与 MODF（STM32G474RET6 · R03-007） |
| [r03-stm32-g4-api-001.md](./r03-stm32-g4-api-001.md) | API 对照 | stm32-g4 | SPI：SPI 多从机设备添加/片选 API | STM32G4 API 对照速查表：SPI 多从机设备添加/片选 API（STM32G431CBU6 · R03-001） |
| [r03-stm32-g4-api-002.md](./r03-stm32-g4-api-002.md) | API 对照 | stm32-g4 | SPI：SPI 传输超时/错误处理 API | STM32G4 API 对照速查表：SPI 传输超时/错误处理 API（STM32G474RET6 · R03-002） |
| [r03-stm32-g4-api-003.md](./r03-stm32-g4-api-003.md) | API 对照 | stm32-g4 | SPI：SPI QSPI/四线模式 API | STM32G4 API 对照速查表：SPI QSPI/四线模式 API（STM32G474QET6 · R03-003） |
| [r03-stm32-g4-api-004.md](./r03-stm32-g4-api-004.md) | API 对照 | stm32-g4 | SPI：SPI 从机模式 API | STM32G4 API 对照速查表：SPI 从机模式 API（Nucleo-G474RE · R03-004） |
| [r03-stm32-g4-api-005.md](./r03-stm32-g4-api-005.md) | API 对照 | stm32-g4 | SPI：SPI 不同 SDK 版本 API 差异 | STM32G4 API 对照速查表：SPI 不同 SDK 版本 API 差异（STM32G431RBT6 · R03-005） |
| [r03-stm32-g4-api-006.md](./r03-stm32-g4-api-006.md) | API 对照 | stm32-g4 | UART：UART 初始化与引脚配置 API | STM32G4 API 对照速查表：UART 初始化与引脚配置 API（STM32G431CBU6 · R03-006） |
| [r03-stm32-g4-porting-001.md](./r03-stm32-g4-porting-001.md) | 移植/验证 | stm32-g4 | UART：UART RS485 方向控制迁移 | STM32G4 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G4——UART RS485 方向控制迁移（STM32L4/L4+ → STM32G4 · R03-001） |
| [r03-stm32-g4-porting-002.md](./r03-stm32-g4-porting-002.md) | 移植/验证 | stm32-g4 | UART：UART 错误回调迁移 | STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G4——UART 错误回调迁移（STM32F0 → STM32G4 · R03-002） |
| [r03-stm32-g4-porting-003.md](./r03-stm32-g4-porting-003.md) | 移植/验证 | stm32-g4 | UART：UART 日志/协议栈迁移 | STM32G4 移植/验证速查表：从 STM32F4 迁到 STM32G4——UART 日志/协议栈迁移（STM32F4 → STM32G4 · R03-003） |
| [r03-stm32-g4-porting-004.md](./r03-stm32-g4-porting-004.md) | 移植/验证 | stm32-g4 | UART：UART 自动下载/调试口迁移 | STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G4——UART 自动下载/调试口迁移（STM32F0 → STM32G4 · R03-004） |
| [r03-stm32-h5-pinout-001.md](./r03-stm32-h5-pinout-001.md) | 引脚映射 | stm32-h5 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | STM32H5 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32H563ZIT6 · R03-001） |
| [r03-stm32-h5-pinout-002.md](./r03-stm32-h5-pinout-002.md) | 引脚映射 | stm32-h5 | SPI：SPI 多从机 CS 引脚与片选扩展 | STM32H5 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（STM32H503CBT6 · R03-002） |
| [r03-stm32-h5-pinout-003.md](./r03-stm32-h5-pinout-003.md) | 引脚映射 | stm32-h5 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | STM32H5 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32H562RGT6 · R03-003） |
| [r03-stm32-h5-pinout-004.md](./r03-stm32-h5-pinout-004.md) | 引脚映射 | stm32-h5 | SPI：SPI DMA 通道与引脚复用 | STM32H5 引脚映射速查表：SPI DMA 通道与引脚复用（Nucleo-H563ZI · R03-004） |
| [r03-stm32-h5-pinout-005.md](./r03-stm32-h5-pinout-005.md) | 引脚映射 | stm32-h5 | SPI：SPI Flash/存储启动占用引脚避让 | STM32H5 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32H533RET6 · R03-005） |
| [r03-stm32-h5-pinout-006.md](./r03-stm32-h5-pinout-006.md) | 引脚映射 | stm32-h5 | SPI：SPI 串联电阻与电平转换引脚 | STM32H5 引脚映射速查表：SPI 串联电阻与电平转换引脚（STM32H563ZIT6 · R03-006） |
| [r03-stm32-h5-pinout-007.md](./r03-stm32-h5-pinout-007.md) | 引脚映射 | stm32-h5 | SPI：SPI 菊花链与移位寄存器接线引脚 | STM32H5 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（STM32H503CBT6 · R03-007） |
| [r03-stm32-h5-periph-001.md](./r03-stm32-h5-periph-001.md) | 外设/寄存器 | stm32-h5 | UART：UART 波特率寄存器与误差计算 | STM32H5 外设/寄存器速查表：UART 波特率寄存器与误差计算（STM32H563ZIT6 · R03-001） |
| [r03-stm32-h5-periph-002.md](./r03-stm32-h5-periph-002.md) | 外设/寄存器 | stm32-h5 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | STM32H5 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（STM32H503CBT6 · R03-002） |
| [r03-stm32-h5-periph-003.md](./r03-stm32-h5-periph-003.md) | 外设/寄存器 | stm32-h5 | UART：UART 中断使能与接收/发送中断 | STM32H5 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32H562RGT6 · R03-003） |
| [r03-stm32-h5-periph-004.md](./r03-stm32-h5-periph-004.md) | 外设/寄存器 | stm32-h5 | UART：UART DMA 与 IDLE 断帧寄存器 | STM32H5 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Nucleo-H563ZI · R03-004） |
| [r03-stm32-h5-periph-005.md](./r03-stm32-h5-periph-005.md) | 外设/寄存器 | stm32-h5 | UART：UART 硬件流控 RTS/CTS 寄存器 | STM32H5 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（STM32H533RET6 · R03-005） |
| [r03-stm32-h5-periph-006.md](./r03-stm32-h5-periph-006.md) | 外设/寄存器 | stm32-h5 | UART：UART RS485 方向控制寄存器 | STM32H5 外设/寄存器速查表：UART RS485 方向控制寄存器（STM32H563ZIT6 · R03-006） |
| [r03-stm32-h5-periph-007.md](./r03-stm32-h5-periph-007.md) | 外设/寄存器 | stm32-h5 | UART：LPUART 低功耗时钟与唤醒寄存器 | STM32H5 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（STM32H503CBT6 · R03-007） |
| [r03-stm32-h5-wiring-001.md](./r03-stm32-h5-wiring-001.md) | 模块接线 | stm32-h5 | CAN：CAN FD 收发器与分裂终端接线 | STM32H5 模块接线速查表：CAN FD 收发器与分裂终端接线（STM32H563ZIT6 · R03-001） |
| [r03-stm32-h5-wiring-002.md](./r03-stm32-h5-wiring-002.md) | 模块接线 | stm32-h5 | CAN：CAN 隔离收发器与隔离电源接线 | STM32H5 模块接线速查表：CAN 隔离收发器与隔离电源接线（STM32H503CBT6 · R03-002） |
| [r03-stm32-h5-wiring-003.md](./r03-stm32-h5-wiring-003.md) | 模块接线 | stm32-h5 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | STM32H5 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（STM32H562RGT6 · R03-003） |
| [r03-stm32-h5-wiring-004.md](./r03-stm32-h5-wiring-004.md) | 模块接线 | stm32-h5 | CAN：CAN 分支拓扑与终端电阻测量 | STM32H5 模块接线速查表：CAN 分支拓扑与终端电阻测量（Nucleo-H563ZI · R03-004） |
| [r03-stm32-h5-toolchain-001.md](./r03-stm32-h5-toolchain-001.md) | 工具链命令 | stm32-h5 | I2C：I2C SDK 初始化与设备探测命令 | STM32H5 工具链命令速查表：I2C SDK 初始化与设备探测命令（STM32H563ZIT6 · R03-001） |
| [r03-stm32-h5-toolchain-002.md](./r03-stm32-h5-toolchain-002.md) | 工具链命令 | stm32-h5 | I2C：I2C 时钟/上拉测量与波形捕获 | STM32H5 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（STM32H503CBT6 · R03-002） |
| [r03-stm32-h5-toolchain-003.md](./r03-stm32-h5-toolchain-003.md) | 工具链命令 | stm32-h5 | I2C：I2C 总线恢复 9 时钟命令与脚本 | STM32H5 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（STM32H562RGT6 · R03-003） |
| [r03-stm32-h5-toolchain-004.md](./r03-stm32-h5-toolchain-004.md) | 工具链命令 | stm32-h5 | I2C：I2C 逻辑分析仪解码与导出 | STM32H5 工具链命令速查表：I2C 逻辑分析仪解码与导出（Nucleo-H563ZI · R03-004） |
| [r03-stm32-h5-toolchain-005.md](./r03-stm32-h5-toolchain-005.md) | 工具链命令 | stm32-h5 | I2C：I2C 驱动编译与日志过滤命令 | STM32H5 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32H533RET6 · R03-005） |
| [r03-stm32-h5-error-001.md](./r03-stm32-h5-error-001.md) | 错误码 | stm32-h5 | SPI：SPI 片选 CS 错误与 MODF | STM32H5 错误码速查表：SPI 片选 CS 错误与 MODF（STM32H563ZIT6 · R03-001） |
| [r03-stm32-h5-error-002.md](./r03-stm32-h5-error-002.md) | 错误码 | stm32-h5 | SPI：SPI 时钟过高/走线导致的误码 | STM32H5 错误码速查表：SPI 时钟过高/走线导致的误码（STM32H503CBT6 · R03-002） |
| [r03-stm32-h5-error-003.md](./r03-stm32-h5-error-003.md) | 错误码 | stm32-h5 | SPI：SPI 接收溢出 OVR 与数据丢失 | STM32H5 错误码速查表：SPI 接收溢出 OVR 与数据丢失（STM32H562RGT6 · R03-003） |
| [r03-stm32-h5-error-004.md](./r03-stm32-h5-error-004.md) | 错误码 | stm32-h5 | SPI：SPI DMA 缓冲/缓存一致性错误 | STM32H5 错误码速查表：SPI DMA 缓冲/缓存一致性错误（Nucleo-H563ZI · R03-004） |
| [r03-stm32-h5-api-001.md](./r03-stm32-h5-api-001.md) | API 对照 | stm32-h5 | UART：UART 轮询/中断收发 API | STM32H5 API 对照速查表：UART 轮询/中断收发 API（STM32H563ZIT6 · R03-001） |
| [r03-stm32-h5-api-002.md](./r03-stm32-h5-api-002.md) | API 对照 | stm32-h5 | UART：UART DMA 收发与空闲检测 API | STM32H5 API 对照速查表：UART DMA 收发与空闲检测 API（STM32H503CBT6 · R03-002） |
| [r03-stm32-h5-api-003.md](./r03-stm32-h5-api-003.md) | API 对照 | stm32-h5 | UART：UART 流控/RS485 方向 API | STM32H5 API 对照速查表：UART 流控/RS485 方向 API（STM32H562RGT6 · R03-003） |
| [r03-stm32-h5-api-004.md](./r03-stm32-h5-api-004.md) | API 对照 | stm32-h5 | UART：UART 错误回调与标志清除 API | STM32H5 API 对照速查表：UART 错误回调与标志清除 API（Nucleo-H563ZI · R03-004） |
| [r03-stm32-h5-api-005.md](./r03-stm32-h5-api-005.md) | API 对照 | stm32-h5 | UART：UART 环形缓冲/非阻塞 API | STM32H5 API 对照速查表：UART 环形缓冲/非阻塞 API（STM32H533RET6 · R03-005） |
| [r03-stm32-h5-porting-001.md](./r03-stm32-h5-porting-001.md) | 移植/验证 | stm32-h5 | CAN：CAN 过滤器/邮箱/FIFO 迁移 | STM32H5 移植/验证速查表：从 STM32F2 迁到 STM32H5——CAN 过滤器/邮箱/FIFO 迁移（STM32F2 → STM32H5 · R03-001） |
| [r03-stm32-h5-porting-002.md](./r03-stm32-h5-porting-002.md) | 移植/验证 | stm32-h5 | CAN：CAN 收发器/终端/隔离迁移 | STM32H5 移植/验证速查表：从 STM32F2 迁到 STM32H5——CAN 收发器/终端/隔离迁移（STM32F2 → STM32H5 · R03-002） |
| [r03-stm32-h5-porting-003.md](./r03-stm32-h5-porting-003.md) | 移植/验证 | stm32-h5 | CAN：CAN 中断/错误状态迁移 | STM32H5 移植/验证速查表：从 STM32F7 迁到 STM32H5——CAN 中断/错误状态迁移（STM32F7 → STM32H5 · R03-003） |
| [r03-stm32-h7-pinout-001.md](./r03-stm32-h7-pinout-001.md) | 引脚映射 | stm32-h7 | I2C：I2C 时钟拉伸与总线恢复引脚 | STM32H7 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（STM32H743ZIT6 · R03-001） |
| [r03-stm32-h7-pinout-002.md](./r03-stm32-h7-pinout-002.md) | 引脚映射 | stm32-h7 | I2C：I2C 地址扫描与冲突排查引脚 | STM32H7 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32H750VBT6 · R03-002） |
| [r03-stm32-h7-pinout-003.md](./r03-stm32-h7-pinout-003.md) | 引脚映射 | stm32-h7 | I2C：I2C 主机/从机引脚角色与地址脚 | STM32H7 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（STM32H723ZGT6 · R03-003） |
| [r03-stm32-h7-pinout-004.md](./r03-stm32-h7-pinout-004.md) | 引脚映射 | stm32-h7 | I2C：I2C 总线电容与上拉电阻核算 | STM32H7 引脚映射速查表：I2C 总线电容与上拉电阻核算（Nucleo-H743ZI2 · R03-004） |
| [r03-stm32-h7-pinout-005.md](./r03-stm32-h7-pinout-005.md) | 引脚映射 | stm32-h7 | I2C：I2C 400kHz/1MHz 模式引脚电气 | STM32H7 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（STM32H745ZIT6（双核） · R03-005） |
| [r03-stm32-h7-pinout-006.md](./r03-stm32-h7-pinout-006.md) | 引脚映射 | stm32-h7 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | STM32H7 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（STM32H743ZIT6 · R03-006） |
| [r03-stm32-h7-pinout-007.md](./r03-stm32-h7-pinout-007.md) | 引脚映射 | stm32-h7 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | STM32H7 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32H750VBT6 · R03-007） |
| [r03-stm32-h7-pinout-008.md](./r03-stm32-h7-pinout-008.md) | 引脚映射 | stm32-h7 | SPI：SPI 多从机 CS 引脚与片选扩展 | STM32H7 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（STM32H723ZGT6 · R03-008） |
| [r03-stm32-h7-pinout-009.md](./r03-stm32-h7-pinout-009.md) | 引脚映射 | stm32-h7 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | STM32H7 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Nucleo-H743ZI2 · R03-009） |
| [r03-stm32-h7-pinout-010.md](./r03-stm32-h7-pinout-010.md) | 引脚映射 | stm32-h7 | SPI：SPI DMA 通道与引脚复用 | STM32H7 引脚映射速查表：SPI DMA 通道与引脚复用（STM32H745ZIT6（双核） · R03-010） |
| [r03-stm32-h7-pinout-011.md](./r03-stm32-h7-pinout-011.md) | 引脚映射 | stm32-h7 | SPI：SPI Flash/存储启动占用引脚避让 | STM32H7 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32H743ZIT6 · R03-011） |
| [r03-stm32-h7-periph-001.md](./r03-stm32-h7-periph-001.md) | 外设/寄存器 | stm32-h7 | SPI：SPI 数据寄存器与 8/16 位帧 | STM32H7 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（STM32H743ZIT6 · R03-001） |
| [r03-stm32-h7-periph-002.md](./r03-stm32-h7-periph-002.md) | 外设/寄存器 | stm32-h7 | SPI：SPI DMA 发送/接收与中断标志 | STM32H7 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32H750VBT6 · R03-002） |
| [r03-stm32-h7-periph-003.md](./r03-stm32-h7-periph-003.md) | 外设/寄存器 | stm32-h7 | SPI：SPI 片选软件/硬件管理与 MODF | STM32H7 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（STM32H723ZGT6 · R03-003） |
| [r03-stm32-h7-periph-004.md](./r03-stm32-h7-periph-004.md) | 外设/寄存器 | stm32-h7 | SPI：SPI CRC/校验与错误标志寄存器 | STM32H7 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（Nucleo-H743ZI2 · R03-004） |
| [r03-stm32-h7-periph-005.md](./r03-stm32-h7-periph-005.md) | 外设/寄存器 | stm32-h7 | SPI：SPI 四线 QSPI 控制与地址模式 | STM32H7 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（STM32H745ZIT6（双核） · R03-005） |
| [r03-stm32-h7-periph-006.md](./r03-stm32-h7-periph-006.md) | 外设/寄存器 | stm32-h7 | UART：UART 控制寄存器与使能位配置 | STM32H7 外设/寄存器速查表：UART 控制寄存器与使能位配置（STM32H743ZIT6 · R03-006） |
| [r03-stm32-h7-periph-007.md](./r03-stm32-h7-periph-007.md) | 外设/寄存器 | stm32-h7 | UART：UART 波特率寄存器与误差计算 | STM32H7 外设/寄存器速查表：UART 波特率寄存器与误差计算（STM32H750VBT6 · R03-007） |
| [r03-stm32-h7-periph-008.md](./r03-stm32-h7-periph-008.md) | 外设/寄存器 | stm32-h7 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | STM32H7 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（STM32H723ZGT6 · R03-008） |
| [r03-stm32-h7-periph-009.md](./r03-stm32-h7-periph-009.md) | 外设/寄存器 | stm32-h7 | UART：UART 中断使能与接收/发送中断 | STM32H7 外设/寄存器速查表：UART 中断使能与接收/发送中断（Nucleo-H743ZI2 · R03-009） |
| [r03-stm32-h7-periph-010.md](./r03-stm32-h7-periph-010.md) | 外设/寄存器 | stm32-h7 | UART：UART DMA 与 IDLE 断帧寄存器 | STM32H7 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（STM32H745ZIT6（双核） · R03-010） |
| [r03-stm32-h7-periph-011.md](./r03-stm32-h7-periph-011.md) | 外设/寄存器 | stm32-h7 | UART：UART 硬件流控 RTS/CTS 寄存器 | STM32H7 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（STM32H743ZIT6 · R03-011） |
| [r03-stm32-h7-wiring-001.md](./r03-stm32-h7-wiring-001.md) | 模块接线 | stm32-h7 | UART：UART RS485 半双工接线与终端 | STM32H7 模块接线速查表：UART RS485 半双工接线与终端（STM32H743ZIT6 · R03-001） |
| [r03-stm32-h7-wiring-002.md](./r03-stm32-h7-wiring-002.md) | 模块接线 | stm32-h7 | UART：UART 自动下载/一键烧录接线 | STM32H7 模块接线速查表：UART 自动下载/一键烧录接线（STM32H750VBT6 · R03-002） |
| [r03-stm32-h7-wiring-003.md](./r03-stm32-h7-wiring-003.md) | 模块接线 | stm32-h7 | UART：UART 隔离串口与浪涌保护 | STM32H7 模块接线速查表：UART 隔离串口与浪涌保护（STM32H723ZGT6 · R03-003） |
| [r03-stm32-h7-wiring-004.md](./r03-stm32-h7-wiring-004.md) | 模块接线 | stm32-h7 | UART：UART 逻辑分析仪解码接线 | STM32H7 模块接线速查表：UART 逻辑分析仪解码接线（Nucleo-H743ZI2 · R03-004） |
| [r03-stm32-h7-wiring-005.md](./r03-stm32-h7-wiring-005.md) | 模块接线 | stm32-h7 | UART：UART 多机通信与地址接线 | STM32H7 模块接线速查表：UART 多机通信与地址接线（STM32H745ZIT6（双核） · R03-005） |
| [r03-stm32-h7-wiring-006.md](./r03-stm32-h7-wiring-006.md) | 模块接线 | stm32-h7 | CAN：CAN 收发器模块与 120Ω 终端 | STM32H7 模块接线速查表：CAN 收发器模块与 120Ω 终端（STM32H743ZIT6 · R03-006） |
| [r03-stm32-h7-toolchain-001.md](./r03-stm32-h7-toolchain-001.md) | 工具链命令 | stm32-h7 | CAN：CAN FD 配置与 mtu 设置命令 | STM32H7 工具链命令速查表：CAN FD 配置与 mtu 设置命令（STM32H743ZIT6 · R03-001） |
| [r03-stm32-h7-toolchain-002.md](./r03-stm32-h7-toolchain-002.md) | 工具链命令 | stm32-h7 | CAN：CAN 位定时/采样点计算命令 | STM32H7 工具链命令速查表：CAN 位定时/采样点计算命令（STM32H750VBT6 · R03-002） |
| [r03-stm32-h7-toolchain-003.md](./r03-stm32-h7-toolchain-003.md) | 工具链命令 | stm32-h7 | CAN：CAN 终端电阻测量与拓扑检查 | STM32H7 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32H723ZGT6 · R03-003） |
| [r03-stm32-h7-toolchain-004.md](./r03-stm32-h7-toolchain-004.md) | 工具链命令 | stm32-h7 | CAN：CAN 日志回放与总线负载测试 | STM32H7 工具链命令速查表：CAN 日志回放与总线负载测试（Nucleo-H743ZI2 · R03-004） |
| [r03-stm32-h7-toolchain-005.md](./r03-stm32-h7-toolchain-005.md) | 工具链命令 | stm32-h7 | CAN：CAN 固件烧录与回环测试命令 | STM32H7 工具链命令速查表：CAN 固件烧录与回环测试命令（STM32H745ZIT6（双核） · R03-005） |
| [r03-stm32-h7-toolchain-006.md](./r03-stm32-h7-toolchain-006.md) | 工具链命令 | stm32-h7 | I2C：I2C 扫描与寄存器读写命令 | STM32H7 工具链命令速查表：I2C 扫描与寄存器读写命令（STM32H743ZIT6 · R03-006） |
| [r03-stm32-h7-toolchain-007.md](./r03-stm32-h7-toolchain-007.md) | 工具链命令 | stm32-h7 | I2C：I2C SDK 初始化与设备探测命令 | STM32H7 工具链命令速查表：I2C SDK 初始化与设备探测命令（STM32H750VBT6 · R03-007） |
| [r03-stm32-h7-toolchain-008.md](./r03-stm32-h7-toolchain-008.md) | 工具链命令 | stm32-h7 | I2C：I2C 时钟/上拉测量与波形捕获 | STM32H7 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（STM32H723ZGT6 · R03-008） |
| [r03-stm32-h7-error-001.md](./r03-stm32-h7-error-001.md) | 错误码 | stm32-h7 | I2C：I2C 时钟拉伸超时与恢复失败 | STM32H7 错误码速查表：I2C 时钟拉伸超时与恢复失败（STM32H743ZIT6 · R03-001） |
| [r03-stm32-h7-error-002.md](./r03-stm32-h7-error-002.md) | 错误码 | stm32-h7 | I2C：I2C FIFO 溢出/接收丢失 | STM32H7 错误码速查表：I2C FIFO 溢出/接收丢失（STM32H750VBT6 · R03-002） |
| [r03-stm32-h7-error-003.md](./r03-stm32-h7-error-003.md) | 错误码 | stm32-h7 | I2C：I2C 引脚复用/上拉导致的电平错误 | STM32H7 错误码速查表：I2C 引脚复用/上拉导致的电平错误（STM32H723ZGT6 · R03-003） |
| [r03-stm32-h7-error-004.md](./r03-stm32-h7-error-004.md) | 错误码 | stm32-h7 | I2C：I2C DMA/中断标志未清错误 | STM32H7 错误码速查表：I2C DMA/中断标志未清错误（Nucleo-H743ZI2 · R03-004） |
| [r03-stm32-h7-error-005.md](./r03-stm32-h7-error-005.md) | 错误码 | stm32-h7 | I2C：I2C 电平/ESD 导致的随机错误 | STM32H7 错误码速查表：I2C 电平/ESD 导致的随机错误（STM32H745ZIT6（双核） · R03-005） |
| [r03-stm32-h7-error-006.md](./r03-stm32-h7-error-006.md) | 错误码 | stm32-h7 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | STM32H7 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（STM32H743ZIT6 · R03-006） |
| [r03-stm32-h7-error-007.md](./r03-stm32-h7-error-007.md) | 错误码 | stm32-h7 | SPI：SPI 片选 CS 错误与 MODF | STM32H7 错误码速查表：SPI 片选 CS 错误与 MODF（STM32H750VBT6 · R03-007） |
| [r03-stm32-h7-api-001.md](./r03-stm32-h7-api-001.md) | API 对照 | stm32-h7 | SPI：SPI 多从机设备添加/片选 API | STM32H7 API 对照速查表：SPI 多从机设备添加/片选 API（STM32H743ZIT6 · R03-001） |
| [r03-stm32-h7-api-002.md](./r03-stm32-h7-api-002.md) | API 对照 | stm32-h7 | SPI：SPI 传输超时/错误处理 API | STM32H7 API 对照速查表：SPI 传输超时/错误处理 API（STM32H750VBT6 · R03-002） |
| [r03-stm32-h7-api-003.md](./r03-stm32-h7-api-003.md) | API 对照 | stm32-h7 | SPI：SPI QSPI/四线模式 API | STM32H7 API 对照速查表：SPI QSPI/四线模式 API（STM32H723ZGT6 · R03-003） |
| [r03-stm32-h7-api-004.md](./r03-stm32-h7-api-004.md) | API 对照 | stm32-h7 | SPI：SPI 从机模式 API | STM32H7 API 对照速查表：SPI 从机模式 API（Nucleo-H743ZI2 · R03-004） |
| [r03-stm32-h7-api-005.md](./r03-stm32-h7-api-005.md) | API 对照 | stm32-h7 | SPI：SPI 不同 SDK 版本 API 差异 | STM32H7 API 对照速查表：SPI 不同 SDK 版本 API 差异（STM32H745ZIT6（双核） · R03-005） |
| [r03-stm32-h7-api-006.md](./r03-stm32-h7-api-006.md) | API 对照 | stm32-h7 | UART：UART 初始化与引脚配置 API | STM32H7 API 对照速查表：UART 初始化与引脚配置 API（STM32H743ZIT6 · R03-006） |
| [r03-stm32-h7-api-007.md](./r03-stm32-h7-api-007.md) | API 对照 | stm32-h7 | UART：UART 轮询/中断收发 API | STM32H7 API 对照速查表：UART 轮询/中断收发 API（STM32H750VBT6 · R03-007） |
| [r03-stm32-h7-porting-001.md](./r03-stm32-h7-porting-001.md) | 移植/验证 | stm32-h7 | UART：UART RS485 方向控制迁移 | STM32H7 移植/验证速查表：从 STM32G4 迁到 STM32H7——UART RS485 方向控制迁移（STM32G4 → STM32H7 · R03-001） |
| [r03-stm32-h7-porting-002.md](./r03-stm32-h7-porting-002.md) | 移植/验证 | stm32-h7 | UART：UART 错误回调迁移 | STM32H7 移植/验证速查表：从 STM32G4 迁到 STM32H7——UART 错误回调迁移（STM32G4 → STM32H7 · R03-002） |
| [r03-stm32-h7-porting-003.md](./r03-stm32-h7-porting-003.md) | 移植/验证 | stm32-h7 | UART：UART 日志/协议栈迁移 | STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——UART 日志/协议栈迁移（STM32U0/U5 → STM32H7 · R03-003） |
| [r03-stm32-h7-porting-004.md](./r03-stm32-h7-porting-004.md) | 移植/验证 | stm32-h7 | UART：UART 自动下载/调试口迁移 | STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——UART 自动下载/调试口迁移（STM32U0/U5 → STM32H7 · R03-004） |
| [r03-stm32-h7-porting-005.md](./r03-stm32-h7-porting-005.md) | 移植/验证 | stm32-h7 | UART：UART 低功耗/LPUART 迁移 | STM32H7 移植/验证速查表：从 STM32L5 迁到 STM32H7——UART 低功耗/LPUART 迁移（STM32L5 → STM32H7 · R03-005） |
| [r03-stm32-l0-pinout-001.md](./r03-stm32-l0-pinout-001.md) | 引脚映射 | stm32-l0 | I2C：I2C 时钟拉伸与总线恢复引脚 | STM32L0 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（STM32L053R8T6 · R03-001） |
| [r03-stm32-l0-pinout-002.md](./r03-stm32-l0-pinout-002.md) | 引脚映射 | stm32-l0 | I2C：I2C 地址扫描与冲突排查引脚 | STM32L0 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32L073RZT6 · R03-002） |
| [r03-stm32-l0-pinout-003.md](./r03-stm32-l0-pinout-003.md) | 引脚映射 | stm32-l0 | I2C：I2C 主机/从机引脚角色与地址脚 | STM32L0 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（STM32L010F4P6 · R03-003） |
| [r03-stm32-l0-pinout-004.md](./r03-stm32-l0-pinout-004.md) | 引脚映射 | stm32-l0 | I2C：I2C 总线电容与上拉电阻核算 | STM32L0 引脚映射速查表：I2C 总线电容与上拉电阻核算（Nucleo-L053R8 · R03-004） |
| [r03-stm32-l0-pinout-005.md](./r03-stm32-l0-pinout-005.md) | 引脚映射 | stm32-l0 | I2C：I2C 400kHz/1MHz 模式引脚电气 | STM32L0 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（STM32L031K6T6 · R03-005） |
| [r03-stm32-l0-pinout-006.md](./r03-stm32-l0-pinout-006.md) | 引脚映射 | stm32-l0 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | STM32L0 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（STM32L053R8T6 · R03-006） |
| [r03-stm32-l0-periph-001.md](./r03-stm32-l0-periph-001.md) | 外设/寄存器 | stm32-l0 | SPI：SPI 数据寄存器与 8/16 位帧 | STM32L0 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（STM32L053R8T6 · R03-001） |
| [r03-stm32-l0-periph-002.md](./r03-stm32-l0-periph-002.md) | 外设/寄存器 | stm32-l0 | SPI：SPI DMA 发送/接收与中断标志 | STM32L0 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32L073RZT6 · R03-002） |
| [r03-stm32-l0-periph-003.md](./r03-stm32-l0-periph-003.md) | 外设/寄存器 | stm32-l0 | SPI：SPI 片选软件/硬件管理与 MODF | STM32L0 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（STM32L010F4P6 · R03-003） |
| [r03-stm32-l0-periph-004.md](./r03-stm32-l0-periph-004.md) | 外设/寄存器 | stm32-l0 | SPI：SPI CRC/校验与错误标志寄存器 | STM32L0 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（Nucleo-L053R8 · R03-004） |
| [r03-stm32-l0-periph-005.md](./r03-stm32-l0-periph-005.md) | 外设/寄存器 | stm32-l0 | SPI：SPI 四线 QSPI 控制与地址模式 | STM32L0 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（STM32L031K6T6 · R03-005） |
| [r03-stm32-l0-periph-006.md](./r03-stm32-l0-periph-006.md) | 外设/寄存器 | stm32-l0 | UART：UART 控制寄存器与使能位配置 | STM32L0 外设/寄存器速查表：UART 控制寄存器与使能位配置（STM32L053R8T6 · R03-006） |
| [r03-stm32-l0-wiring-001.md](./r03-stm32-l0-wiring-001.md) | 模块接线 | stm32-l0 | UART：UART RS485 半双工接线与终端 | STM32L0 模块接线速查表：UART RS485 半双工接线与终端（STM32L053R8T6 · R03-001） |
| [r03-stm32-l0-wiring-002.md](./r03-stm32-l0-wiring-002.md) | 模块接线 | stm32-l0 | UART：UART 自动下载/一键烧录接线 | STM32L0 模块接线速查表：UART 自动下载/一键烧录接线（STM32L073RZT6 · R03-002） |
| [r03-stm32-l0-wiring-003.md](./r03-stm32-l0-wiring-003.md) | 模块接线 | stm32-l0 | UART：UART 隔离串口与浪涌保护 | STM32L0 模块接线速查表：UART 隔离串口与浪涌保护（STM32L010F4P6 · R03-003） |
| [r03-stm32-l0-toolchain-001.md](./r03-stm32-l0-toolchain-001.md) | 工具链命令 | stm32-l0 | CAN：CAN 2.0B 配置与 mtu 设置命令 | STM32L0 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（STM32L053R8T6 · R03-001） |
| [r03-stm32-l0-toolchain-002.md](./r03-stm32-l0-toolchain-002.md) | 工具链命令 | stm32-l0 | CAN：CAN 位定时/采样点计算命令 | STM32L0 工具链命令速查表：CAN 位定时/采样点计算命令（STM32L073RZT6 · R03-002） |
| [r03-stm32-l0-toolchain-003.md](./r03-stm32-l0-toolchain-003.md) | 工具链命令 | stm32-l0 | CAN：CAN 终端电阻测量与拓扑检查 | STM32L0 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32L010F4P6 · R03-003） |
| [r03-stm32-l0-toolchain-004.md](./r03-stm32-l0-toolchain-004.md) | 工具链命令 | stm32-l0 | CAN：CAN 日志回放与总线负载测试 | STM32L0 工具链命令速查表：CAN 日志回放与总线负载测试（Nucleo-L053R8 · R03-004） |
| [r03-stm32-l0-error-001.md](./r03-stm32-l0-error-001.md) | 错误码 | stm32-l0 | I2C：I2C 时钟拉伸超时与恢复失败 | STM32L0 错误码速查表：I2C 时钟拉伸超时与恢复失败（STM32L053R8T6 · R03-001） |
| [r03-stm32-l0-error-002.md](./r03-stm32-l0-error-002.md) | 错误码 | stm32-l0 | I2C：I2C FIFO 溢出/接收丢失 | STM32L0 错误码速查表：I2C FIFO 溢出/接收丢失（STM32L073RZT6 · R03-002） |
| [r03-stm32-l0-error-003.md](./r03-stm32-l0-error-003.md) | 错误码 | stm32-l0 | I2C：I2C 引脚复用/上拉导致的电平错误 | STM32L0 错误码速查表：I2C 引脚复用/上拉导致的电平错误（STM32L010F4P6 · R03-003） |
| [r03-stm32-l0-error-004.md](./r03-stm32-l0-error-004.md) | 错误码 | stm32-l0 | I2C：I2C DMA/中断标志未清错误 | STM32L0 错误码速查表：I2C DMA/中断标志未清错误（Nucleo-L053R8 · R03-004） |
| [r03-stm32-l0-api-001.md](./r03-stm32-l0-api-001.md) | API 对照 | stm32-l0 | SPI：SPI 多从机设备添加/片选 API | STM32L0 API 对照速查表：SPI 多从机设备添加/片选 API（STM32L053R8T6 · R03-001） |
| [r03-stm32-l0-api-002.md](./r03-stm32-l0-api-002.md) | API 对照 | stm32-l0 | SPI：SPI 传输超时/错误处理 API | STM32L0 API 对照速查表：SPI 传输超时/错误处理 API（STM32L073RZT6 · R03-002） |
| [r03-stm32-l0-api-003.md](./r03-stm32-l0-api-003.md) | API 对照 | stm32-l0 | SPI：SPI QSPI/四线模式 API | STM32L0 API 对照速查表：SPI QSPI/四线模式 API（STM32L010F4P6 · R03-003） |
| [r03-stm32-l0-api-004.md](./r03-stm32-l0-api-004.md) | API 对照 | stm32-l0 | SPI：SPI 从机模式 API | STM32L0 API 对照速查表：SPI 从机模式 API（Nucleo-L053R8 · R03-004） |
| [r03-stm32-l0-porting-001.md](./r03-stm32-l0-porting-001.md) | 移植/验证 | stm32-l0 | UART：UART RS485 方向控制迁移 | STM32L0 移植/验证速查表：从 STM32F3 迁到 STM32L0——UART RS485 方向控制迁移（STM32F3 → STM32L0 · R03-001） |
| [r03-stm32-l0-porting-002.md](./r03-stm32-l0-porting-002.md) | 移植/验证 | stm32-l0 | UART：UART 错误回调迁移 | STM32L0 移植/验证速查表：从 STM32H7 迁到 STM32L0——UART 错误回调迁移（STM32H7 → STM32L0 · R03-002） |
| [r03-stm32-l0-porting-003.md](./r03-stm32-l0-porting-003.md) | 移植/验证 | stm32-l0 | UART：UART 日志/协议栈迁移 | STM32L0 移植/验证速查表：从 STM32F1 迁到 STM32L0——UART 日志/协议栈迁移（STM32F1 → STM32L0 · R03-003） |
| [r03-stm32-l1-pinout-001.md](./r03-stm32-l1-pinout-001.md) | 引脚映射 | stm32-l1 | CAN：CAN 错误帧与总线故障引脚排查 | STM32L1 引脚映射速查表：CAN 错误帧与总线故障引脚排查（STM32L151C8T6 · R03-001） |
| [r03-stm32-l1-pinout-002.md](./r03-stm32-l1-pinout-002.md) | 引脚映射 | stm32-l1 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | STM32L1 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（STM32L152RBT6 · R03-002） |
| [r03-stm32-l1-pinout-003.md](./r03-stm32-l1-pinout-003.md) | 引脚映射 | stm32-l1 | I2C：I2C 多实例引脚复用与重映射 | STM32L1 引脚映射速查表：I2C 多实例引脚复用与重映射（STM32L152RET6 · R03-003） |
| [r03-stm32-l1-pinout-004.md](./r03-stm32-l1-pinout-004.md) | 引脚映射 | stm32-l1 | I2C：I2C 开漏输出与 5V 电平转换引脚 | STM32L1 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（Nucleo-L152RE · R03-004） |
| [r03-stm32-l1-pinout-005.md](./r03-stm32-l1-pinout-005.md) | 引脚映射 | stm32-l1 | I2C：I2C 时钟拉伸与总线恢复引脚 | STM32L1 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（STM32L151RCT6 · R03-005） |
| [r03-stm32-l1-pinout-006.md](./r03-stm32-l1-pinout-006.md) | 引脚映射 | stm32-l1 | I2C：I2C 地址扫描与冲突排查引脚 | STM32L1 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32L151C8T6 · R03-006） |
| [r03-stm32-l1-pinout-007.md](./r03-stm32-l1-pinout-007.md) | 引脚映射 | stm32-l1 | I2C：I2C 主机/从机引脚角色与地址脚 | STM32L1 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（STM32L152RBT6 · R03-007） |
| [r03-stm32-l1-periph-001.md](./r03-stm32-l1-periph-001.md) | 外设/寄存器 | stm32-l1 | I2C：I2C 从机地址过滤与双地址配置 | STM32L1 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（STM32L151C8T6 · R03-001） |
| [r03-stm32-l1-periph-002.md](./r03-stm32-l1-periph-002.md) | 外设/寄存器 | stm32-l1 | SPI：SPI 控制寄存器 CR1/CR2 配置 | STM32L1 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（STM32L152RBT6 · R03-002） |
| [r03-stm32-l1-periph-003.md](./r03-stm32-l1-periph-003.md) | 外设/寄存器 | stm32-l1 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | STM32L1 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STM32L152RET6 · R03-003） |
| [r03-stm32-l1-periph-004.md](./r03-stm32-l1-periph-004.md) | 外设/寄存器 | stm32-l1 | SPI：SPI 波特率预分频与时钟模式 | STM32L1 外设/寄存器速查表：SPI 波特率预分频与时钟模式（Nucleo-L152RE · R03-004） |
| [r03-stm32-l1-periph-005.md](./r03-stm32-l1-periph-005.md) | 外设/寄存器 | stm32-l1 | SPI：SPI 数据寄存器与 8/16 位帧 | STM32L1 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（STM32L151RCT6 · R03-005） |
| [r03-stm32-l1-periph-006.md](./r03-stm32-l1-periph-006.md) | 外设/寄存器 | stm32-l1 | SPI：SPI DMA 发送/接收与中断标志 | STM32L1 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32L151C8T6 · R03-006） |
| [r03-stm32-l1-periph-007.md](./r03-stm32-l1-periph-007.md) | 外设/寄存器 | stm32-l1 | SPI：SPI 片选软件/硬件管理与 MODF | STM32L1 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（STM32L152RBT6 · R03-007） |
| [r03-stm32-l1-wiring-001.md](./r03-stm32-l1-wiring-001.md) | 模块接线 | stm32-l1 | SPI：SPI SD 卡模块接线与电平 | STM32L1 模块接线速查表：SPI SD 卡模块接线与电平（STM32L151C8T6 · R03-001） |
| [r03-stm32-l1-wiring-002.md](./r03-stm32-l1-wiring-002.md) | 模块接线 | stm32-l1 | UART：USB-TTL 串口模块接线与共地 | STM32L1 模块接线速查表：USB-TTL 串口模块接线与共地（STM32L152RBT6 · R03-002） |
| [r03-stm32-l1-wiring-003.md](./r03-stm32-l1-wiring-003.md) | 模块接线 | stm32-l1 | UART：UART GPS/蓝牙模块接线 | STM32L1 模块接线速查表：UART GPS/蓝牙模块接线（STM32L152RET6 · R03-003） |
| [r03-stm32-l1-wiring-004.md](./r03-stm32-l1-wiring-004.md) | 模块接线 | stm32-l1 | UART：UART RS232 电平转换接线 | STM32L1 模块接线速查表：UART RS232 电平转换接线（Nucleo-L152RE · R03-004） |
| [r03-stm32-l1-toolchain-001.md](./r03-stm32-l1-toolchain-001.md) | 工具链命令 | stm32-l1 | UART：UART 协议解析与校验脚本命令 | STM32L1 工具链命令速查表：UART 协议解析与校验脚本命令（STM32L151C8T6 · R03-001） |
| [r03-stm32-l1-toolchain-002.md](./r03-stm32-l1-toolchain-002.md) | 工具链命令 | stm32-l1 | CAN：CAN 接口配置与 bitrate 设置命令 | STM32L1 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32L152RBT6 · R03-002） |
| [r03-stm32-l1-toolchain-003.md](./r03-stm32-l1-toolchain-003.md) | 工具链命令 | stm32-l1 | CAN：CAN 报文收发 candump/cansend 命令 | STM32L1 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32L152RET6 · R03-003） |
| [r03-stm32-l1-toolchain-004.md](./r03-stm32-l1-toolchain-004.md) | 工具链命令 | stm32-l1 | CAN：CAN 错误计数与状态查询命令 | STM32L1 工具链命令速查表：CAN 错误计数与状态查询命令（Nucleo-L152RE · R03-004） |
| [r03-stm32-l1-toolchain-005.md](./r03-stm32-l1-toolchain-005.md) | 工具链命令 | stm32-l1 | CAN：CAN 2.0B 配置与 mtu 设置命令 | STM32L1 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（STM32L151RCT6 · R03-005） |
| [r03-stm32-l1-error-001.md](./r03-stm32-l1-error-001.md) | 错误码 | stm32-l1 | CAN：CAN 隔离器/共模干扰错误 | STM32L1 错误码速查表：CAN 隔离器/共模干扰错误（STM32L151C8T6 · R03-001） |
| [r03-stm32-l1-error-002.md](./r03-stm32-l1-error-002.md) | 错误码 | stm32-l1 | I2C：I2C NACK/地址无应答错误 | STM32L1 错误码速查表：I2C NACK/地址无应答错误（STM32L152RBT6 · R03-002） |
| [r03-stm32-l1-error-003.md](./r03-stm32-l1-error-003.md) | 错误码 | stm32-l1 | I2C：I2C 仲裁丢失与多主冲突 | STM32L1 错误码速查表：I2C 仲裁丢失与多主冲突（STM32L152RET6 · R03-003） |
| [r03-stm32-l1-error-004.md](./r03-stm32-l1-error-004.md) | 错误码 | stm32-l1 | I2C：I2C 总线忙/SCL 被拉低超时 | STM32L1 错误码速查表：I2C 总线忙/SCL 被拉低超时（Nucleo-L152RE · R03-004） |
| [r03-stm32-l1-error-005.md](./r03-stm32-l1-error-005.md) | 错误码 | stm32-l1 | I2C：I2C 时钟拉伸超时与恢复失败 | STM32L1 错误码速查表：I2C 时钟拉伸超时与恢复失败（STM32L151RCT6 · R03-005） |
| [r03-stm32-l1-api-001.md](./r03-stm32-l1-api-001.md) | API 对照 | stm32-l1 | I2C：I2C 不同 SDK 版本 API 差异 | STM32L1 API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32L151C8T6 · R03-001） |
| [r03-stm32-l1-api-002.md](./r03-stm32-l1-api-002.md) | API 对照 | stm32-l1 | SPI：SPI 主机初始化与模式 API | STM32L1 API 对照速查表：SPI 主机初始化与模式 API（STM32L152RBT6 · R03-002） |
| [r03-stm32-l1-api-003.md](./r03-stm32-l1-api-003.md) | API 对照 | stm32-l1 | SPI：SPI 阻塞发送/接收/全双工 API | STM32L1 API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32L152RET6 · R03-003） |
| [r03-stm32-l1-api-004.md](./r03-stm32-l1-api-004.md) | API 对照 | stm32-l1 | SPI：SPI DMA/中断传输 API | STM32L1 API 对照速查表：SPI DMA/中断传输 API（Nucleo-L152RE · R03-004） |
| [r03-stm32-l1-porting-001.md](./r03-stm32-l1-porting-001.md) | 移植/验证 | stm32-l1 | SPI：SPI 四线 QSPI 迁移 | STM32L1 移植/验证速查表：从 STM32U0/U5 迁到 STM32L1——SPI 四线 QSPI 迁移（STM32U0/U5 → STM32L1 · R03-001） |
| [r03-stm32-l1-porting-002.md](./r03-stm32-l1-porting-002.md) | 移植/验证 | stm32-l1 | UART：UART 初始化/波特率迁移 | STM32L1 移植/验证速查表：从 STM32F7 迁到 STM32L1——UART 初始化/波特率迁移（STM32F7 → STM32L1 · R03-002） |
| [r03-stm32-l1-porting-003.md](./r03-stm32-l1-porting-003.md) | 移植/验证 | stm32-l1 | UART：UART 引脚/流控迁移 | STM32L1 移植/验证速查表：从 STM32F1 迁到 STM32L1——UART 引脚/流控迁移（STM32F1 → STM32L1 · R03-003） |
| [r03-stm32-l4-pinout-001.md](./r03-stm32-l4-pinout-001.md) | 引脚映射 | stm32-l4 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | STM32L4/L4+ 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32L476RGT6 · R03-001） |
| [r03-stm32-l4-pinout-002.md](./r03-stm32-l4-pinout-002.md) | 引脚映射 | stm32-l4 | SPI：SPI 多从机 CS 引脚与片选扩展 | STM32L4/L4+ 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（STM32L476VGT6 · R03-002） |
| [r03-stm32-l4-pinout-003.md](./r03-stm32-l4-pinout-003.md) | 引脚映射 | stm32-l4 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | STM32L4/L4+ 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32L431RCT6 · R03-003） |
| [r03-stm32-l4-pinout-004.md](./r03-stm32-l4-pinout-004.md) | 引脚映射 | stm32-l4 | SPI：SPI DMA 通道与引脚复用 | STM32L4/L4+ 引脚映射速查表：SPI DMA 通道与引脚复用（Nucleo-L476RG · R03-004） |
| [r03-stm32-l4-pinout-005.md](./r03-stm32-l4-pinout-005.md) | 引脚映射 | stm32-l4 | SPI：SPI Flash/存储启动占用引脚避让 | STM32L4/L4+ 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32L4R5ZI（L4+） · R03-005） |
| [r03-stm32-l4-pinout-006.md](./r03-stm32-l4-pinout-006.md) | 引脚映射 | stm32-l4 | SPI：SPI 串联电阻与电平转换引脚 | STM32L4/L4+ 引脚映射速查表：SPI 串联电阻与电平转换引脚（STM32L476RGT6 · R03-006） |
| [r03-stm32-l4-pinout-007.md](./r03-stm32-l4-pinout-007.md) | 引脚映射 | stm32-l4 | SPI：SPI 菊花链与移位寄存器接线引脚 | STM32L4/L4+ 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（STM32L476VGT6 · R03-007） |
| [r03-stm32-l4-pinout-008.md](./r03-stm32-l4-pinout-008.md) | 引脚映射 | stm32-l4 | UART：UART TX/RX 交叉与调试串口引脚 | STM32L4/L4+ 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STM32L431RCT6 · R03-008） |
| [r03-stm32-l4-pinout-009.md](./r03-stm32-l4-pinout-009.md) | 引脚映射 | stm32-l4 | UART：UART RTS/CTS 硬件流控引脚 | STM32L4/L4+ 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Nucleo-L476RG · R03-009） |
| [r03-stm32-l4-periph-001.md](./r03-stm32-l4-periph-001.md) | 外设/寄存器 | stm32-l4 | UART：UART 波特率寄存器与误差计算 | STM32L4/L4+ 外设/寄存器速查表：UART 波特率寄存器与误差计算（STM32L476RGT6 · R03-001） |
| [r03-stm32-l4-periph-002.md](./r03-stm32-l4-periph-002.md) | 外设/寄存器 | stm32-l4 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | STM32L4/L4+ 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（STM32L476VGT6 · R03-002） |
| [r03-stm32-l4-periph-003.md](./r03-stm32-l4-periph-003.md) | 外设/寄存器 | stm32-l4 | UART：UART 中断使能与接收/发送中断 | STM32L4/L4+ 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32L431RCT6 · R03-003） |
| [r03-stm32-l4-periph-004.md](./r03-stm32-l4-periph-004.md) | 外设/寄存器 | stm32-l4 | UART：UART DMA 与 IDLE 断帧寄存器 | STM32L4/L4+ 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Nucleo-L476RG · R03-004） |
| [r03-stm32-l4-periph-005.md](./r03-stm32-l4-periph-005.md) | 外设/寄存器 | stm32-l4 | UART：UART 硬件流控 RTS/CTS 寄存器 | STM32L4/L4+ 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（STM32L4R5ZI（L4+） · R03-005） |
| [r03-stm32-l4-periph-006.md](./r03-stm32-l4-periph-006.md) | 外设/寄存器 | stm32-l4 | UART：UART RS485 方向控制寄存器 | STM32L4/L4+ 外设/寄存器速查表：UART RS485 方向控制寄存器（STM32L476RGT6 · R03-006） |
| [r03-stm32-l4-periph-007.md](./r03-stm32-l4-periph-007.md) | 外设/寄存器 | stm32-l4 | UART：LPUART 低功耗时钟与唤醒寄存器 | STM32L4/L4+ 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（STM32L476VGT6 · R03-007） |
| [r03-stm32-l4-periph-008.md](./r03-stm32-l4-periph-008.md) | 外设/寄存器 | stm32-l4 | CAN：CAN 模式寄存器与初始化/正常模式 | STM32L4/L4+ 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STM32L431RCT6 · R03-008） |
| [r03-stm32-l4-periph-009.md](./r03-stm32-l4-periph-009.md) | 外设/寄存器 | stm32-l4 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | STM32L4/L4+ 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Nucleo-L476RG · R03-009） |
| [r03-stm32-l4-wiring-001.md](./r03-stm32-l4-wiring-001.md) | 模块接线 | stm32-l4 | CAN：CAN 2.0B 收发器与分裂终端接线 | STM32L4/L4+ 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（STM32L476RGT6 · R03-001） |
| [r03-stm32-l4-wiring-002.md](./r03-stm32-l4-wiring-002.md) | 模块接线 | stm32-l4 | CAN：CAN 隔离收发器与隔离电源接线 | STM32L4/L4+ 模块接线速查表：CAN 隔离收发器与隔离电源接线（STM32L476VGT6 · R03-002） |
| [r03-stm32-l4-wiring-003.md](./r03-stm32-l4-wiring-003.md) | 模块接线 | stm32-l4 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | STM32L4/L4+ 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（STM32L431RCT6 · R03-003） |
| [r03-stm32-l4-wiring-004.md](./r03-stm32-l4-wiring-004.md) | 模块接线 | stm32-l4 | CAN：CAN 分支拓扑与终端电阻测量 | STM32L4/L4+ 模块接线速查表：CAN 分支拓扑与终端电阻测量（Nucleo-L476RG · R03-004） |
| [r03-stm32-l4-wiring-005.md](./r03-stm32-l4-wiring-005.md) | 模块接线 | stm32-l4 | CAN：CAN 与 MCU 共地/浪涌保护 | STM32L4/L4+ 模块接线速查表：CAN 与 MCU 共地/浪涌保护（STM32L4R5ZI（L4+） · R03-005） |
| [r03-stm32-l4-toolchain-001.md](./r03-stm32-l4-toolchain-001.md) | 工具链命令 | stm32-l4 | I2C：I2C SDK 初始化与设备探测命令 | STM32L4/L4+ 工具链命令速查表：I2C SDK 初始化与设备探测命令（STM32L476RGT6 · R03-001） |
| [r03-stm32-l4-toolchain-002.md](./r03-stm32-l4-toolchain-002.md) | 工具链命令 | stm32-l4 | I2C：I2C 时钟/上拉测量与波形捕获 | STM32L4/L4+ 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（STM32L476VGT6 · R03-002） |
| [r03-stm32-l4-toolchain-003.md](./r03-stm32-l4-toolchain-003.md) | 工具链命令 | stm32-l4 | I2C：I2C 总线恢复 9 时钟命令与脚本 | STM32L4/L4+ 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（STM32L431RCT6 · R03-003） |
| [r03-stm32-l4-toolchain-004.md](./r03-stm32-l4-toolchain-004.md) | 工具链命令 | stm32-l4 | I2C：I2C 逻辑分析仪解码与导出 | STM32L4/L4+ 工具链命令速查表：I2C 逻辑分析仪解码与导出（Nucleo-L476RG · R03-004） |
| [r03-stm32-l4-toolchain-005.md](./r03-stm32-l4-toolchain-005.md) | 工具链命令 | stm32-l4 | I2C：I2C 驱动编译与日志过滤命令 | STM32L4/L4+ 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32L4R5ZI（L4+） · R03-005） |
| [r03-stm32-l4-toolchain-006.md](./r03-stm32-l4-toolchain-006.md) | 工具链命令 | stm32-l4 | I2C：I2C 从机地址扫描批量脚本 | STM32L4/L4+ 工具链命令速查表：I2C 从机地址扫描批量脚本（STM32L476RGT6 · R03-006） |
| [r03-stm32-l4-error-001.md](./r03-stm32-l4-error-001.md) | 错误码 | stm32-l4 | SPI：SPI 片选 CS 错误与 MODF | STM32L4/L4+ 错误码速查表：SPI 片选 CS 错误与 MODF（STM32L476RGT6 · R03-001） |
| [r03-stm32-l4-error-002.md](./r03-stm32-l4-error-002.md) | 错误码 | stm32-l4 | SPI：SPI 时钟过高/走线导致的误码 | STM32L4/L4+ 错误码速查表：SPI 时钟过高/走线导致的误码（STM32L476VGT6 · R03-002） |
| [r03-stm32-l4-error-003.md](./r03-stm32-l4-error-003.md) | 错误码 | stm32-l4 | SPI：SPI 接收溢出 OVR 与数据丢失 | STM32L4/L4+ 错误码速查表：SPI 接收溢出 OVR 与数据丢失（STM32L431RCT6 · R03-003） |
| [r03-stm32-l4-error-004.md](./r03-stm32-l4-error-004.md) | 错误码 | stm32-l4 | SPI：SPI DMA 缓冲/缓存一致性错误 | STM32L4/L4+ 错误码速查表：SPI DMA 缓冲/缓存一致性错误（Nucleo-L476RG · R03-004） |
| [r03-stm32-l4-error-005.md](./r03-stm32-l4-error-005.md) | 错误码 | stm32-l4 | SPI：SPI 多从机冲突与 MISO 争用 | STM32L4/L4+ 错误码速查表：SPI 多从机冲突与 MISO 争用（STM32L4R5ZI（L4+） · R03-005） |
| [r03-stm32-l4-error-006.md](./r03-stm32-l4-error-006.md) | 错误码 | stm32-l4 | SPI：SPI Flash/屏初始化失败错误 | STM32L4/L4+ 错误码速查表：SPI Flash/屏初始化失败错误（STM32L476RGT6 · R03-006） |
| [r03-stm32-l4-api-001.md](./r03-stm32-l4-api-001.md) | API 对照 | stm32-l4 | UART：UART 轮询/中断收发 API | STM32L4/L4+ API 对照速查表：UART 轮询/中断收发 API（STM32L476RGT6 · R03-001） |
| [r03-stm32-l4-api-002.md](./r03-stm32-l4-api-002.md) | API 对照 | stm32-l4 | UART：UART DMA 收发与空闲检测 API | STM32L4/L4+ API 对照速查表：UART DMA 收发与空闲检测 API（STM32L476VGT6 · R03-002） |
| [r03-stm32-l4-api-003.md](./r03-stm32-l4-api-003.md) | API 对照 | stm32-l4 | UART：UART 流控/RS485 方向 API | STM32L4/L4+ API 对照速查表：UART 流控/RS485 方向 API（STM32L431RCT6 · R03-003） |
| [r03-stm32-l4-api-004.md](./r03-stm32-l4-api-004.md) | API 对照 | stm32-l4 | UART：UART 错误回调与标志清除 API | STM32L4/L4+ API 对照速查表：UART 错误回调与标志清除 API（Nucleo-L476RG · R03-004） |
| [r03-stm32-l4-api-005.md](./r03-stm32-l4-api-005.md) | API 对照 | stm32-l4 | UART：UART 环形缓冲/非阻塞 API | STM32L4/L4+ API 对照速查表：UART 环形缓冲/非阻塞 API（STM32L4R5ZI（L4+） · R03-005） |
| [r03-stm32-l4-api-006.md](./r03-stm32-l4-api-006.md) | API 对照 | stm32-l4 | UART：UART 低功耗唤醒 API | STM32L4/L4+ API 对照速查表：UART 低功耗唤醒 API（STM32L476RGT6 · R03-006） |
| [r03-stm32-l4-porting-001.md](./r03-stm32-l4-porting-001.md) | 移植/验证 | stm32-l4 | CAN：CAN 过滤器/邮箱/FIFO 迁移 | STM32L4/L4+ 移植/验证速查表：从 STM32WB/WL 迁到 STM32L4/L4+——CAN 过滤器/邮箱/FIFO 迁移（STM32WB/WL → STM32L4/L4+ · R03-001） |
| [r03-stm32-l4-porting-002.md](./r03-stm32-l4-porting-002.md) | 移植/验证 | stm32-l4 | CAN：CAN 收发器/终端/隔离迁移 | STM32L4/L4+ 移植/验证速查表：从 STM32F4 迁到 STM32L4/L4+——CAN 收发器/终端/隔离迁移（STM32F4 → STM32L4/L4+ · R03-002） |
| [r03-stm32-l4-porting-003.md](./r03-stm32-l4-porting-003.md) | 移植/验证 | stm32-l4 | CAN：CAN 中断/错误状态迁移 | STM32L4/L4+ 移植/验证速查表：从 STM32L5 迁到 STM32L4/L4+——CAN 中断/错误状态迁移（STM32L5 → STM32L4/L4+ · R03-003） |
| [r03-stm32-l4-porting-004.md](./r03-stm32-l4-porting-004.md) | 移植/验证 | stm32-l4 | CAN：CAN 2.0B 升级迁移 | STM32L4/L4+ 移植/验证速查表：从 STM32F3 迁到 STM32L4/L4+——CAN 2.0B 升级迁移（STM32F3 → STM32L4/L4+ · R03-004） |
| [r03-stm32-l5-pinout-001.md](./r03-stm32-l5-pinout-001.md) | 引脚映射 | stm32-l5 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | STM32L5 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32L552ZET6 · R03-001） |
| [r03-stm32-l5-pinout-002.md](./r03-stm32-l5-pinout-002.md) | 引脚映射 | stm32-l5 | SPI：SPI DMA 通道与引脚复用 | STM32L5 引脚映射速查表：SPI DMA 通道与引脚复用（STM32L562QEI6 · R03-002） |
| [r03-stm32-l5-pinout-003.md](./r03-stm32-l5-pinout-003.md) | 引脚映射 | stm32-l5 | SPI：SPI Flash/存储启动占用引脚避让 | STM32L5 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32L552CET6 · R03-003） |
| [r03-stm32-l5-pinout-004.md](./r03-stm32-l5-pinout-004.md) | 引脚映射 | stm32-l5 | SPI：SPI 串联电阻与电平转换引脚 | STM32L5 引脚映射速查表：SPI 串联电阻与电平转换引脚（Nucleo-L552ZE-Q · R03-004） |
| [r03-stm32-l5-pinout-005.md](./r03-stm32-l5-pinout-005.md) | 引脚映射 | stm32-l5 | SPI：SPI 菊花链与移位寄存器接线引脚 | STM32L5 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（STM32L562RET6 · R03-005） |
| [r03-stm32-l5-pinout-006.md](./r03-stm32-l5-pinout-006.md) | 引脚映射 | stm32-l5 | UART：UART TX/RX 交叉与调试串口引脚 | STM32L5 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STM32L552ZET6 · R03-006） |
| [r03-stm32-l5-periph-001.md](./r03-stm32-l5-periph-001.md) | 外设/寄存器 | stm32-l5 | UART：UART 中断使能与接收/发送中断 | STM32L5 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32L552ZET6 · R03-001） |
| [r03-stm32-l5-periph-002.md](./r03-stm32-l5-periph-002.md) | 外设/寄存器 | stm32-l5 | UART：UART DMA 与 IDLE 断帧寄存器 | STM32L5 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（STM32L562QEI6 · R03-002） |
| [r03-stm32-l5-periph-003.md](./r03-stm32-l5-periph-003.md) | 外设/寄存器 | stm32-l5 | UART：UART 硬件流控 RTS/CTS 寄存器 | STM32L5 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（STM32L552CET6 · R03-003） |
| [r03-stm32-l5-periph-004.md](./r03-stm32-l5-periph-004.md) | 外设/寄存器 | stm32-l5 | UART：UART RS485 方向控制寄存器 | STM32L5 外设/寄存器速查表：UART RS485 方向控制寄存器（Nucleo-L552ZE-Q · R03-004） |
| [r03-stm32-l5-periph-005.md](./r03-stm32-l5-periph-005.md) | 外设/寄存器 | stm32-l5 | UART：LPUART 低功耗时钟与唤醒寄存器 | STM32L5 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（STM32L562RET6 · R03-005） |
| [r03-stm32-l5-periph-006.md](./r03-stm32-l5-periph-006.md) | 外设/寄存器 | stm32-l5 | CAN：CAN 模式寄存器与初始化/正常模式 | STM32L5 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STM32L552ZET6 · R03-006） |
| [r03-stm32-l5-wiring-001.md](./r03-stm32-l5-wiring-001.md) | 模块接线 | stm32-l5 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | STM32L5 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（STM32L552ZET6 · R03-001） |
| [r03-stm32-l5-wiring-002.md](./r03-stm32-l5-wiring-002.md) | 模块接线 | stm32-l5 | CAN：CAN 分支拓扑与终端电阻测量 | STM32L5 模块接线速查表：CAN 分支拓扑与终端电阻测量（STM32L562QEI6 · R03-002） |
| [r03-stm32-l5-wiring-003.md](./r03-stm32-l5-wiring-003.md) | 模块接线 | stm32-l5 | CAN：CAN 与 MCU 共地/浪涌保护 | STM32L5 模块接线速查表：CAN 与 MCU 共地/浪涌保护（STM32L552CET6 · R03-003） |
| [r03-stm32-l5-toolchain-001.md](./r03-stm32-l5-toolchain-001.md) | 工具链命令 | stm32-l5 | I2C：I2C 总线恢复 9 时钟命令与脚本 | STM32L5 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（STM32L552ZET6 · R03-001） |
| [r03-stm32-l5-toolchain-002.md](./r03-stm32-l5-toolchain-002.md) | 工具链命令 | stm32-l5 | I2C：I2C 逻辑分析仪解码与导出 | STM32L5 工具链命令速查表：I2C 逻辑分析仪解码与导出（STM32L562QEI6 · R03-002） |
| [r03-stm32-l5-toolchain-003.md](./r03-stm32-l5-toolchain-003.md) | 工具链命令 | stm32-l5 | I2C：I2C 驱动编译与日志过滤命令 | STM32L5 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32L552CET6 · R03-003） |
| [r03-stm32-l5-toolchain-004.md](./r03-stm32-l5-toolchain-004.md) | 工具链命令 | stm32-l5 | I2C：I2C 从机地址扫描批量脚本 | STM32L5 工具链命令速查表：I2C 从机地址扫描批量脚本（Nucleo-L552ZE-Q · R03-004） |
| [r03-stm32-l5-error-001.md](./r03-stm32-l5-error-001.md) | 错误码 | stm32-l5 | SPI：SPI 接收溢出 OVR 与数据丢失 | STM32L5 错误码速查表：SPI 接收溢出 OVR 与数据丢失（STM32L552ZET6 · R03-001） |
| [r03-stm32-l5-error-002.md](./r03-stm32-l5-error-002.md) | 错误码 | stm32-l5 | SPI：SPI DMA 缓冲/缓存一致性错误 | STM32L5 错误码速查表：SPI DMA 缓冲/缓存一致性错误（STM32L562QEI6 · R03-002） |
| [r03-stm32-l5-error-003.md](./r03-stm32-l5-error-003.md) | 错误码 | stm32-l5 | SPI：SPI 多从机冲突与 MISO 争用 | STM32L5 错误码速查表：SPI 多从机冲突与 MISO 争用（STM32L552CET6 · R03-003） |
| [r03-stm32-l5-error-004.md](./r03-stm32-l5-error-004.md) | 错误码 | stm32-l5 | SPI：SPI Flash/屏初始化失败错误 | STM32L5 错误码速查表：SPI Flash/屏初始化失败错误（Nucleo-L552ZE-Q · R03-004） |
| [r03-stm32-l5-api-001.md](./r03-stm32-l5-api-001.md) | API 对照 | stm32-l5 | UART：UART 流控/RS485 方向 API | STM32L5 API 对照速查表：UART 流控/RS485 方向 API（STM32L552ZET6 · R03-001） |
| [r03-stm32-l5-api-002.md](./r03-stm32-l5-api-002.md) | API 对照 | stm32-l5 | UART：UART 错误回调与标志清除 API | STM32L5 API 对照速查表：UART 错误回调与标志清除 API（STM32L562QEI6 · R03-002） |
| [r03-stm32-l5-api-003.md](./r03-stm32-l5-api-003.md) | API 对照 | stm32-l5 | UART：UART 环形缓冲/非阻塞 API | STM32L5 API 对照速查表：UART 环形缓冲/非阻塞 API（STM32L552CET6 · R03-003） |
| [r03-stm32-l5-api-004.md](./r03-stm32-l5-api-004.md) | API 对照 | stm32-l5 | UART：UART 低功耗唤醒 API | STM32L5 API 对照速查表：UART 低功耗唤醒 API（Nucleo-L552ZE-Q · R03-004） |
| [r03-stm32-l5-porting-001.md](./r03-stm32-l5-porting-001.md) | 移植/验证 | stm32-l5 | CAN：CAN 中断/错误状态迁移 | STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——CAN 中断/错误状态迁移（STM32H7 → STM32L5 · R03-001） |
| [r03-stm32-l5-porting-002.md](./r03-stm32-l5-porting-002.md) | 移植/验证 | stm32-l5 | CAN：CAN FD 升级迁移 | STM32L5 移植/验证速查表：从 STM32WB/WL 迁到 STM32L5——CAN FD 升级迁移（STM32WB/WL → STM32L5 · R03-002） |
| [r03-stm32-l5-porting-003.md](./r03-stm32-l5-porting-003.md) | 移植/验证 | stm32-l5 | CAN：CAN 协议栈/CANopen/UDS 迁移 | STM32L5 移植/验证速查表：从 STM32G4 迁到 STM32L5——CAN 协议栈/CANopen/UDS 迁移（STM32G4 → STM32L5 · R03-003） |
| [r03-stm32-mp1-pinout-001.md](./r03-stm32-mp1-pinout-001.md) | 引脚映射 | stm32-mp1 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | STM32MP1 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32MP157A-DK1 · R03-001） |
| [r03-stm32-mp1-pinout-002.md](./r03-stm32-mp1-pinout-002.md) | 引脚映射 | stm32-mp1 | SPI：SPI DMA 通道与引脚复用 | STM32MP1 引脚映射速查表：SPI DMA 通道与引脚复用（STM32MP157C-DK2 · R03-002） |
| [r03-stm32-mp1-pinout-003.md](./r03-stm32-mp1-pinout-003.md) | 引脚映射 | stm32-mp1 | SPI：SPI Flash/存储启动占用引脚避让 | STM32MP1 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32MP157F-DK2 · R03-003） |
| [r03-stm32-mp1-pinout-004.md](./r03-stm32-mp1-pinout-004.md) | 引脚映射 | stm32-mp1 | SPI：SPI 串联电阻与电平转换引脚 | STM32MP1 引脚映射速查表：SPI 串联电阻与电平转换引脚（STM32MP135F-DK · R03-004） |
| [r03-stm32-mp1-pinout-005.md](./r03-stm32-mp1-pinout-005.md) | 引脚映射 | stm32-mp1 | SPI：SPI 菊花链与移位寄存器接线引脚 | STM32MP1 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（STM32MP157AAC · R03-005） |
| [r03-stm32-mp1-periph-001.md](./r03-stm32-mp1-periph-001.md) | 外设/寄存器 | stm32-mp1 | UART：UART 中断使能与接收/发送中断 | STM32MP1 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32MP157A-DK1 · R03-001） |
| [r03-stm32-mp1-periph-002.md](./r03-stm32-mp1-periph-002.md) | 外设/寄存器 | stm32-mp1 | UART：UART DMA 与 IDLE 断帧寄存器 | STM32MP1 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（STM32MP157C-DK2 · R03-002） |
| [r03-stm32-mp1-periph-003.md](./r03-stm32-mp1-periph-003.md) | 外设/寄存器 | stm32-mp1 | UART：UART 硬件流控 RTS/CTS 寄存器 | STM32MP1 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（STM32MP157F-DK2 · R03-003） |
| [r03-stm32-mp1-periph-004.md](./r03-stm32-mp1-periph-004.md) | 外设/寄存器 | stm32-mp1 | UART：UART RS485 方向控制寄存器 | STM32MP1 外设/寄存器速查表：UART RS485 方向控制寄存器（STM32MP135F-DK · R03-004） |
| [r03-stm32-mp1-periph-005.md](./r03-stm32-mp1-periph-005.md) | 外设/寄存器 | stm32-mp1 | UART：LPUART 低功耗时钟与唤醒寄存器 | STM32MP1 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（STM32MP157AAC · R03-005） |
| [r03-stm32-mp1-wiring-001.md](./r03-stm32-mp1-wiring-001.md) | 模块接线 | stm32-mp1 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | STM32MP1 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（STM32MP157A-DK1 · R03-001） |
| [r03-stm32-mp1-wiring-002.md](./r03-stm32-mp1-wiring-002.md) | 模块接线 | stm32-mp1 | CAN：CAN 分支拓扑与终端电阻测量 | STM32MP1 模块接线速查表：CAN 分支拓扑与终端电阻测量（STM32MP157C-DK2 · R03-002） |
| [r03-stm32-mp1-wiring-003.md](./r03-stm32-mp1-wiring-003.md) | 模块接线 | stm32-mp1 | CAN：CAN 与 MCU 共地/浪涌保护 | STM32MP1 模块接线速查表：CAN 与 MCU 共地/浪涌保护（STM32MP157F-DK2 · R03-003） |
| [r03-stm32-mp1-toolchain-001.md](./r03-stm32-mp1-toolchain-001.md) | 工具链命令 | stm32-mp1 | I2C：I2C 总线恢复 9 时钟命令与脚本 | STM32MP1 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（STM32MP157A-DK1 · R03-001） |
| [r03-stm32-mp1-toolchain-002.md](./r03-stm32-mp1-toolchain-002.md) | 工具链命令 | stm32-mp1 | I2C：I2C 逻辑分析仪解码与导出 | STM32MP1 工具链命令速查表：I2C 逻辑分析仪解码与导出（STM32MP157C-DK2 · R03-002） |
| [r03-stm32-mp1-toolchain-003.md](./r03-stm32-mp1-toolchain-003.md) | 工具链命令 | stm32-mp1 | I2C：I2C 驱动编译与日志过滤命令 | STM32MP1 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32MP157F-DK2 · R03-003） |
| [r03-stm32-mp1-toolchain-004.md](./r03-stm32-mp1-toolchain-004.md) | 工具链命令 | stm32-mp1 | I2C：I2C 从机地址扫描批量脚本 | STM32MP1 工具链命令速查表：I2C 从机地址扫描批量脚本（STM32MP135F-DK · R03-004） |
| [r03-stm32-mp1-error-001.md](./r03-stm32-mp1-error-001.md) | 错误码 | stm32-mp1 | SPI：SPI 接收溢出 OVR 与数据丢失 | STM32MP1 错误码速查表：SPI 接收溢出 OVR 与数据丢失（STM32MP157A-DK1 · R03-001） |
| [r03-stm32-mp1-error-002.md](./r03-stm32-mp1-error-002.md) | 错误码 | stm32-mp1 | SPI：SPI DMA 缓冲/缓存一致性错误 | STM32MP1 错误码速查表：SPI DMA 缓冲/缓存一致性错误（STM32MP157C-DK2 · R03-002） |
| [r03-stm32-mp1-error-003.md](./r03-stm32-mp1-error-003.md) | 错误码 | stm32-mp1 | SPI：SPI 多从机冲突与 MISO 争用 | STM32MP1 错误码速查表：SPI 多从机冲突与 MISO 争用（STM32MP157F-DK2 · R03-003） |
| [r03-stm32-mp1-api-001.md](./r03-stm32-mp1-api-001.md) | API 对照 | stm32-mp1 | UART：UART 流控/RS485 方向 API | STM32MP1 API 对照速查表：UART 流控/RS485 方向 API（STM32MP157A-DK1 · R03-001） |
| [r03-stm32-mp1-api-002.md](./r03-stm32-mp1-api-002.md) | API 对照 | stm32-mp1 | UART：UART 错误回调与标志清除 API | STM32MP1 API 对照速查表：UART 错误回调与标志清除 API（STM32MP157C-DK2 · R03-002） |
| [r03-stm32-mp1-api-003.md](./r03-stm32-mp1-api-003.md) | API 对照 | stm32-mp1 | UART：UART 环形缓冲/非阻塞 API | STM32MP1 API 对照速查表：UART 环形缓冲/非阻塞 API（STM32MP157F-DK2 · R03-003） |
| [r03-stm32-mp1-porting-001.md](./r03-stm32-mp1-porting-001.md) | 移植/验证 | stm32-mp1 | CAN：CAN 中断/错误状态迁移 | STM32MP1 移植/验证速查表：从 STM32WB/WL 迁到 STM32MP1——CAN 中断/错误状态迁移（STM32WB/WL → STM32MP1 · R03-001） |
| [r03-stm32-mp1-porting-002.md](./r03-stm32-mp1-porting-002.md) | 移植/验证 | stm32-mp1 | CAN：CAN FD 升级迁移 | STM32MP1 移植/验证速查表：从 STM32WB/WL 迁到 STM32MP1——CAN FD 升级迁移（STM32WB/WL → STM32MP1 · R03-002） |
| [r03-stm32-u0-u5-pinout-001.md](./r03-stm32-u0-u5-pinout-001.md) | 引脚映射 | stm32-u0-u5 | CAN：CAN 位定时与采样点时钟源引脚 | STM32U0/U5 引脚映射速查表：CAN 位定时与采样点时钟源引脚（STM32U083RCT6 · R03-001） |
| [r03-stm32-u0-u5-pinout-002.md](./r03-stm32-u0-u5-pinout-002.md) | 引脚映射 | stm32-u0-u5 | CAN：CAN 过滤器与接收引脚复用 | STM32U0/U5 引脚映射速查表：CAN 过滤器与接收引脚复用（STM32U545CET6 · R03-002） |
| [r03-stm32-u0-u5-pinout-003.md](./r03-stm32-u0-u5-pinout-003.md) | 引脚映射 | stm32-u0-u5 | CAN：CAN 低功耗唤醒与待机控制引脚 | STM32U0/U5 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（STM32U575ZIT6 · R03-003） |
| [r03-stm32-u0-u5-pinout-004.md](./r03-stm32-u0-u5-pinout-004.md) | 引脚映射 | stm32-u0-u5 | CAN：CAN 总线拓扑、分支长度与终端测量 | STM32U0/U5 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（STM32U599J-DK · R03-004） |
| [r03-stm32-u0-u5-pinout-005.md](./r03-stm32-u0-u5-pinout-005.md) | 引脚映射 | stm32-u0-u5 | CAN：CAN 错误帧与总线故障引脚排查 | STM32U0/U5 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Nucleo-U575ZI-Q · R03-005） |
| [r03-stm32-u0-u5-pinout-006.md](./r03-stm32-u0-u5-pinout-006.md) | 引脚映射 | stm32-u0-u5 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | STM32U0/U5 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（STM32U083RCT6 · R03-006） |
| [r03-stm32-u0-u5-pinout-007.md](./r03-stm32-u0-u5-pinout-007.md) | 引脚映射 | stm32-u0-u5 | I2C：I2C 多实例引脚复用与重映射 | STM32U0/U5 引脚映射速查表：I2C 多实例引脚复用与重映射（STM32U545CET6 · R03-007） |
| [r03-stm32-u0-u5-periph-001.md](./r03-stm32-u0-u5-periph-001.md) | 外设/寄存器 | stm32-u0-u5 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | STM32U0/U5 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（STM32U083RCT6 · R03-001） |
| [r03-stm32-u0-u5-periph-002.md](./r03-stm32-u0-u5-periph-002.md) | 外设/寄存器 | stm32-u0-u5 | I2C：I2C 中断使能、标志清除与服务函数 | STM32U0/U5 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（STM32U545CET6 · R03-002） |
| [r03-stm32-u0-u5-periph-003.md](./r03-stm32-u0-u5-periph-003.md) | 外设/寄存器 | stm32-u0-u5 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | STM32U0/U5 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（STM32U575ZIT6 · R03-003） |
| [r03-stm32-u0-u5-periph-004.md](./r03-stm32-u0-u5-periph-004.md) | 外设/寄存器 | stm32-u0-u5 | I2C：I2C 时钟拉伸与超时恢复寄存器 | STM32U0/U5 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（STM32U599J-DK · R03-004） |
| [r03-stm32-u0-u5-periph-005.md](./r03-stm32-u0-u5-periph-005.md) | 外设/寄存器 | stm32-u0-u5 | I2C：I2C 从机地址过滤与双地址配置 | STM32U0/U5 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（Nucleo-U575ZI-Q · R03-005） |
| [r03-stm32-u0-u5-periph-006.md](./r03-stm32-u0-u5-periph-006.md) | 外设/寄存器 | stm32-u0-u5 | SPI：SPI 控制寄存器 CR1/CR2 配置 | STM32U0/U5 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（STM32U083RCT6 · R03-006） |
| [r03-stm32-u0-u5-periph-007.md](./r03-stm32-u0-u5-periph-007.md) | 外设/寄存器 | stm32-u0-u5 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | STM32U0/U5 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STM32U545CET6 · R03-007） |
| [r03-stm32-u0-u5-wiring-001.md](./r03-stm32-u0-u5-wiring-001.md) | 模块接线 | stm32-u0-u5 | SPI：SPI 电平转换与串联电阻接线 | STM32U0/U5 模块接线速查表：SPI 电平转换与串联电阻接线（STM32U083RCT6 · R03-001） |
| [r03-stm32-u0-u5-wiring-002.md](./r03-stm32-u0-u5-wiring-002.md) | 模块接线 | stm32-u0-u5 | SPI：SPI 逻辑分析仪与示波器接线 | STM32U0/U5 模块接线速查表：SPI 逻辑分析仪与示波器接线（STM32U545CET6 · R03-002） |
| [r03-stm32-u0-u5-wiring-003.md](./r03-stm32-u0-u5-wiring-003.md) | 模块接线 | stm32-u0-u5 | SPI：SPI 长线/背板与时钟完整性 | STM32U0/U5 模块接线速查表：SPI 长线/背板与时钟完整性（STM32U575ZIT6 · R03-003） |
| [r03-stm32-u0-u5-wiring-004.md](./r03-stm32-u0-u5-wiring-004.md) | 模块接线 | stm32-u0-u5 | SPI：SPI 移位寄存器/数码管扩展接线 | STM32U0/U5 模块接线速查表：SPI 移位寄存器/数码管扩展接线（STM32U599J-DK · R03-004） |
| [r03-stm32-u0-u5-toolchain-001.md](./r03-stm32-u0-u5-toolchain-001.md) | 工具链命令 | stm32-u0-u5 | UART：UART RS485 方向切换测试命令 | STM32U0/U5 工具链命令速查表：UART RS485 方向切换测试命令（STM32U083RCT6 · R03-001） |
| [r03-stm32-u0-u5-toolchain-002.md](./r03-stm32-u0-u5-toolchain-002.md) | 工具链命令 | stm32-u0-u5 | UART：UART DMA/中断吞吐测试命令 | STM32U0/U5 工具链命令速查表：UART DMA/中断吞吐测试命令（STM32U545CET6 · R03-002） |
| [r03-stm32-u0-u5-toolchain-003.md](./r03-stm32-u0-u5-toolchain-003.md) | 工具链命令 | stm32-u0-u5 | UART：UART 固件烧录与自动下载命令 | STM32U0/U5 工具链命令速查表：UART 固件烧录与自动下载命令（STM32U575ZIT6 · R03-003） |
| [r03-stm32-u0-u5-toolchain-004.md](./r03-stm32-u0-u5-toolchain-004.md) | 工具链命令 | stm32-u0-u5 | UART：UART 线序/电平测量命令 | STM32U0/U5 工具链命令速查表：UART 线序/电平测量命令（STM32U599J-DK · R03-004） |
| [r03-stm32-u0-u5-toolchain-005.md](./r03-stm32-u0-u5-toolchain-005.md) | 工具链命令 | stm32-u0-u5 | UART：UART 协议解析与校验脚本命令 | STM32U0/U5 工具链命令速查表：UART 协议解析与校验脚本命令（Nucleo-U575ZI-Q · R03-005） |
| [r03-stm32-u0-u5-error-001.md](./r03-stm32-u0-u5-error-001.md) | 错误码 | stm32-u0-u5 | CAN：CAN 波特率不匹配与错误被动 | STM32U0/U5 错误码速查表：CAN 波特率不匹配与错误被动（STM32U083RCT6 · R03-001） |
| [r03-stm32-u0-u5-error-002.md](./r03-stm32-u0-u5-error-002.md) | 错误码 | stm32-u0-u5 | CAN：CAN 过滤器/FIFO 溢出丢帧 | STM32U0/U5 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32U545CET6 · R03-002） |
| [r03-stm32-u0-u5-error-003.md](./r03-stm32-u0-u5-error-003.md) | 错误码 | stm32-u0-u5 | CAN：CAN 仲裁丢失与优先级反转 | STM32U0/U5 错误码速查表：CAN 仲裁丢失与优先级反转（STM32U575ZIT6 · R03-003） |
| [r03-stm32-u0-u5-error-004.md](./r03-stm32-u0-u5-error-004.md) | 错误码 | stm32-u0-u5 | CAN：CAN 收发器待机/电平错误 | STM32U0/U5 错误码速查表：CAN 收发器待机/电平错误（STM32U599J-DK · R03-004） |
| [r03-stm32-u0-u5-api-001.md](./r03-stm32-u0-u5-api-001.md) | API 对照 | stm32-u0-u5 | I2C：I2C 中断/回调与异步传输 API | STM32U0/U5 API 对照速查表：I2C 中断/回调与异步传输 API（STM32U083RCT6 · R03-001） |
| [r03-stm32-u0-u5-api-002.md](./r03-stm32-u0-u5-api-002.md) | API 对照 | stm32-u0-u5 | I2C：I2C DMA 传输与超时 API | STM32U0/U5 API 对照速查表：I2C DMA 传输与超时 API（STM32U545CET6 · R03-002） |
| [r03-stm32-u0-u5-api-003.md](./r03-stm32-u0-u5-api-003.md) | API 对照 | stm32-u0-u5 | I2C：I2C 从机模式与回调 API | STM32U0/U5 API 对照速查表：I2C 从机模式与回调 API（STM32U575ZIT6 · R03-003） |
| [r03-stm32-u0-u5-api-004.md](./r03-stm32-u0-u5-api-004.md) | API 对照 | stm32-u0-u5 | I2C：I2C 总线复位/错误恢复 API | STM32U0/U5 API 对照速查表：I2C 总线复位/错误恢复 API（STM32U599J-DK · R03-004） |
| [r03-stm32-u0-u5-api-005.md](./r03-stm32-u0-u5-api-005.md) | API 对照 | stm32-u0-u5 | I2C：I2C 不同 SDK 版本 API 差异 | STM32U0/U5 API 对照速查表：I2C 不同 SDK 版本 API 差异（Nucleo-U575ZI-Q · R03-005） |
| [r03-stm32-u0-u5-porting-001.md](./r03-stm32-u0-u5-porting-001.md) | 移植/验证 | stm32-u0-u5 | SPI：SPI DMA/中断迁移 | STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5——SPI DMA/中断迁移（STM32WB/WL → STM32U0/U5 · R03-001） |
| [r03-stm32-u0-u5-porting-002.md](./r03-stm32-u0-u5-porting-002.md) | 移植/验证 | stm32-u0-u5 | SPI：SPI 多从机/设备模型迁移 | STM32U0/U5 移植/验证速查表：从 STM32L5 迁到 STM32U0/U5——SPI 多从机/设备模型迁移（STM32L5 → STM32U0/U5 · R03-002） |
| [r03-stm32-u0-u5-porting-003.md](./r03-stm32-u0-u5-porting-003.md) | 移植/验证 | stm32-u0-u5 | SPI：SPI Flash/屏驱动迁移 | STM32U0/U5 移植/验证速查表：从 STM32H7 迁到 STM32U0/U5——SPI Flash/屏驱动迁移（STM32H7 → STM32U0/U5 · R03-003） |
| [r03-stm32-wb-wl-pinout-001.md](./r03-stm32-wb-wl-pinout-001.md) | 引脚映射 | stm32-wb-wl | I2C：I2C 多实例引脚复用与重映射 | STM32WB/WL 引脚映射速查表：I2C 多实例引脚复用与重映射（STM32WB55RGV6 · R03-001） |
| [r03-stm32-wb-wl-pinout-002.md](./r03-stm32-wb-wl-pinout-002.md) | 引脚映射 | stm32-wb-wl | I2C：I2C 开漏输出与 5V 电平转换引脚 | STM32WB/WL 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（STM32WB55CGU6 · R03-002） |
| [r03-stm32-wb-wl-pinout-003.md](./r03-stm32-wb-wl-pinout-003.md) | 引脚映射 | stm32-wb-wl | I2C：I2C 时钟拉伸与总线恢复引脚 | STM32WB/WL 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（Nucleo-WB55RG · R03-003） |
| [r03-stm32-wb-wl-pinout-004.md](./r03-stm32-wb-wl-pinout-004.md) | 引脚映射 | stm32-wb-wl | I2C：I2C 地址扫描与冲突排查引脚 | STM32WB/WL 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32WL55JCI6 · R03-004） |
| [r03-stm32-wb-wl-pinout-005.md](./r03-stm32-wb-wl-pinout-005.md) | 引脚映射 | stm32-wb-wl | I2C：I2C 主机/从机引脚角色与地址脚 | STM32WB/WL 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（STM32WL55JCI7 · R03-005） |
| [r03-stm32-wb-wl-pinout-006.md](./r03-stm32-wb-wl-pinout-006.md) | 引脚映射 | stm32-wb-wl | I2C：I2C 总线电容与上拉电阻核算 | STM32WB/WL 引脚映射速查表：I2C 总线电容与上拉电阻核算（STM32WB55RGV6 · R03-006） |
| [r03-stm32-wb-wl-pinout-007.md](./r03-stm32-wb-wl-pinout-007.md) | 引脚映射 | stm32-wb-wl | I2C：I2C 400kHz/1MHz 模式引脚电气 | STM32WB/WL 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（STM32WB55CGU6 · R03-007） |
| [r03-stm32-wb-wl-periph-001.md](./r03-stm32-wb-wl-periph-001.md) | 外设/寄存器 | stm32-wb-wl | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | STM32WB/WL 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STM32WB55RGV6 · R03-001） |
| [r03-stm32-wb-wl-periph-002.md](./r03-stm32-wb-wl-periph-002.md) | 外设/寄存器 | stm32-wb-wl | SPI：SPI 波特率预分频与时钟模式 | STM32WB/WL 外设/寄存器速查表：SPI 波特率预分频与时钟模式（STM32WB55CGU6 · R03-002） |
| [r03-stm32-wb-wl-periph-003.md](./r03-stm32-wb-wl-periph-003.md) | 外设/寄存器 | stm32-wb-wl | SPI：SPI 数据寄存器与 8/16 位帧 | STM32WB/WL 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（Nucleo-WB55RG · R03-003） |
| [r03-stm32-wb-wl-periph-004.md](./r03-stm32-wb-wl-periph-004.md) | 外设/寄存器 | stm32-wb-wl | SPI：SPI DMA 发送/接收与中断标志 | STM32WB/WL 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32WL55JCI6 · R03-004） |
| [r03-stm32-wb-wl-periph-005.md](./r03-stm32-wb-wl-periph-005.md) | 外设/寄存器 | stm32-wb-wl | SPI：SPI 片选软件/硬件管理与 MODF | STM32WB/WL 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（STM32WL55JCI7 · R03-005） |
| [r03-stm32-wb-wl-periph-006.md](./r03-stm32-wb-wl-periph-006.md) | 外设/寄存器 | stm32-wb-wl | SPI：SPI CRC/校验与错误标志寄存器 | STM32WB/WL 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（STM32WB55RGV6 · R03-006） |
| [r03-stm32-wb-wl-periph-007.md](./r03-stm32-wb-wl-periph-007.md) | 外设/寄存器 | stm32-wb-wl | SPI：SPI 四线 QSPI 控制与地址模式 | STM32WB/WL 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（STM32WB55CGU6 · R03-007） |
| [r03-stm32-wb-wl-wiring-001.md](./r03-stm32-wb-wl-wiring-001.md) | 模块接线 | stm32-wb-wl | UART：UART GPS/蓝牙模块接线 | STM32WB/WL 模块接线速查表：UART GPS/蓝牙模块接线（STM32WB55RGV6 · R03-001） |
| [r03-stm32-wb-wl-wiring-002.md](./r03-stm32-wb-wl-wiring-002.md) | 模块接线 | stm32-wb-wl | UART：UART RS232 电平转换接线 | STM32WB/WL 模块接线速查表：UART RS232 电平转换接线（STM32WB55CGU6 · R03-002） |
| [r03-stm32-wb-wl-wiring-003.md](./r03-stm32-wb-wl-wiring-003.md) | 模块接线 | stm32-wb-wl | UART：UART RS485 半双工接线与终端 | STM32WB/WL 模块接线速查表：UART RS485 半双工接线与终端（Nucleo-WB55RG · R03-003） |
| [r03-stm32-wb-wl-wiring-004.md](./r03-stm32-wb-wl-wiring-004.md) | 模块接线 | stm32-wb-wl | UART：UART 自动下载/一键烧录接线 | STM32WB/WL 模块接线速查表：UART 自动下载/一键烧录接线（STM32WL55JCI6 · R03-004） |
| [r03-stm32-wb-wl-toolchain-001.md](./r03-stm32-wb-wl-toolchain-001.md) | 工具链命令 | stm32-wb-wl | CAN：CAN 报文收发 candump/cansend 命令 | STM32WB/WL 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32WB55RGV6 · R03-001） |
| [r03-stm32-wb-wl-toolchain-002.md](./r03-stm32-wb-wl-toolchain-002.md) | 工具链命令 | stm32-wb-wl | CAN：CAN 错误计数与状态查询命令 | STM32WB/WL 工具链命令速查表：CAN 错误计数与状态查询命令（STM32WB55CGU6 · R03-002） |
| [r03-stm32-wb-wl-toolchain-003.md](./r03-stm32-wb-wl-toolchain-003.md) | 工具链命令 | stm32-wb-wl | CAN：CAN 2.0B 配置与 mtu 设置命令 | STM32WB/WL 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（Nucleo-WB55RG · R03-003） |
| [r03-stm32-wb-wl-toolchain-004.md](./r03-stm32-wb-wl-toolchain-004.md) | 工具链命令 | stm32-wb-wl | CAN：CAN 位定时/采样点计算命令 | STM32WB/WL 工具链命令速查表：CAN 位定时/采样点计算命令（STM32WL55JCI6 · R03-004） |
| [r03-stm32-wb-wl-toolchain-005.md](./r03-stm32-wb-wl-toolchain-005.md) | 工具链命令 | stm32-wb-wl | CAN：CAN 终端电阻测量与拓扑检查 | STM32WB/WL 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32WL55JCI7 · R03-005） |
| [r03-stm32-wb-wl-toolchain-006.md](./r03-stm32-wb-wl-toolchain-006.md) | 工具链命令 | stm32-wb-wl | CAN：CAN 日志回放与总线负载测试 | STM32WB/WL 工具链命令速查表：CAN 日志回放与总线负载测试（STM32WB55RGV6 · R03-006） |
| [r03-stm32-wb-wl-error-001.md](./r03-stm32-wb-wl-error-001.md) | 错误码 | stm32-wb-wl | I2C：I2C 仲裁丢失与多主冲突 | STM32WB/WL 错误码速查表：I2C 仲裁丢失与多主冲突（STM32WB55RGV6 · R03-001） |
| [r03-stm32-wb-wl-error-002.md](./r03-stm32-wb-wl-error-002.md) | 错误码 | stm32-wb-wl | I2C：I2C 总线忙/SCL 被拉低超时 | STM32WB/WL 错误码速查表：I2C 总线忙/SCL 被拉低超时（STM32WB55CGU6 · R03-002） |
| [r03-stm32-wb-wl-error-003.md](./r03-stm32-wb-wl-error-003.md) | 错误码 | stm32-wb-wl | I2C：I2C 时钟拉伸超时与恢复失败 | STM32WB/WL 错误码速查表：I2C 时钟拉伸超时与恢复失败（Nucleo-WB55RG · R03-003） |
| [r03-stm32-wb-wl-error-004.md](./r03-stm32-wb-wl-error-004.md) | 错误码 | stm32-wb-wl | I2C：I2C FIFO 溢出/接收丢失 | STM32WB/WL 错误码速查表：I2C FIFO 溢出/接收丢失（STM32WL55JCI6 · R03-004） |
| [r03-stm32-wb-wl-api-001.md](./r03-stm32-wb-wl-api-001.md) | API 对照 | stm32-wb-wl | SPI：SPI 阻塞发送/接收/全双工 API | STM32WB/WL API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32WB55RGV6 · R03-001） |
| [r03-stm32-wb-wl-api-002.md](./r03-stm32-wb-wl-api-002.md) | API 对照 | stm32-wb-wl | SPI：SPI DMA/中断传输 API | STM32WB/WL API 对照速查表：SPI DMA/中断传输 API（STM32WB55CGU6 · R03-002） |
| [r03-stm32-wb-wl-api-003.md](./r03-stm32-wb-wl-api-003.md) | API 对照 | stm32-wb-wl | SPI：SPI 多从机设备添加/片选 API | STM32WB/WL API 对照速查表：SPI 多从机设备添加/片选 API（Nucleo-WB55RG · R03-003） |
| [r03-stm32-wb-wl-api-004.md](./r03-stm32-wb-wl-api-004.md) | API 对照 | stm32-wb-wl | SPI：SPI 传输超时/错误处理 API | STM32WB/WL API 对照速查表：SPI 传输超时/错误处理 API（STM32WL55JCI6 · R03-004） |
| [r03-stm32-wb-wl-porting-001.md](./r03-stm32-wb-wl-porting-001.md) | 移植/验证 | stm32-wb-wl | UART：UART 引脚/流控迁移 | STM32WB/WL 移植/验证速查表：从 STM32F3 迁到 STM32WB/WL——UART 引脚/流控迁移（STM32F3 → STM32WB/WL · R03-001） |
| [r03-stm32-wb-wl-porting-002.md](./r03-stm32-wb-wl-porting-002.md) | 移植/验证 | stm32-wb-wl | UART：UART 中断/DMA/IDLE 迁移 | STM32WB/WL 移植/验证速查表：从 STM32MP1 迁到 STM32WB/WL——UART 中断/DMA/IDLE 迁移（STM32MP1 → STM32WB/WL · R03-002） |
| [r03-stm32-wb-wl-porting-003.md](./r03-stm32-wb-wl-porting-003.md) | 移植/验证 | stm32-wb-wl | UART：UART RS485 方向控制迁移 | STM32WB/WL 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32WB/WL——UART RS485 方向控制迁移（STM32L4/L4+ → STM32WB/WL · R03-003） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 700 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 18 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 132 |
| PWM/定时输出 | 144 |
| 电源/低功耗 | 156 |
| 电机/执行器 | 134 |
| 电池/充电管理 | 134 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| stm32-f0 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f1 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 6、API 对照 7、移植/验证 4 |
| stm32-f2 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-f3 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f4 | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 8、移植/验证 5 |
| stm32-f7 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-g0 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |
| stm32-g4 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 7、API 对照 6、移植/验证 4 |
| stm32-h5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-h7 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 6、工具链命令 8、错误码 7、API 对照 7、移植/验证 5 |
| stm32-l0 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-l1 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-l4 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-l5 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-u0-u5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-wb-wl | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 6、错误码 4、API 对照 4、移植/验证 3 |
| stm32-mp1 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 4、错误码 3、API 对照 3、移植/验证 2 |
| stm32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 4、工具链命令 4、错误码 4、API 对照 4、移植/验证 2 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-stm32-cross-pinout-001.md](./r04-stm32-cross-pinout-001.md) | 引脚映射 | stm32-cross | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（STM32F1 ↔ STM32F4 · R04-001） |
| [r04-stm32-cross-pinout-002.md](./r04-stm32-cross-pinout-002.md) | 引脚映射 | stm32-cross | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（STM32F1 ↔ STM32G4 · R04-002） |
| [r04-stm32-cross-pinout-003.md](./r04-stm32-cross-pinout-003.md) | 引脚映射 | stm32-cross | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（STM32F1 ↔ STM32H7 · R04-003） |
| [r04-stm32-cross-pinout-004.md](./r04-stm32-cross-pinout-004.md) | 引脚映射 | stm32-cross | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（STM32F1 ↔ STM32L4/L4+ · R04-004） |
| [r04-stm32-cross-pinout-005.md](./r04-stm32-cross-pinout-005.md) | 引脚映射 | stm32-cross | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | STM32 跨系列｜STM32F1 ↔ STM32G0 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（STM32F1 ↔ STM32G0 · R04-005） |
| [r04-stm32-cross-pinout-006.md](./r04-stm32-cross-pinout-006.md) | 引脚映射 | stm32-cross | PWM/定时输出：PWM 调光与限流（引脚与电气） | STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：PWM 调光与限流（引脚与电气）（STM32F4 ↔ STM32G4 · R04-006） |
| [r04-stm32-cross-periph-001.md](./r04-stm32-cross-periph-001.md) | 外设/寄存器 | stm32-cross | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（STM32F1 ↔ STM32H7 · R04-001） |
| [r04-stm32-cross-periph-002.md](./r04-stm32-cross-periph-002.md) | 外设/寄存器 | stm32-cross | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（STM32F1 ↔ STM32L4/L4+ · R04-002） |
| [r04-stm32-cross-periph-003.md](./r04-stm32-cross-periph-003.md) | 外设/寄存器 | stm32-cross | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（STM32F1 ↔ STM32G0 · R04-003） |
| [r04-stm32-cross-periph-004.md](./r04-stm32-cross-periph-004.md) | 外设/寄存器 | stm32-cross | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STM32F4 ↔ STM32G4 · R04-004） |
| [r04-stm32-cross-periph-005.md](./r04-stm32-cross-periph-005.md) | 外设/寄存器 | stm32-cross | PWM/定时输出：PWM 调光与限流（寄存器与配置） | STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（STM32F4 ↔ STM32H7 · R04-005） |
| [r04-stm32-cross-periph-006.md](./r04-stm32-cross-periph-006.md) | 外设/寄存器 | stm32-cross | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F4 ↔ STM32L4/L4+ · R04-006） |
| [r04-stm32-cross-wiring-001.md](./r04-stm32-cross-wiring-001.md) | 模块接线 | stm32-cross | 电源/低功耗：主电源输入与稳压（接线与保护） | STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：主电源输入与稳压（接线与保护）（STM32F1 ↔ STM32G0 · R04-001） |
| [r04-stm32-cross-wiring-002.md](./r04-stm32-cross-wiring-002.md) | 模块接线 | stm32-cross | 电源/低功耗：电源去耦与地回流（接线与保护） | STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：电源去耦与地回流（接线与保护）（STM32F4 ↔ STM32G4 · R04-002） |
| [r04-stm32-cross-wiring-003.md](./r04-stm32-cross-wiring-003.md) | 模块接线 | stm32-cross | 电源/低功耗：复位与上电时序（接线与保护） | STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：复位与上电时序（接线与保护）（STM32F4 ↔ STM32H7 · R04-003） |
| [r04-stm32-cross-wiring-004.md](./r04-stm32-cross-wiring-004.md) | 模块接线 | stm32-cross | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（STM32F4 ↔ STM32L4/L4+ · R04-004） |
| [r04-stm32-cross-toolchain-001.md](./r04-stm32-cross-toolchain-001.md) | 工具链命令 | stm32-cross | 电池/充电管理：充电芯片使能与状态（命令与验证） | STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：充电芯片使能与状态（命令与验证）（STM32F4 ↔ STM32H7 · R04-001） |
| [r04-stm32-cross-toolchain-002.md](./r04-stm32-cross-toolchain-002.md) | 工具链命令 | stm32-cross | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（STM32F4 ↔ STM32L4/L4+ · R04-002） |
| [r04-stm32-cross-toolchain-003.md](./r04-stm32-cross-toolchain-003.md) | 工具链命令 | stm32-cross | 电池/充电管理：NTC 温度采样（命令与验证） | STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：NTC 温度采样（命令与验证）（STM32F4 ↔ STM32G0 · R04-003） |
| [r04-stm32-cross-toolchain-004.md](./r04-stm32-cross-toolchain-004.md) | 工具链命令 | stm32-cross | 电池/充电管理：欠压与过流保护（命令与验证） | STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：欠压与过流保护（命令与验证）（STM32G4 ↔ STM32H7 · R04-004） |
| [r04-stm32-cross-error-001.md](./r04-stm32-cross-error-001.md) | 错误码 | stm32-cross | 电池/充电管理：低功耗续航与休眠（定位与恢复） | STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：低功耗续航与休眠（定位与恢复）（STM32F4 ↔ STM32G0 · R04-001） |
| [r04-stm32-cross-error-002.md](./r04-stm32-cross-error-002.md) | 错误码 | stm32-cross | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32G4 ↔ STM32H7 · R04-002） |
| [r04-stm32-cross-error-003.md](./r04-stm32-cross-error-003.md) | 错误码 | stm32-cross | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：ADC 参考电压与去耦（定位与恢复）（STM32G4 ↔ STM32L4/L4+ · R04-003） |
| [r04-stm32-cross-error-004.md](./r04-stm32-cross-error-004.md) | 错误码 | stm32-cross | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STM32G4 ↔ STM32G0 · R04-004） |
| [r04-stm32-cross-api-001.md](./r04-stm32-cross-api-001.md) | API 对照 | stm32-cross | 电池/充电管理：电池保护板与均衡（API 与寄存器） | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：电池保护板与均衡（API 与寄存器）（STM32G4 ↔ STM32L4/L4+ · R04-001） |
| [r04-stm32-cross-api-002.md](./r04-stm32-cross-api-002.md) | API 对照 | stm32-cross | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（STM32G4 ↔ STM32G0 · R04-002） |
| [r04-stm32-cross-api-003.md](./r04-stm32-cross-api-003.md) | API 对照 | stm32-cross | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32H7 ↔ STM32L4/L4+ · R04-003） |
| [r04-stm32-cross-api-004.md](./r04-stm32-cross-api-004.md) | API 对照 | stm32-cross | ADC/模拟采样：ADC 通道分配与输入引脚（API 与寄存器） | STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（STM32H7 ↔ STM32G0 · R04-004） |
| [r04-stm32-cross-porting-001.md](./r04-stm32-cross-porting-001.md) | 移植/验证 | stm32-cross | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——ADC 分压采样与量程换算（迁移与回归）（STM32H7 ↔ STM32L4/L4+ · R04-001） |
| [r04-stm32-cross-porting-002.md](./r04-stm32-cross-porting-002.md) | 移植/验证 | stm32-cross | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——ADC 多通道扫描与 DMA（迁移与回归）（STM32H7 ↔ STM32G0 · R04-002） |
| [r04-stm32-f0-pinout-001.md](./r04-stm32-f0-pinout-001.md) | 引脚映射 | stm32-f0 | 电池/充电管理：低功耗续航与休眠（引脚与电气） | STM32F0 引脚映射速查表：低功耗续航与休眠（引脚与电气）（STM32F030F4P6 · R04-001） |
| [r04-stm32-f0-pinout-002.md](./r04-stm32-f0-pinout-002.md) | 引脚映射 | stm32-f0 | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | STM32F0 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（STM32F030C8T6 · R04-002） |
| [r04-stm32-f0-pinout-003.md](./r04-stm32-f0-pinout-003.md) | 引脚映射 | stm32-f0 | ADC/模拟采样：ADC 参考电压与去耦（引脚与电气） | STM32F0 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（STM32F072CBT6 · R04-003） |
| [r04-stm32-f0-pinout-004.md](./r04-stm32-f0-pinout-004.md) | 引脚映射 | stm32-f0 | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | STM32F0 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（Nucleo-F030R8 · R04-004） |
| [r04-stm32-f0-pinout-005.md](./r04-stm32-f0-pinout-005.md) | 引脚映射 | stm32-f0 | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | STM32F0 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（STM32F070F6P6 · R04-005） |
| [r04-stm32-f0-pinout-006.md](./r04-stm32-f0-pinout-006.md) | 引脚映射 | stm32-f0 | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | STM32F0 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（STM32F030F4P6 · R04-006） |
| [r04-stm32-f0-pinout-007.md](./r04-stm32-f0-pinout-007.md) | 引脚映射 | stm32-f0 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | STM32F0 引脚映射速查表：ADC 校准与线性化（引脚与电气）（STM32F030C8T6 · R04-007） |
| [r04-stm32-f0-periph-001.md](./r04-stm32-f0-periph-001.md) | 外设/寄存器 | stm32-f0 | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | STM32F0 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（STM32F030F4P6 · R04-001） |
| [r04-stm32-f0-periph-002.md](./r04-stm32-f0-periph-002.md) | 外设/寄存器 | stm32-f0 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | STM32F0 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（STM32F030C8T6 · R04-002） |
| [r04-stm32-f0-periph-003.md](./r04-stm32-f0-periph-003.md) | 外设/寄存器 | stm32-f0 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | STM32F0 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STM32F072CBT6 · R04-003） |
| [r04-stm32-f0-periph-004.md](./r04-stm32-f0-periph-004.md) | 外设/寄存器 | stm32-f0 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | STM32F0 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（Nucleo-F030R8 · R04-004） |
| [r04-stm32-f0-periph-005.md](./r04-stm32-f0-periph-005.md) | 外设/寄存器 | stm32-f0 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | STM32F0 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F070F6P6 · R04-005） |
| [r04-stm32-f0-periph-006.md](./r04-stm32-f0-periph-006.md) | 外设/寄存器 | stm32-f0 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | STM32F0 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（STM32F030F4P6 · R04-006） |
| [r04-stm32-f0-periph-007.md](./r04-stm32-f0-periph-007.md) | 外设/寄存器 | stm32-f0 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | STM32F0 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32F030C8T6 · R04-007） |
| [r04-stm32-f0-wiring-001.md](./r04-stm32-f0-wiring-001.md) | 模块接线 | stm32-f0 | PWM/定时输出：PWM 频率与占空比计算（接线与保护） | STM32F0 模块接线速查表：PWM 频率与占空比计算（接线与保护）（STM32F030F4P6 · R04-001） |
| [r04-stm32-f0-wiring-002.md](./r04-stm32-f0-wiring-002.md) | 模块接线 | stm32-f0 | PWM/定时输出：PWM 互补输出与死区（接线与保护） | STM32F0 模块接线速查表：PWM 互补输出与死区（接线与保护）（STM32F030C8T6 · R04-002） |
| [r04-stm32-f0-wiring-003.md](./r04-stm32-f0-wiring-003.md) | 模块接线 | stm32-f0 | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | STM32F0 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（STM32F072CBT6 · R04-003） |
| [r04-stm32-f0-wiring-004.md](./r04-stm32-f0-wiring-004.md) | 模块接线 | stm32-f0 | PWM/定时输出：PWM 调光与限流（接线与保护） | STM32F0 模块接线速查表：PWM 调光与限流（接线与保护）（Nucleo-F030R8 · R04-004） |
| [r04-stm32-f0-toolchain-001.md](./r04-stm32-f0-toolchain-001.md) | 工具链命令 | stm32-f0 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | STM32F0 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（STM32F030F4P6 · R04-001） |
| [r04-stm32-f0-toolchain-002.md](./r04-stm32-f0-toolchain-002.md) | 工具链命令 | stm32-f0 | 电源/低功耗：低功耗模式与唤醒（命令与验证） | STM32F0 工具链命令速查表：低功耗模式与唤醒（命令与验证）（STM32F030C8T6 · R04-002） |
| [r04-stm32-f0-toolchain-003.md](./r04-stm32-f0-toolchain-003.md) | 工具链命令 | stm32-f0 | 电源/低功耗：核心电压与电源域（命令与验证） | STM32F0 工具链命令速查表：核心电压与电源域（命令与验证）（STM32F072CBT6 · R04-003） |
| [r04-stm32-f0-toolchain-004.md](./r04-stm32-f0-toolchain-004.md) | 工具链命令 | stm32-f0 | 电源/低功耗：电流采样与功耗测量（命令与验证） | STM32F0 工具链命令速查表：电流采样与功耗测量（命令与验证）（Nucleo-F030R8 · R04-004） |
| [r04-stm32-f0-toolchain-005.md](./r04-stm32-f0-toolchain-005.md) | 工具链命令 | stm32-f0 | 电源/低功耗：保险丝与反接保护（命令与验证） | STM32F0 工具链命令速查表：保险丝与反接保护（命令与验证）（STM32F070F6P6 · R04-005） |
| [r04-stm32-f0-error-001.md](./r04-stm32-f0-error-001.md) | 错误码 | stm32-f0 | 电源/低功耗：复位与上电时序（定位与恢复） | STM32F0 错误码速查表：复位与上电时序（定位与恢复）（STM32F030F4P6 · R04-001） |
| [r04-stm32-f0-error-002.md](./r04-stm32-f0-error-002.md) | 错误码 | stm32-f0 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | STM32F0 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（STM32F030C8T6 · R04-002） |
| [r04-stm32-f0-error-003.md](./r04-stm32-f0-error-003.md) | 错误码 | stm32-f0 | 电源/低功耗：低功耗模式与唤醒（定位与恢复） | STM32F0 错误码速查表：低功耗模式与唤醒（定位与恢复）（STM32F072CBT6 · R04-003） |
| [r04-stm32-f0-error-004.md](./r04-stm32-f0-error-004.md) | 错误码 | stm32-f0 | 电源/低功耗：核心电压与电源域（定位与恢复） | STM32F0 错误码速查表：核心电压与电源域（定位与恢复）（Nucleo-F030R8 · R04-004） |
| [r04-stm32-f0-error-005.md](./r04-stm32-f0-error-005.md) | 错误码 | stm32-f0 | 电源/低功耗：电流采样与功耗测量（定位与恢复） | STM32F0 错误码速查表：电流采样与功耗测量（定位与恢复）（STM32F070F6P6 · R04-005） |
| [r04-stm32-f0-api-001.md](./r04-stm32-f0-api-001.md) | API 对照 | stm32-f0 | PWM/定时输出：PWM 频率与占空比计算（API 与寄存器） | STM32F0 API 对照速查表：PWM 频率与占空比计算（API 与寄存器）（STM32F030F4P6 · R04-001） |
| [r04-stm32-f0-api-002.md](./r04-stm32-f0-api-002.md) | API 对照 | stm32-f0 | PWM/定时输出：PWM 互补输出与死区（API 与寄存器） | STM32F0 API 对照速查表：PWM 互补输出与死区（API 与寄存器）（STM32F030C8T6 · R04-002） |
| [r04-stm32-f0-api-003.md](./r04-stm32-f0-api-003.md) | API 对照 | stm32-f0 | PWM/定时输出：PWM 舵机 50Hz 控制（API 与寄存器） | STM32F0 API 对照速查表：PWM 舵机 50Hz 控制（API 与寄存器）（STM32F072CBT6 · R04-003） |
| [r04-stm32-f0-api-004.md](./r04-stm32-f0-api-004.md) | API 对照 | stm32-f0 | PWM/定时输出：PWM 调光与限流（API 与寄存器） | STM32F0 API 对照速查表：PWM 调光与限流（API 与寄存器）（Nucleo-F030R8 · R04-004） |
| [r04-stm32-f0-porting-001.md](./r04-stm32-f0-porting-001.md) | 移植/验证 | stm32-f0 | 电池/充电管理：电池保护板与均衡（迁移与回归） | STM32F0 移植/验证速查表：从 STM32G0 迁到 STM32F0——电池保护板与均衡（迁移与回归）（STM32G0 → STM32F0 · R04-001） |
| [r04-stm32-f0-porting-002.md](./r04-stm32-f0-porting-002.md) | 移植/验证 | stm32-f0 | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | STM32F0 移植/验证速查表：从 STM32F2 迁到 STM32F0——电源路径与 USB 电池切换（迁移与回归）（STM32F2 → STM32F0 · R04-002） |
| [r04-stm32-f0-porting-003.md](./r04-stm32-f0-porting-003.md) | 移植/验证 | stm32-f0 | 电池/充电管理：低功耗续航与休眠（迁移与回归） | STM32F0 移植/验证速查表：从 STM32WB/WL 迁到 STM32F0——低功耗续航与休眠（迁移与回归）（STM32WB/WL → STM32F0 · R04-003） |
| [r04-stm32-f1-pinout-001.md](./r04-stm32-f1-pinout-001.md) | 引脚映射 | stm32-f1 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | STM32F1 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（STM32F103C8T6 · R04-001） |
| [r04-stm32-f1-pinout-002.md](./r04-stm32-f1-pinout-002.md) | 引脚映射 | stm32-f1 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | STM32F1 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（STM32F103RBT6 · R04-002） |
| [r04-stm32-f1-pinout-003.md](./r04-stm32-f1-pinout-003.md) | 引脚映射 | stm32-f1 | 电源/低功耗：主电源输入与稳压（引脚与电气） | STM32F1 引脚映射速查表：主电源输入与稳压（引脚与电气）（STM32F103ZET6 · R04-003） |
| [r04-stm32-f1-pinout-004.md](./r04-stm32-f1-pinout-004.md) | 引脚映射 | stm32-f1 | 电源/低功耗：电源去耦与地回流（引脚与电气） | STM32F1 引脚映射速查表：电源去耦与地回流（引脚与电气）（Blue Pill F103C8T6 · R04-004） |
| [r04-stm32-f1-pinout-005.md](./r04-stm32-f1-pinout-005.md) | 引脚映射 | stm32-f1 | 电源/低功耗：复位与上电时序（引脚与电气） | STM32F1 引脚映射速查表：复位与上电时序（引脚与电气）（Nucleo-F103RB · R04-005） |
| [r04-stm32-f1-pinout-006.md](./r04-stm32-f1-pinout-006.md) | 引脚映射 | stm32-f1 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | STM32F1 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（STM32F103C8T6 · R04-006） |
| [r04-stm32-f1-pinout-007.md](./r04-stm32-f1-pinout-007.md) | 引脚映射 | stm32-f1 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | STM32F1 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（STM32F103RBT6 · R04-007） |
| [r04-stm32-f1-pinout-008.md](./r04-stm32-f1-pinout-008.md) | 引脚映射 | stm32-f1 | 电源/低功耗：核心电压与电源域（引脚与电气） | STM32F1 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32F103ZET6 · R04-008） |
| [r04-stm32-f1-pinout-009.md](./r04-stm32-f1-pinout-009.md) | 引脚映射 | stm32-f1 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | STM32F1 引脚映射速查表：电流采样与功耗测量（引脚与电气）（Blue Pill F103C8T6 · R04-009） |
| [r04-stm32-f1-pinout-010.md](./r04-stm32-f1-pinout-010.md) | 引脚映射 | stm32-f1 | 电源/低功耗：保险丝与反接保护（引脚与电气） | STM32F1 引脚映射速查表：保险丝与反接保护（引脚与电气）（Nucleo-F103RB · R04-010） |
| [r04-stm32-f1-periph-001.md](./r04-stm32-f1-periph-001.md) | 外设/寄存器 | stm32-f1 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | STM32F1 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F103C8T6 · R04-001） |
| [r04-stm32-f1-periph-002.md](./r04-stm32-f1-periph-002.md) | 外设/寄存器 | stm32-f1 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | STM32F1 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（STM32F103RBT6 · R04-002） |
| [r04-stm32-f1-periph-003.md](./r04-stm32-f1-periph-003.md) | 外设/寄存器 | stm32-f1 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | STM32F1 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32F103ZET6 · R04-003） |
| [r04-stm32-f1-periph-004.md](./r04-stm32-f1-periph-004.md) | 外设/寄存器 | stm32-f1 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | STM32F1 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（Blue Pill F103C8T6 · R04-004） |
| [r04-stm32-f1-periph-005.md](./r04-stm32-f1-periph-005.md) | 外设/寄存器 | stm32-f1 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | STM32F1 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（Nucleo-F103RB · R04-005） |
| [r04-stm32-f1-periph-006.md](./r04-stm32-f1-periph-006.md) | 外设/寄存器 | stm32-f1 | 电源/低功耗：复位与上电时序（寄存器与配置） | STM32F1 外设/寄存器速查表：复位与上电时序（寄存器与配置）（STM32F103C8T6 · R04-006） |
| [r04-stm32-f1-periph-007.md](./r04-stm32-f1-periph-007.md) | 外设/寄存器 | stm32-f1 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | STM32F1 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（STM32F103RBT6 · R04-007） |
| [r04-stm32-f1-periph-008.md](./r04-stm32-f1-periph-008.md) | 外设/寄存器 | stm32-f1 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | STM32F1 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（STM32F103ZET6 · R04-008） |
| [r04-stm32-f1-periph-009.md](./r04-stm32-f1-periph-009.md) | 外设/寄存器 | stm32-f1 | 电源/低功耗：核心电压与电源域（寄存器与配置） | STM32F1 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（Blue Pill F103C8T6 · R04-009） |
| [r04-stm32-f1-periph-010.md](./r04-stm32-f1-periph-010.md) | 外设/寄存器 | stm32-f1 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | STM32F1 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（Nucleo-F103RB · R04-010） |
| [r04-stm32-f1-wiring-001.md](./r04-stm32-f1-wiring-001.md) | 模块接线 | stm32-f1 | 电源/低功耗：电流采样与功耗测量（接线与保护） | STM32F1 模块接线速查表：电流采样与功耗测量（接线与保护）（STM32F103C8T6 · R04-001） |
| [r04-stm32-f1-wiring-002.md](./r04-stm32-f1-wiring-002.md) | 模块接线 | stm32-f1 | 电源/低功耗：保险丝与反接保护（接线与保护） | STM32F1 模块接线速查表：保险丝与反接保护（接线与保护）（STM32F103RBT6 · R04-002） |
| [r04-stm32-f1-wiring-003.md](./r04-stm32-f1-wiring-003.md) | 模块接线 | stm32-f1 | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | STM32F1 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（STM32F103ZET6 · R04-003） |
| [r04-stm32-f1-wiring-004.md](./r04-stm32-f1-wiring-004.md) | 模块接线 | stm32-f1 | 电机/执行器：H 桥互补 PWM 与死区（接线与保护） | STM32F1 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（Blue Pill F103C8T6 · R04-004） |
| [r04-stm32-f1-wiring-005.md](./r04-stm32-f1-wiring-005.md) | 模块接线 | stm32-f1 | 电机/执行器：步进电机脉冲与方向（接线与保护） | STM32F1 模块接线速查表：步进电机脉冲与方向（接线与保护）（Nucleo-F103RB · R04-005） |
| [r04-stm32-f1-wiring-006.md](./r04-stm32-f1-wiring-006.md) | 模块接线 | stm32-f1 | 电机/执行器：编码器 A/B 相输入（接线与保护） | STM32F1 模块接线速查表：编码器 A/B 相输入（接线与保护）（STM32F103C8T6 · R04-006） |
| [r04-stm32-f1-toolchain-001.md](./r04-stm32-f1-toolchain-001.md) | 工具链命令 | stm32-f1 | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | STM32F1 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（STM32F103C8T6 · R04-001） |
| [r04-stm32-f1-toolchain-002.md](./r04-stm32-f1-toolchain-002.md) | 工具链命令 | stm32-f1 | PWM/定时输出：PWM 调光与限流（命令与验证） | STM32F1 工具链命令速查表：PWM 调光与限流（命令与验证）（STM32F103RBT6 · R04-002） |
| [r04-stm32-f1-toolchain-003.md](./r04-stm32-f1-toolchain-003.md) | 工具链命令 | stm32-f1 | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | STM32F1 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（STM32F103ZET6 · R04-003） |
| [r04-stm32-f1-toolchain-004.md](./r04-stm32-f1-toolchain-004.md) | 工具链命令 | stm32-f1 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | STM32F1 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（Blue Pill F103C8T6 · R04-004） |
| [r04-stm32-f1-toolchain-005.md](./r04-stm32-f1-toolchain-005.md) | 工具链命令 | stm32-f1 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | STM32F1 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（Nucleo-F103RB · R04-005） |
| [r04-stm32-f1-toolchain-006.md](./r04-stm32-f1-toolchain-006.md) | 工具链命令 | stm32-f1 | 电源/低功耗：主电源输入与稳压（命令与验证） | STM32F1 工具链命令速查表：主电源输入与稳压（命令与验证）（STM32F103C8T6 · R04-006） |
| [r04-stm32-f1-toolchain-007.md](./r04-stm32-f1-toolchain-007.md) | 工具链命令 | stm32-f1 | 电源/低功耗：电源去耦与地回流（命令与验证） | STM32F1 工具链命令速查表：电源去耦与地回流（命令与验证）（STM32F103RBT6 · R04-007） |
| [r04-stm32-f1-error-001.md](./r04-stm32-f1-error-001.md) | 错误码 | stm32-f1 | 电池/充电管理：电池电压采样与分压（定位与恢复） | STM32F1 错误码速查表：电池电压采样与分压（定位与恢复）（STM32F103C8T6 · R04-001） |
| [r04-stm32-f1-error-002.md](./r04-stm32-f1-error-002.md) | 错误码 | stm32-f1 | 电池/充电管理：充电芯片使能与状态（定位与恢复） | STM32F1 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32F103RBT6 · R04-002） |
| [r04-stm32-f1-error-003.md](./r04-stm32-f1-error-003.md) | 错误码 | stm32-f1 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | STM32F1 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32F103ZET6 · R04-003） |
| [r04-stm32-f1-error-004.md](./r04-stm32-f1-error-004.md) | 错误码 | stm32-f1 | 电池/充电管理：NTC 温度采样（定位与恢复） | STM32F1 错误码速查表：NTC 温度采样（定位与恢复）（Blue Pill F103C8T6 · R04-004） |
| [r04-stm32-f1-error-005.md](./r04-stm32-f1-error-005.md) | 错误码 | stm32-f1 | 电池/充电管理：欠压与过流保护（定位与恢复） | STM32F1 错误码速查表：欠压与过流保护（定位与恢复）（Nucleo-F103RB · R04-005） |
| [r04-stm32-f1-error-006.md](./r04-stm32-f1-error-006.md) | 错误码 | stm32-f1 | 电池/充电管理：电池保护板与均衡（定位与恢复） | STM32F1 错误码速查表：电池保护板与均衡（定位与恢复）（STM32F103C8T6 · R04-006） |
| [r04-stm32-f1-api-001.md](./r04-stm32-f1-api-001.md) | API 对照 | stm32-f1 | 电池/充电管理：电池电压采样与分压（API 与寄存器） | STM32F1 API 对照速查表：电池电压采样与分压（API 与寄存器）（STM32F103C8T6 · R04-001） |
| [r04-stm32-f1-api-002.md](./r04-stm32-f1-api-002.md) | API 对照 | stm32-f1 | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | STM32F1 API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F103RBT6 · R04-002） |
| [r04-stm32-f1-api-003.md](./r04-stm32-f1-api-003.md) | API 对照 | stm32-f1 | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | STM32F1 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F103ZET6 · R04-003） |
| [r04-stm32-f1-api-004.md](./r04-stm32-f1-api-004.md) | API 对照 | stm32-f1 | 电池/充电管理：NTC 温度采样（API 与寄存器） | STM32F1 API 对照速查表：NTC 温度采样（API 与寄存器）（Blue Pill F103C8T6 · R04-004） |
| [r04-stm32-f1-api-005.md](./r04-stm32-f1-api-005.md) | API 对照 | stm32-f1 | 电池/充电管理：欠压与过流保护（API 与寄存器） | STM32F1 API 对照速查表：欠压与过流保护（API 与寄存器）（Nucleo-F103RB · R04-005） |
| [r04-stm32-f1-api-006.md](./r04-stm32-f1-api-006.md) | API 对照 | stm32-f1 | 电池/充电管理：电池保护板与均衡（API 与寄存器） | STM32F1 API 对照速查表：电池保护板与均衡（API 与寄存器）（STM32F103C8T6 · R04-006） |
| [r04-stm32-f1-api-007.md](./r04-stm32-f1-api-007.md) | API 对照 | stm32-f1 | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | STM32F1 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（STM32F103RBT6 · R04-007） |
| [r04-stm32-f1-porting-001.md](./r04-stm32-f1-porting-001.md) | 移植/验证 | stm32-f1 | ADC/模拟采样：ADC 通道分配与输入引脚（迁移与回归） | STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——ADC 通道分配与输入引脚（迁移与回归）（STM32L0 → STM32F1 · R04-001） |
| [r04-stm32-f1-porting-002.md](./r04-stm32-f1-porting-002.md) | 移植/验证 | stm32-f1 | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | STM32F1 移植/验证速查表：从 STM32F4 迁到 STM32F1——ADC 参考电压与去耦（迁移与回归）（STM32F4 → STM32F1 · R04-002） |
| [r04-stm32-f1-porting-003.md](./r04-stm32-f1-porting-003.md) | 移植/验证 | stm32-f1 | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | STM32F1 移植/验证速查表：从 STM32G4 迁到 STM32F1——ADC 采样时间与输入阻抗（迁移与回归）（STM32G4 → STM32F1 · R04-003） |
| [r04-stm32-f1-porting-004.md](./r04-stm32-f1-porting-004.md) | 移植/验证 | stm32-f1 | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | STM32F1 移植/验证速查表：从 STM32H5 迁到 STM32F1——ADC 分压采样与量程换算（迁移与回归）（STM32H5 → STM32F1 · R04-004） |
| [r04-stm32-f2-pinout-001.md](./r04-stm32-f2-pinout-001.md) | 引脚映射 | stm32-f2 | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | STM32F2 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（STM32F205RGT6 · R04-001） |
| [r04-stm32-f2-pinout-002.md](./r04-stm32-f2-pinout-002.md) | 引脚映射 | stm32-f2 | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | STM32F2 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（STM32F207ZGT6 · R04-002） |
| [r04-stm32-f2-pinout-003.md](./r04-stm32-f2-pinout-003.md) | 引脚映射 | stm32-f2 | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | STM32F2 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（STM32F215RET6 · R04-003） |
| [r04-stm32-f2-pinout-004.md](./r04-stm32-f2-pinout-004.md) | 引脚映射 | stm32-f2 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | STM32F2 引脚映射速查表：ADC 校准与线性化（引脚与电气）（STM32F205RBT6 · R04-004） |
| [r04-stm32-f2-pinout-005.md](./r04-stm32-f2-pinout-005.md) | 引脚映射 | stm32-f2 | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | STM32F2 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（STM32F207VGT6 · R04-005） |
| [r04-stm32-f2-pinout-006.md](./r04-stm32-f2-pinout-006.md) | 引脚映射 | stm32-f2 | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | STM32F2 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（STM32F205RGT6 · R04-006） |
| [r04-stm32-f2-periph-001.md](./r04-stm32-f2-periph-001.md) | 外设/寄存器 | stm32-f2 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | STM32F2 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（STM32F205RGT6 · R04-001） |
| [r04-stm32-f2-periph-002.md](./r04-stm32-f2-periph-002.md) | 外设/寄存器 | stm32-f2 | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | STM32F2 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（STM32F207ZGT6 · R04-002） |
| [r04-stm32-f2-periph-003.md](./r04-stm32-f2-periph-003.md) | 外设/寄存器 | stm32-f2 | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | STM32F2 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（STM32F215RET6 · R04-003） |
| [r04-stm32-f2-periph-004.md](./r04-stm32-f2-periph-004.md) | 外设/寄存器 | stm32-f2 | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | STM32F2 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32F205RBT6 · R04-004） |
| [r04-stm32-f2-periph-005.md](./r04-stm32-f2-periph-005.md) | 外设/寄存器 | stm32-f2 | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | STM32F2 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（STM32F207VGT6 · R04-005） |
| [r04-stm32-f2-periph-006.md](./r04-stm32-f2-periph-006.md) | 外设/寄存器 | stm32-f2 | 电机/执行器：电机电流采样（寄存器与配置） | STM32F2 外设/寄存器速查表：电机电流采样（寄存器与配置）（STM32F205RGT6 · R04-006） |
| [r04-stm32-f2-wiring-001.md](./r04-stm32-f2-wiring-001.md) | 模块接线 | stm32-f2 | 电池/充电管理：NTC 温度采样（接线与保护） | STM32F2 模块接线速查表：NTC 温度采样（接线与保护）（STM32F205RGT6 · R04-001） |
| [r04-stm32-f2-wiring-002.md](./r04-stm32-f2-wiring-002.md) | 模块接线 | stm32-f2 | 电池/充电管理：欠压与过流保护（接线与保护） | STM32F2 模块接线速查表：欠压与过流保护（接线与保护）（STM32F207ZGT6 · R04-002） |
| [r04-stm32-f2-wiring-003.md](./r04-stm32-f2-wiring-003.md) | 模块接线 | stm32-f2 | 电池/充电管理：电池保护板与均衡（接线与保护） | STM32F2 模块接线速查表：电池保护板与均衡（接线与保护）（STM32F215RET6 · R04-003） |
| [r04-stm32-f2-toolchain-001.md](./r04-stm32-f2-toolchain-001.md) | 工具链命令 | stm32-f2 | 电池/充电管理：低功耗续航与休眠（命令与验证） | STM32F2 工具链命令速查表：低功耗续航与休眠（命令与验证）（STM32F205RGT6 · R04-001） |
| [r04-stm32-f2-toolchain-002.md](./r04-stm32-f2-toolchain-002.md) | 工具链命令 | stm32-f2 | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | STM32F2 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（STM32F207ZGT6 · R04-002） |
| [r04-stm32-f2-toolchain-003.md](./r04-stm32-f2-toolchain-003.md) | 工具链命令 | stm32-f2 | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | STM32F2 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（STM32F215RET6 · R04-003） |
| [r04-stm32-f2-toolchain-004.md](./r04-stm32-f2-toolchain-004.md) | 工具链命令 | stm32-f2 | ADC/模拟采样：ADC 采样时间与输入阻抗（命令与验证） | STM32F2 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（STM32F205RBT6 · R04-004） |
| [r04-stm32-f2-error-001.md](./r04-stm32-f2-error-001.md) | 错误码 | stm32-f2 | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | STM32F2 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32F205RGT6 · R04-001） |
| [r04-stm32-f2-error-002.md](./r04-stm32-f2-error-002.md) | 错误码 | stm32-f2 | 电池/充电管理：电池电压采样与分压（定位与恢复） | STM32F2 错误码速查表：电池电压采样与分压（定位与恢复）（STM32F207ZGT6 · R04-002） |
| [r04-stm32-f2-error-003.md](./r04-stm32-f2-error-003.md) | 错误码 | stm32-f2 | 电池/充电管理：充电芯片使能与状态（定位与恢复） | STM32F2 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32F215RET6 · R04-003） |
| [r04-stm32-f2-error-004.md](./r04-stm32-f2-error-004.md) | 错误码 | stm32-f2 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | STM32F2 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32F205RBT6 · R04-004） |
| [r04-stm32-f2-api-001.md](./r04-stm32-f2-api-001.md) | API 对照 | stm32-f2 | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | STM32F2 API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32F205RGT6 · R04-001） |
| [r04-stm32-f2-api-002.md](./r04-stm32-f2-api-002.md) | API 对照 | stm32-f2 | ADC/模拟采样：ADC 通道分配与输入引脚（API 与寄存器） | STM32F2 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（STM32F207ZGT6 · R04-002） |
| [r04-stm32-f2-api-003.md](./r04-stm32-f2-api-003.md) | API 对照 | stm32-f2 | ADC/模拟采样：ADC 参考电压与去耦（API 与寄存器） | STM32F2 API 对照速查表：ADC 参考电压与去耦（API 与寄存器）（STM32F215RET6 · R04-003） |
| [r04-stm32-f2-api-004.md](./r04-stm32-f2-api-004.md) | API 对照 | stm32-f2 | ADC/模拟采样：ADC 采样时间与输入阻抗（API 与寄存器） | STM32F2 API 对照速查表：ADC 采样时间与输入阻抗（API 与寄存器）（STM32F205RBT6 · R04-004） |
| [r04-stm32-f2-porting-001.md](./r04-stm32-f2-porting-001.md) | 移植/验证 | stm32-f2 | PWM/定时输出：PWM 高频驱动与走线（迁移与回归） | STM32F2 移植/验证速查表：从 STM32H5 迁到 STM32F2——PWM 高频驱动与走线（迁移与回归）（STM32H5 → STM32F2 · R04-001） |
| [r04-stm32-f2-porting-002.md](./r04-stm32-f2-porting-002.md) | 移植/验证 | stm32-f2 | 电源/低功耗：主电源输入与稳压（迁移与回归） | STM32F2 移植/验证速查表：从 STM32U0/U5 迁到 STM32F2——主电源输入与稳压（迁移与回归）（STM32U0/U5 → STM32F2 · R04-002） |
| [r04-stm32-f2-porting-003.md](./r04-stm32-f2-porting-003.md) | 移植/验证 | stm32-f2 | 电源/低功耗：电源去耦与地回流（迁移与回归） | STM32F2 移植/验证速查表：从 STM32U0/U5 迁到 STM32F2——电源去耦与地回流（迁移与回归）（STM32U0/U5 → STM32F2 · R04-003） |
| [r04-stm32-f3-pinout-001.md](./r04-stm32-f3-pinout-001.md) | 引脚映射 | stm32-f3 | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | STM32F3 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（STM32F303RCT6 · R04-001） |
| [r04-stm32-f3-pinout-002.md](./r04-stm32-f3-pinout-002.md) | 引脚映射 | stm32-f3 | ADC/模拟采样：ADC 参考电压与去耦（引脚与电气） | STM32F3 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（STM32F303VCT6 · R04-002） |
| [r04-stm32-f3-pinout-003.md](./r04-stm32-f3-pinout-003.md) | 引脚映射 | stm32-f3 | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | STM32F3 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（STM32F334R8T6 · R04-003） |
| [r04-stm32-f3-pinout-004.md](./r04-stm32-f3-pinout-004.md) | 引脚映射 | stm32-f3 | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | STM32F3 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（Nucleo-F303RE · R04-004） |
| [r04-stm32-f3-pinout-005.md](./r04-stm32-f3-pinout-005.md) | 引脚映射 | stm32-f3 | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | STM32F3 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（STM32F302R8T6 · R04-005） |
| [r04-stm32-f3-pinout-006.md](./r04-stm32-f3-pinout-006.md) | 引脚映射 | stm32-f3 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | STM32F3 引脚映射速查表：ADC 校准与线性化（引脚与电气）（STM32F303RCT6 · R04-006） |
| [r04-stm32-f3-pinout-007.md](./r04-stm32-f3-pinout-007.md) | 引脚映射 | stm32-f3 | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | STM32F3 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（STM32F303VCT6 · R04-007） |
| [r04-stm32-f3-periph-001.md](./r04-stm32-f3-periph-001.md) | 外设/寄存器 | stm32-f3 | 电机/执行器：电机电流采样（寄存器与配置） | STM32F3 外设/寄存器速查表：电机电流采样（寄存器与配置）（STM32F303RCT6 · R04-001） |
| [r04-stm32-f3-periph-002.md](./r04-stm32-f3-periph-002.md) | 外设/寄存器 | stm32-f3 | 电机/执行器：限位开关与急停输入（寄存器与配置） | STM32F3 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（STM32F303VCT6 · R04-002） |
| [r04-stm32-f3-periph-003.md](./r04-stm32-f3-periph-003.md) | 外设/寄存器 | stm32-f3 | 电机/执行器：舵机供电与 PWM（寄存器与配置） | STM32F3 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（STM32F334R8T6 · R04-003） |
| [r04-stm32-f3-periph-004.md](./r04-stm32-f3-periph-004.md) | 外设/寄存器 | stm32-f3 | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | STM32F3 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（Nucleo-F303RE · R04-004） |
| [r04-stm32-f3-periph-005.md](./r04-stm32-f3-periph-005.md) | 外设/寄存器 | stm32-f3 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | STM32F3 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（STM32F302R8T6 · R04-005） |
| [r04-stm32-f3-periph-006.md](./r04-stm32-f3-periph-006.md) | 外设/寄存器 | stm32-f3 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | STM32F3 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（STM32F303RCT6 · R04-006） |
| [r04-stm32-f3-periph-007.md](./r04-stm32-f3-periph-007.md) | 外设/寄存器 | stm32-f3 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | STM32F3 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（STM32F303VCT6 · R04-007） |
| [r04-stm32-f3-wiring-001.md](./r04-stm32-f3-wiring-001.md) | 模块接线 | stm32-f3 | PWM/定时输出：PWM 定时器与输出通道（接线与保护） | STM32F3 模块接线速查表：PWM 定时器与输出通道（接线与保护）（STM32F303RCT6 · R04-001） |
| [r04-stm32-f3-wiring-002.md](./r04-stm32-f3-wiring-002.md) | 模块接线 | stm32-f3 | PWM/定时输出：PWM 频率与占空比计算（接线与保护） | STM32F3 模块接线速查表：PWM 频率与占空比计算（接线与保护）（STM32F303VCT6 · R04-002） |
| [r04-stm32-f3-wiring-003.md](./r04-stm32-f3-wiring-003.md) | 模块接线 | stm32-f3 | PWM/定时输出：PWM 互补输出与死区（接线与保护） | STM32F3 模块接线速查表：PWM 互补输出与死区（接线与保护）（STM32F334R8T6 · R04-003） |
| [r04-stm32-f3-wiring-004.md](./r04-stm32-f3-wiring-004.md) | 模块接线 | stm32-f3 | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | STM32F3 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（Nucleo-F303RE · R04-004） |
| [r04-stm32-f3-toolchain-001.md](./r04-stm32-f3-toolchain-001.md) | 工具链命令 | stm32-f3 | 电源/低功耗：电源去耦与地回流（命令与验证） | STM32F3 工具链命令速查表：电源去耦与地回流（命令与验证）（STM32F303RCT6 · R04-001） |
| [r04-stm32-f3-toolchain-002.md](./r04-stm32-f3-toolchain-002.md) | 工具链命令 | stm32-f3 | 电源/低功耗：复位与上电时序（命令与验证） | STM32F3 工具链命令速查表：复位与上电时序（命令与验证）（STM32F303VCT6 · R04-002） |
| [r04-stm32-f3-toolchain-003.md](./r04-stm32-f3-toolchain-003.md) | 工具链命令 | stm32-f3 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | STM32F3 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（STM32F334R8T6 · R04-003） |
| [r04-stm32-f3-toolchain-004.md](./r04-stm32-f3-toolchain-004.md) | 工具链命令 | stm32-f3 | 电源/低功耗：低功耗模式与唤醒（命令与验证） | STM32F3 工具链命令速查表：低功耗模式与唤醒（命令与验证）（Nucleo-F303RE · R04-004） |
| [r04-stm32-f3-toolchain-005.md](./r04-stm32-f3-toolchain-005.md) | 工具链命令 | stm32-f3 | 电源/低功耗：核心电压与电源域（命令与验证） | STM32F3 工具链命令速查表：核心电压与电源域（命令与验证）（STM32F302R8T6 · R04-005） |
| [r04-stm32-f3-error-001.md](./r04-stm32-f3-error-001.md) | 错误码 | stm32-f3 | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | STM32F3 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（STM32F303RCT6 · R04-001） |
| [r04-stm32-f3-error-002.md](./r04-stm32-f3-error-002.md) | 错误码 | stm32-f3 | PWM/定时输出：PWM 调光与限流（定位与恢复） | STM32F3 错误码速查表：PWM 调光与限流（定位与恢复）（STM32F303VCT6 · R04-002） |
| [r04-stm32-f3-error-003.md](./r04-stm32-f3-error-003.md) | 错误码 | stm32-f3 | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | STM32F3 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（STM32F334R8T6 · R04-003） |
| [r04-stm32-f3-error-004.md](./r04-stm32-f3-error-004.md) | 错误码 | stm32-f3 | PWM/定时输出：PWM 刹车与急停保护（定位与恢复） | STM32F3 错误码速查表：PWM 刹车与急停保护（定位与恢复）（Nucleo-F303RE · R04-004） |
| [r04-stm32-f3-error-005.md](./r04-stm32-f3-error-005.md) | 错误码 | stm32-f3 | PWM/定时输出：PWM 高频驱动与走线（定位与恢复） | STM32F3 错误码速查表：PWM 高频驱动与走线（定位与恢复）（STM32F302R8T6 · R04-005） |
| [r04-stm32-f3-api-001.md](./r04-stm32-f3-api-001.md) | API 对照 | stm32-f3 | PWM/定时输出：PWM 舵机 50Hz 控制（API 与寄存器） | STM32F3 API 对照速查表：PWM 舵机 50Hz 控制（API 与寄存器）（STM32F303RCT6 · R04-001） |
| [r04-stm32-f3-api-002.md](./r04-stm32-f3-api-002.md) | API 对照 | stm32-f3 | PWM/定时输出：PWM 调光与限流（API 与寄存器） | STM32F3 API 对照速查表：PWM 调光与限流（API 与寄存器）（STM32F303VCT6 · R04-002） |
| [r04-stm32-f3-api-003.md](./r04-stm32-f3-api-003.md) | API 对照 | stm32-f3 | PWM/定时输出：PWM 输入捕获与编码器（API 与寄存器） | STM32F3 API 对照速查表：PWM 输入捕获与编码器（API 与寄存器）（STM32F334R8T6 · R04-003） |
| [r04-stm32-f3-api-004.md](./r04-stm32-f3-api-004.md) | API 对照 | stm32-f3 | PWM/定时输出：PWM 刹车与急停保护（API 与寄存器） | STM32F3 API 对照速查表：PWM 刹车与急停保护（API 与寄存器）（Nucleo-F303RE · R04-004） |
| [r04-stm32-f3-porting-001.md](./r04-stm32-f3-porting-001.md) | 移植/验证 | stm32-f3 | PWM/定时输出：PWM 互补输出与死区（迁移与回归） | STM32F3 移植/验证速查表：从 STM32F4 迁到 STM32F3——PWM 互补输出与死区（迁移与回归）（STM32F4 → STM32F3 · R04-001） |
| [r04-stm32-f3-porting-002.md](./r04-stm32-f3-porting-002.md) | 移植/验证 | stm32-f3 | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | STM32F3 移植/验证速查表：从 STM32MP1 迁到 STM32F3——PWM 舵机 50Hz 控制（迁移与回归）（STM32MP1 → STM32F3 · R04-002） |
| [r04-stm32-f3-porting-003.md](./r04-stm32-f3-porting-003.md) | 移植/验证 | stm32-f3 | PWM/定时输出：PWM 调光与限流（迁移与回归） | STM32F3 移植/验证速查表：从 STM32F4 迁到 STM32F3——PWM 调光与限流（迁移与回归）（STM32F4 → STM32F3 · R04-003） |
| [r04-stm32-f4-pinout-001.md](./r04-stm32-f4-pinout-001.md) | 引脚映射 | stm32-f4 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | STM32F4 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STM32F407VGT6 · R04-001） |
| [r04-stm32-f4-pinout-002.md](./r04-stm32-f4-pinout-002.md) | 引脚映射 | stm32-f4 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | STM32F4 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STM32F405RGT6 · R04-002） |
| [r04-stm32-f4-pinout-003.md](./r04-stm32-f4-pinout-003.md) | 引脚映射 | stm32-f4 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | STM32F4 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STM32F411CEU6 · R04-003） |
| [r04-stm32-f4-pinout-004.md](./r04-stm32-f4-pinout-004.md) | 引脚映射 | stm32-f4 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | STM32F4 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（STM32F429IGT6 · R04-004） |
| [r04-stm32-f4-pinout-005.md](./r04-stm32-f4-pinout-005.md) | 引脚映射 | stm32-f4 | 电机/执行器：电机电流采样（引脚与电气） | STM32F4 引脚映射速查表：电机电流采样（引脚与电气）（Discovery STM32F407G-DISC1 · R04-005） |
| [r04-stm32-f4-pinout-006.md](./r04-stm32-f4-pinout-006.md) | 引脚映射 | stm32-f4 | 电机/执行器：限位开关与急停输入（引脚与电气） | STM32F4 引脚映射速查表：限位开关与急停输入（引脚与电气）（STM32F407VGT6 · R04-006） |
| [r04-stm32-f4-pinout-007.md](./r04-stm32-f4-pinout-007.md) | 引脚映射 | stm32-f4 | 电机/执行器：舵机供电与 PWM（引脚与电气） | STM32F4 引脚映射速查表：舵机供电与 PWM（引脚与电气）（STM32F405RGT6 · R04-007） |
| [r04-stm32-f4-pinout-008.md](./r04-stm32-f4-pinout-008.md) | 引脚映射 | stm32-f4 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | STM32F4 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STM32F411CEU6 · R04-008） |
| [r04-stm32-f4-pinout-009.md](./r04-stm32-f4-pinout-009.md) | 引脚映射 | stm32-f4 | 电池/充电管理：电池电压采样与分压（引脚与电气） | STM32F4 引脚映射速查表：电池电压采样与分压（引脚与电气）（STM32F429IGT6 · R04-009） |
| [r04-stm32-f4-pinout-010.md](./r04-stm32-f4-pinout-010.md) | 引脚映射 | stm32-f4 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | STM32F4 引脚映射速查表：充电芯片使能与状态（引脚与电气）（Discovery STM32F407G-DISC1 · R04-010） |
| [r04-stm32-f4-pinout-011.md](./r04-stm32-f4-pinout-011.md) | 引脚映射 | stm32-f4 | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | STM32F4 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（STM32F407VGT6 · R04-011） |
| [r04-stm32-f4-pinout-012.md](./r04-stm32-f4-pinout-012.md) | 引脚映射 | stm32-f4 | 电池/充电管理：NTC 温度采样（引脚与电气） | STM32F4 引脚映射速查表：NTC 温度采样（引脚与电气）（STM32F405RGT6 · R04-012） |
| [r04-stm32-f4-periph-001.md](./r04-stm32-f4-periph-001.md) | 外设/寄存器 | stm32-f4 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | STM32F4 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（STM32F407VGT6 · R04-001） |
| [r04-stm32-f4-periph-002.md](./r04-stm32-f4-periph-002.md) | 外设/寄存器 | stm32-f4 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | STM32F4 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STM32F405RGT6 · R04-002） |
| [r04-stm32-f4-periph-003.md](./r04-stm32-f4-periph-003.md) | 外设/寄存器 | stm32-f4 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | STM32F4 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（STM32F411CEU6 · R04-003） |
| [r04-stm32-f4-periph-004.md](./r04-stm32-f4-periph-004.md) | 外设/寄存器 | stm32-f4 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | STM32F4 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F429IGT6 · R04-004） |
| [r04-stm32-f4-periph-005.md](./r04-stm32-f4-periph-005.md) | 外设/寄存器 | stm32-f4 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | STM32F4 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Discovery STM32F407G-DISC1 · R04-005） |
| [r04-stm32-f4-periph-006.md](./r04-stm32-f4-periph-006.md) | 外设/寄存器 | stm32-f4 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | STM32F4 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32F407VGT6 · R04-006） |
| [r04-stm32-f4-periph-007.md](./r04-stm32-f4-periph-007.md) | 外设/寄存器 | stm32-f4 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | STM32F4 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（STM32F405RGT6 · R04-007） |
| [r04-stm32-f4-periph-008.md](./r04-stm32-f4-periph-008.md) | 外设/寄存器 | stm32-f4 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | STM32F4 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（STM32F411CEU6 · R04-008） |
| [r04-stm32-f4-periph-009.md](./r04-stm32-f4-periph-009.md) | 外设/寄存器 | stm32-f4 | 电源/低功耗：复位与上电时序（寄存器与配置） | STM32F4 外设/寄存器速查表：复位与上电时序（寄存器与配置）（STM32F429IGT6 · R04-009） |
| [r04-stm32-f4-periph-010.md](./r04-stm32-f4-periph-010.md) | 外设/寄存器 | stm32-f4 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | STM32F4 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（Discovery STM32F407G-DISC1 · R04-010） |
| [r04-stm32-f4-periph-011.md](./r04-stm32-f4-periph-011.md) | 外设/寄存器 | stm32-f4 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | STM32F4 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（STM32F407VGT6 · R04-011） |
| [r04-stm32-f4-periph-012.md](./r04-stm32-f4-periph-012.md) | 外设/寄存器 | stm32-f4 | 电源/低功耗：核心电压与电源域（寄存器与配置） | STM32F4 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（STM32F405RGT6 · R04-012） |
| [r04-stm32-f4-wiring-001.md](./r04-stm32-f4-wiring-001.md) | 模块接线 | stm32-f4 | ADC/模拟采样：ADC 通道分配与输入引脚（接线与保护） | STM32F4 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（STM32F407VGT6 · R04-001） |
| [r04-stm32-f4-wiring-002.md](./r04-stm32-f4-wiring-002.md) | 模块接线 | stm32-f4 | ADC/模拟采样：ADC 参考电压与去耦（接线与保护） | STM32F4 模块接线速查表：ADC 参考电压与去耦（接线与保护）（STM32F405RGT6 · R04-002） |
| [r04-stm32-f4-wiring-003.md](./r04-stm32-f4-wiring-003.md) | 模块接线 | stm32-f4 | ADC/模拟采样：ADC 采样时间与输入阻抗（接线与保护） | STM32F4 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（STM32F411CEU6 · R04-003） |
| [r04-stm32-f4-wiring-004.md](./r04-stm32-f4-wiring-004.md) | 模块接线 | stm32-f4 | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | STM32F4 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（STM32F429IGT6 · R04-004） |
| [r04-stm32-f4-wiring-005.md](./r04-stm32-f4-wiring-005.md) | 模块接线 | stm32-f4 | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | STM32F4 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（Discovery STM32F407G-DISC1 · R04-005） |
| [r04-stm32-f4-wiring-006.md](./r04-stm32-f4-wiring-006.md) | 模块接线 | stm32-f4 | ADC/模拟采样：ADC 校准与线性化（接线与保护） | STM32F4 模块接线速查表：ADC 校准与线性化（接线与保护）（STM32F407VGT6 · R04-006） |
| [r04-stm32-f4-wiring-007.md](./r04-stm32-f4-wiring-007.md) | 模块接线 | stm32-f4 | ADC/模拟采样：ADC 噪声滤波与平均值（接线与保护） | STM32F4 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（STM32F405RGT6 · R04-007） |
| [r04-stm32-f4-toolchain-001.md](./r04-stm32-f4-toolchain-001.md) | 工具链命令 | stm32-f4 | ADC/模拟采样：ADC 过压保护与误差预算（命令与验证） | STM32F4 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（STM32F407VGT6 · R04-001） |
| [r04-stm32-f4-toolchain-002.md](./r04-stm32-f4-toolchain-002.md) | 工具链命令 | stm32-f4 | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | STM32F4 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（STM32F405RGT6 · R04-002） |
| [r04-stm32-f4-toolchain-003.md](./r04-stm32-f4-toolchain-003.md) | 工具链命令 | stm32-f4 | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | STM32F4 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（STM32F411CEU6 · R04-003） |
| [r04-stm32-f4-toolchain-004.md](./r04-stm32-f4-toolchain-004.md) | 工具链命令 | stm32-f4 | PWM/定时输出：PWM 互补输出与死区（命令与验证） | STM32F4 工具链命令速查表：PWM 互补输出与死区（命令与验证）（STM32F429IGT6 · R04-004） |
| [r04-stm32-f4-toolchain-005.md](./r04-stm32-f4-toolchain-005.md) | 工具链命令 | stm32-f4 | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | STM32F4 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Discovery STM32F407G-DISC1 · R04-005） |
| [r04-stm32-f4-toolchain-006.md](./r04-stm32-f4-toolchain-006.md) | 工具链命令 | stm32-f4 | PWM/定时输出：PWM 调光与限流（命令与验证） | STM32F4 工具链命令速查表：PWM 调光与限流（命令与验证）（STM32F407VGT6 · R04-006） |
| [r04-stm32-f4-toolchain-007.md](./r04-stm32-f4-toolchain-007.md) | 工具链命令 | stm32-f4 | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | STM32F4 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（STM32F405RGT6 · R04-007） |
| [r04-stm32-f4-toolchain-008.md](./r04-stm32-f4-toolchain-008.md) | 工具链命令 | stm32-f4 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | STM32F4 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（STM32F411CEU6 · R04-008） |
| [r04-stm32-f4-toolchain-009.md](./r04-stm32-f4-toolchain-009.md) | 工具链命令 | stm32-f4 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | STM32F4 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（STM32F429IGT6 · R04-009） |
| [r04-stm32-f4-error-001.md](./r04-stm32-f4-error-001.md) | 错误码 | stm32-f4 | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | STM32F4 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（STM32F407VGT6 · R04-001） |
| [r04-stm32-f4-error-002.md](./r04-stm32-f4-error-002.md) | 错误码 | stm32-f4 | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | STM32F4 错误码速查表：PWM 定时器与输出通道（定位与恢复）（STM32F405RGT6 · R04-002） |
| [r04-stm32-f4-error-003.md](./r04-stm32-f4-error-003.md) | 错误码 | stm32-f4 | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | STM32F4 错误码速查表：PWM 频率与占空比计算（定位与恢复）（STM32F411CEU6 · R04-003） |
| [r04-stm32-f4-error-004.md](./r04-stm32-f4-error-004.md) | 错误码 | stm32-f4 | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | STM32F4 错误码速查表：PWM 互补输出与死区（定位与恢复）（STM32F429IGT6 · R04-004） |
| [r04-stm32-f4-error-005.md](./r04-stm32-f4-error-005.md) | 错误码 | stm32-f4 | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | STM32F4 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（Discovery STM32F407G-DISC1 · R04-005） |
| [r04-stm32-f4-error-006.md](./r04-stm32-f4-error-006.md) | 错误码 | stm32-f4 | PWM/定时输出：PWM 调光与限流（定位与恢复） | STM32F4 错误码速查表：PWM 调光与限流（定位与恢复）（STM32F407VGT6 · R04-006） |
| [r04-stm32-f4-error-007.md](./r04-stm32-f4-error-007.md) | 错误码 | stm32-f4 | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | STM32F4 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（STM32F405RGT6 · R04-007） |
| [r04-stm32-f4-api-001.md](./r04-stm32-f4-api-001.md) | API 对照 | stm32-f4 | 电池/充电管理：欠压与过流保护（API 与寄存器） | STM32F4 API 对照速查表：欠压与过流保护（API 与寄存器）（STM32F407VGT6 · R04-001） |
| [r04-stm32-f4-api-002.md](./r04-stm32-f4-api-002.md) | API 对照 | stm32-f4 | 电池/充电管理：电池保护板与均衡（API 与寄存器） | STM32F4 API 对照速查表：电池保护板与均衡（API 与寄存器）（STM32F405RGT6 · R04-002） |
| [r04-stm32-f4-api-003.md](./r04-stm32-f4-api-003.md) | API 对照 | stm32-f4 | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | STM32F4 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（STM32F411CEU6 · R04-003） |
| [r04-stm32-f4-api-004.md](./r04-stm32-f4-api-004.md) | API 对照 | stm32-f4 | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | STM32F4 API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32F429IGT6 · R04-004） |
| [r04-stm32-f4-api-005.md](./r04-stm32-f4-api-005.md) | API 对照 | stm32-f4 | ADC/模拟采样：ADC 通道分配与输入引脚（API 与寄存器） | STM32F4 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（Discovery STM32F407G-DISC1 · R04-005） |
| [r04-stm32-f4-api-006.md](./r04-stm32-f4-api-006.md) | API 对照 | stm32-f4 | ADC/模拟采样：ADC 参考电压与去耦（API 与寄存器） | STM32F4 API 对照速查表：ADC 参考电压与去耦（API 与寄存器）（STM32F407VGT6 · R04-006） |
| [r04-stm32-f4-api-007.md](./r04-stm32-f4-api-007.md) | API 对照 | stm32-f4 | ADC/模拟采样：ADC 采样时间与输入阻抗（API 与寄存器） | STM32F4 API 对照速查表：ADC 采样时间与输入阻抗（API 与寄存器）（STM32F405RGT6 · R04-007） |
| [r04-stm32-f4-api-008.md](./r04-stm32-f4-api-008.md) | API 对照 | stm32-f4 | ADC/模拟采样：ADC 分压采样与量程换算（API 与寄存器） | STM32F4 API 对照速查表：ADC 分压采样与量程换算（API 与寄存器）（STM32F411CEU6 · R04-008） |
| [r04-stm32-f4-porting-001.md](./r04-stm32-f4-porting-001.md) | 移植/验证 | stm32-f4 | ADC/模拟采样：ADC 通道分配与输入引脚（迁移与回归） | STM32F4 移植/验证速查表：从 STM32F2 迁到 STM32F4——ADC 通道分配与输入引脚（迁移与回归）（STM32F2 → STM32F4 · R04-001） |
| [r04-stm32-f4-porting-002.md](./r04-stm32-f4-porting-002.md) | 移植/验证 | stm32-f4 | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | STM32F4 移植/验证速查表：从 STM32F7 迁到 STM32F4——ADC 参考电压与去耦（迁移与回归）（STM32F7 → STM32F4 · R04-002） |
| [r04-stm32-f4-porting-003.md](./r04-stm32-f4-porting-003.md) | 移植/验证 | stm32-f4 | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | STM32F4 移植/验证速查表：从 STM32WB/WL 迁到 STM32F4——ADC 采样时间与输入阻抗（迁移与回归）（STM32WB/WL → STM32F4 · R04-003） |
| [r04-stm32-f4-porting-004.md](./r04-stm32-f4-porting-004.md) | 移植/验证 | stm32-f4 | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | STM32F4 移植/验证速查表：从 STM32F3 迁到 STM32F4——ADC 分压采样与量程换算（迁移与回归）（STM32F3 → STM32F4 · R04-004） |
| [r04-stm32-f4-porting-005.md](./r04-stm32-f4-porting-005.md) | 移植/验证 | stm32-f4 | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | STM32F4 移植/验证速查表：从 STM32U0/U5 迁到 STM32F4——ADC 多通道扫描与 DMA（迁移与回归）（STM32U0/U5 → STM32F4 · R04-005） |
| [r04-stm32-f7-pinout-001.md](./r04-stm32-f7-pinout-001.md) | 引脚映射 | stm32-f7 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | STM32F7 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（STM32F746ZGT6 · R04-001） |
| [r04-stm32-f7-pinout-002.md](./r04-stm32-f7-pinout-002.md) | 引脚映射 | stm32-f7 | 电源/低功耗：主电源输入与稳压（引脚与电气） | STM32F7 引脚映射速查表：主电源输入与稳压（引脚与电气）（STM32F767ZIT6 · R04-002） |
| [r04-stm32-f7-pinout-003.md](./r04-stm32-f7-pinout-003.md) | 引脚映射 | stm32-f7 | 电源/低功耗：电源去耦与地回流（引脚与电气） | STM32F7 引脚映射速查表：电源去耦与地回流（引脚与电气）（STM32F722RET6 · R04-003） |
| [r04-stm32-f7-pinout-004.md](./r04-stm32-f7-pinout-004.md) | 引脚映射 | stm32-f7 | 电源/低功耗：复位与上电时序（引脚与电气） | STM32F7 引脚映射速查表：复位与上电时序（引脚与电气）（STM32F746G-DISCO · R04-004） |
| [r04-stm32-f7-pinout-005.md](./r04-stm32-f7-pinout-005.md) | 引脚映射 | stm32-f7 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | STM32F7 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Nucleo-F767ZI · R04-005） |
| [r04-stm32-f7-pinout-006.md](./r04-stm32-f7-pinout-006.md) | 引脚映射 | stm32-f7 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | STM32F7 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（STM32F746ZGT6 · R04-006） |
| [r04-stm32-f7-pinout-007.md](./r04-stm32-f7-pinout-007.md) | 引脚映射 | stm32-f7 | 电源/低功耗：核心电压与电源域（引脚与电气） | STM32F7 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32F767ZIT6 · R04-007） |
| [r04-stm32-f7-pinout-008.md](./r04-stm32-f7-pinout-008.md) | 引脚映射 | stm32-f7 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | STM32F7 引脚映射速查表：电流采样与功耗测量（引脚与电气）（STM32F722RET6 · R04-008） |
| [r04-stm32-f7-pinout-009.md](./r04-stm32-f7-pinout-009.md) | 引脚映射 | stm32-f7 | 电源/低功耗：保险丝与反接保护（引脚与电气） | STM32F7 引脚映射速查表：保险丝与反接保护（引脚与电气）（STM32F746G-DISCO · R04-009） |
| [r04-stm32-f7-periph-001.md](./r04-stm32-f7-periph-001.md) | 外设/寄存器 | stm32-f7 | 电源/低功耗：复位与上电时序（寄存器与配置） | STM32F7 外设/寄存器速查表：复位与上电时序（寄存器与配置）（STM32F746ZGT6 · R04-001） |
| [r04-stm32-f7-periph-002.md](./r04-stm32-f7-periph-002.md) | 外设/寄存器 | stm32-f7 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | STM32F7 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（STM32F767ZIT6 · R04-002） |
| [r04-stm32-f7-periph-003.md](./r04-stm32-f7-periph-003.md) | 外设/寄存器 | stm32-f7 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | STM32F7 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（STM32F722RET6 · R04-003） |
| [r04-stm32-f7-periph-004.md](./r04-stm32-f7-periph-004.md) | 外设/寄存器 | stm32-f7 | 电源/低功耗：核心电压与电源域（寄存器与配置） | STM32F7 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（STM32F746G-DISCO · R04-004） |
| [r04-stm32-f7-periph-005.md](./r04-stm32-f7-periph-005.md) | 外设/寄存器 | stm32-f7 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | STM32F7 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（Nucleo-F767ZI · R04-005） |
| [r04-stm32-f7-periph-006.md](./r04-stm32-f7-periph-006.md) | 外设/寄存器 | stm32-f7 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | STM32F7 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（STM32F746ZGT6 · R04-006） |
| [r04-stm32-f7-periph-007.md](./r04-stm32-f7-periph-007.md) | 外设/寄存器 | stm32-f7 | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | STM32F7 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（STM32F767ZIT6 · R04-007） |
| [r04-stm32-f7-periph-008.md](./r04-stm32-f7-periph-008.md) | 外设/寄存器 | stm32-f7 | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | STM32F7 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（STM32F722RET6 · R04-008） |
| [r04-stm32-f7-periph-009.md](./r04-stm32-f7-periph-009.md) | 外设/寄存器 | stm32-f7 | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | STM32F7 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32F746G-DISCO · R04-009） |
| [r04-stm32-f7-wiring-001.md](./r04-stm32-f7-wiring-001.md) | 模块接线 | stm32-f7 | ADC/模拟采样：ADC 参考电压与去耦（接线与保护） | STM32F7 模块接线速查表：ADC 参考电压与去耦（接线与保护）（STM32F746ZGT6 · R04-001） |
| [r04-stm32-f7-wiring-002.md](./r04-stm32-f7-wiring-002.md) | 模块接线 | stm32-f7 | ADC/模拟采样：ADC 采样时间与输入阻抗（接线与保护） | STM32F7 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（STM32F767ZIT6 · R04-002） |
| [r04-stm32-f7-wiring-003.md](./r04-stm32-f7-wiring-003.md) | 模块接线 | stm32-f7 | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | STM32F7 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（STM32F722RET6 · R04-003） |
| [r04-stm32-f7-wiring-004.md](./r04-stm32-f7-wiring-004.md) | 模块接线 | stm32-f7 | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | STM32F7 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（STM32F746G-DISCO · R04-004） |
| [r04-stm32-f7-wiring-005.md](./r04-stm32-f7-wiring-005.md) | 模块接线 | stm32-f7 | ADC/模拟采样：ADC 校准与线性化（接线与保护） | STM32F7 模块接线速查表：ADC 校准与线性化（接线与保护）（Nucleo-F767ZI · R04-005） |
| [r04-stm32-f7-toolchain-001.md](./r04-stm32-f7-toolchain-001.md) | 工具链命令 | stm32-f7 | 电池/充电管理：NTC 温度采样（命令与验证） | STM32F7 工具链命令速查表：NTC 温度采样（命令与验证）（STM32F746ZGT6 · R04-001） |
| [r04-stm32-f7-toolchain-002.md](./r04-stm32-f7-toolchain-002.md) | 工具链命令 | stm32-f7 | 电池/充电管理：欠压与过流保护（命令与验证） | STM32F7 工具链命令速查表：欠压与过流保护（命令与验证）（STM32F767ZIT6 · R04-002） |
| [r04-stm32-f7-toolchain-003.md](./r04-stm32-f7-toolchain-003.md) | 工具链命令 | stm32-f7 | 电池/充电管理：电池保护板与均衡（命令与验证） | STM32F7 工具链命令速查表：电池保护板与均衡（命令与验证）（STM32F722RET6 · R04-003） |
| [r04-stm32-f7-toolchain-004.md](./r04-stm32-f7-toolchain-004.md) | 工具链命令 | stm32-f7 | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | STM32F7 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（STM32F746G-DISCO · R04-004） |
| [r04-stm32-f7-toolchain-005.md](./r04-stm32-f7-toolchain-005.md) | 工具链命令 | stm32-f7 | 电池/充电管理：低功耗续航与休眠（命令与验证） | STM32F7 工具链命令速查表：低功耗续航与休眠（命令与验证）（Nucleo-F767ZI · R04-005） |
| [r04-stm32-f7-toolchain-006.md](./r04-stm32-f7-toolchain-006.md) | 工具链命令 | stm32-f7 | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | STM32F7 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（STM32F746ZGT6 · R04-006） |
| [r04-stm32-f7-error-001.md](./r04-stm32-f7-error-001.md) | 错误码 | stm32-f7 | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | STM32F7 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32F746ZGT6 · R04-001） |
| [r04-stm32-f7-error-002.md](./r04-stm32-f7-error-002.md) | 错误码 | stm32-f7 | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | STM32F7 错误码速查表：ADC 参考电压与去耦（定位与恢复）（STM32F767ZIT6 · R04-002） |
| [r04-stm32-f7-error-003.md](./r04-stm32-f7-error-003.md) | 错误码 | stm32-f7 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | STM32F7 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STM32F722RET6 · R04-003） |
| [r04-stm32-f7-error-004.md](./r04-stm32-f7-error-004.md) | 错误码 | stm32-f7 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | STM32F7 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（STM32F746G-DISCO · R04-004） |
| [r04-stm32-f7-error-005.md](./r04-stm32-f7-error-005.md) | 错误码 | stm32-f7 | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | STM32F7 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（Nucleo-F767ZI · R04-005） |
| [r04-stm32-f7-error-006.md](./r04-stm32-f7-error-006.md) | 错误码 | stm32-f7 | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | STM32F7 错误码速查表：ADC 校准与线性化（定位与恢复）（STM32F746ZGT6 · R04-006） |
| [r04-stm32-f7-api-001.md](./r04-stm32-f7-api-001.md) | API 对照 | stm32-f7 | 电池/充电管理：电池电压采样与分压（API 与寄存器） | STM32F7 API 对照速查表：电池电压采样与分压（API 与寄存器）（STM32F746ZGT6 · R04-001） |
| [r04-stm32-f7-api-002.md](./r04-stm32-f7-api-002.md) | API 对照 | stm32-f7 | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | STM32F7 API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F767ZIT6 · R04-002） |
| [r04-stm32-f7-api-003.md](./r04-stm32-f7-api-003.md) | API 对照 | stm32-f7 | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | STM32F7 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F722RET6 · R04-003） |
| [r04-stm32-f7-api-004.md](./r04-stm32-f7-api-004.md) | API 对照 | stm32-f7 | 电池/充电管理：NTC 温度采样（API 与寄存器） | STM32F7 API 对照速查表：NTC 温度采样（API 与寄存器）（STM32F746G-DISCO · R04-004） |
| [r04-stm32-f7-api-005.md](./r04-stm32-f7-api-005.md) | API 对照 | stm32-f7 | 电池/充电管理：欠压与过流保护（API 与寄存器） | STM32F7 API 对照速查表：欠压与过流保护（API 与寄存器）（Nucleo-F767ZI · R04-005） |
| [r04-stm32-f7-api-006.md](./r04-stm32-f7-api-006.md) | API 对照 | stm32-f7 | 电池/充电管理：电池保护板与均衡（API 与寄存器） | STM32F7 API 对照速查表：电池保护板与均衡（API 与寄存器）（STM32F746ZGT6 · R04-006） |
| [r04-stm32-f7-porting-001.md](./r04-stm32-f7-porting-001.md) | 移植/验证 | stm32-f7 | 电源/低功耗：电源去耦与地回流（迁移与回归） | STM32F7 移植/验证速查表：从 STM32H7 迁到 STM32F7——电源去耦与地回流（迁移与回归）（STM32H7 → STM32F7 · R04-001） |
| [r04-stm32-f7-porting-002.md](./r04-stm32-f7-porting-002.md) | 移植/验证 | stm32-f7 | 电源/低功耗：复位与上电时序（迁移与回归） | STM32F7 移植/验证速查表：从 STM32F3 迁到 STM32F7——复位与上电时序（迁移与回归）（STM32F3 → STM32F7 · R04-002） |
| [r04-stm32-f7-porting-003.md](./r04-stm32-f7-porting-003.md) | 移植/验证 | stm32-f7 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | STM32F7 移植/验证速查表：从 STM32MP1 迁到 STM32F7——模拟电源 AVCC/VDDA 与参考（迁移与回归）（STM32MP1 → STM32F7 · R04-003） |
| [r04-stm32-f7-porting-004.md](./r04-stm32-f7-porting-004.md) | 移植/验证 | stm32-f7 | 电源/低功耗：低功耗模式与唤醒（迁移与回归） | STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——低功耗模式与唤醒（迁移与回归）（STM32F2 → STM32F7 · R04-004） |
| [r04-stm32-g0-pinout-001.md](./r04-stm32-g0-pinout-001.md) | 引脚映射 | stm32-g0 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | STM32G0 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STM32G030F6P6 · R04-001） |
| [r04-stm32-g0-pinout-002.md](./r04-stm32-g0-pinout-002.md) | 引脚映射 | stm32-g0 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | STM32G0 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（STM32G071RBT6 · R04-002） |
| [r04-stm32-g0-pinout-003.md](./r04-stm32-g0-pinout-003.md) | 引脚映射 | stm32-g0 | 电机/执行器：电机电流采样（引脚与电气） | STM32G0 引脚映射速查表：电机电流采样（引脚与电气）（STM32G0B1RET6 · R04-003） |
| [r04-stm32-g0-pinout-004.md](./r04-stm32-g0-pinout-004.md) | 引脚映射 | stm32-g0 | 电机/执行器：限位开关与急停输入（引脚与电气） | STM32G0 引脚映射速查表：限位开关与急停输入（引脚与电气）（Nucleo-G071RB · R04-004） |
| [r04-stm32-g0-pinout-005.md](./r04-stm32-g0-pinout-005.md) | 引脚映射 | stm32-g0 | 电机/执行器：舵机供电与 PWM（引脚与电气） | STM32G0 引脚映射速查表：舵机供电与 PWM（引脚与电气）（STM32G031K8T6 · R04-005） |
| [r04-stm32-g0-pinout-006.md](./r04-stm32-g0-pinout-006.md) | 引脚映射 | stm32-g0 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | STM32G0 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STM32G030F6P6 · R04-006） |
| [r04-stm32-g0-pinout-007.md](./r04-stm32-g0-pinout-007.md) | 引脚映射 | stm32-g0 | 电池/充电管理：电池电压采样与分压（引脚与电气） | STM32G0 引脚映射速查表：电池电压采样与分压（引脚与电气）（STM32G071RBT6 · R04-007） |
| [r04-stm32-g0-pinout-008.md](./r04-stm32-g0-pinout-008.md) | 引脚映射 | stm32-g0 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | STM32G0 引脚映射速查表：充电芯片使能与状态（引脚与电气）（STM32G0B1RET6 · R04-008） |
| [r04-stm32-g0-periph-001.md](./r04-stm32-g0-periph-001.md) | 外设/寄存器 | stm32-g0 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | STM32G0 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（STM32G030F6P6 · R04-001） |
| [r04-stm32-g0-periph-002.md](./r04-stm32-g0-periph-002.md) | 外设/寄存器 | stm32-g0 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | STM32G0 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（STM32G071RBT6 · R04-002） |
| [r04-stm32-g0-periph-003.md](./r04-stm32-g0-periph-003.md) | 外设/寄存器 | stm32-g0 | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | STM32G0 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（STM32G0B1RET6 · R04-003） |
| [r04-stm32-g0-periph-004.md](./r04-stm32-g0-periph-004.md) | 外设/寄存器 | stm32-g0 | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | STM32G0 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（Nucleo-G071RB · R04-004） |
| [r04-stm32-g0-periph-005.md](./r04-stm32-g0-periph-005.md) | 外设/寄存器 | stm32-g0 | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | STM32G0 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32G031K8T6 · R04-005） |
| [r04-stm32-g0-periph-006.md](./r04-stm32-g0-periph-006.md) | 外设/寄存器 | stm32-g0 | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | STM32G0 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（STM32G030F6P6 · R04-006） |
| [r04-stm32-g0-periph-007.md](./r04-stm32-g0-periph-007.md) | 外设/寄存器 | stm32-g0 | 电机/执行器：电机电流采样（寄存器与配置） | STM32G0 外设/寄存器速查表：电机电流采样（寄存器与配置）（STM32G071RBT6 · R04-007） |
| [r04-stm32-g0-periph-008.md](./r04-stm32-g0-periph-008.md) | 外设/寄存器 | stm32-g0 | 电机/执行器：限位开关与急停输入（寄存器与配置） | STM32G0 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（STM32G0B1RET6 · R04-008） |
| [r04-stm32-g0-wiring-001.md](./r04-stm32-g0-wiring-001.md) | 模块接线 | stm32-g0 | 电源/低功耗：复位与上电时序（接线与保护） | STM32G0 模块接线速查表：复位与上电时序（接线与保护）（STM32G030F6P6 · R04-001） |
| [r04-stm32-g0-wiring-002.md](./r04-stm32-g0-wiring-002.md) | 模块接线 | stm32-g0 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | STM32G0 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（STM32G071RBT6 · R04-002） |
| [r04-stm32-g0-wiring-003.md](./r04-stm32-g0-wiring-003.md) | 模块接线 | stm32-g0 | 电源/低功耗：低功耗模式与唤醒（接线与保护） | STM32G0 模块接线速查表：低功耗模式与唤醒（接线与保护）（STM32G0B1RET6 · R04-003） |
| [r04-stm32-g0-wiring-004.md](./r04-stm32-g0-wiring-004.md) | 模块接线 | stm32-g0 | 电源/低功耗：核心电压与电源域（接线与保护） | STM32G0 模块接线速查表：核心电压与电源域（接线与保护）（Nucleo-G071RB · R04-004） |
| [r04-stm32-g0-wiring-005.md](./r04-stm32-g0-wiring-005.md) | 模块接线 | stm32-g0 | 电源/低功耗：电流采样与功耗测量（接线与保护） | STM32G0 模块接线速查表：电流采样与功耗测量（接线与保护）（STM32G031K8T6 · R04-005） |
| [r04-stm32-g0-toolchain-001.md](./r04-stm32-g0-toolchain-001.md) | 工具链命令 | stm32-g0 | 电机/执行器：步进电机脉冲与方向（命令与验证） | STM32G0 工具链命令速查表：步进电机脉冲与方向（命令与验证）（STM32G030F6P6 · R04-001） |
| [r04-stm32-g0-toolchain-002.md](./r04-stm32-g0-toolchain-002.md) | 工具链命令 | stm32-g0 | 电机/执行器：编码器 A/B 相输入（命令与验证） | STM32G0 工具链命令速查表：编码器 A/B 相输入（命令与验证）（STM32G071RBT6 · R04-002） |
| [r04-stm32-g0-toolchain-003.md](./r04-stm32-g0-toolchain-003.md) | 工具链命令 | stm32-g0 | 电机/执行器：电机电流采样（命令与验证） | STM32G0 工具链命令速查表：电机电流采样（命令与验证）（STM32G0B1RET6 · R04-003） |
| [r04-stm32-g0-toolchain-004.md](./r04-stm32-g0-toolchain-004.md) | 工具链命令 | stm32-g0 | 电机/执行器：限位开关与急停输入（命令与验证） | STM32G0 工具链命令速查表：限位开关与急停输入（命令与验证）（Nucleo-G071RB · R04-004） |
| [r04-stm32-g0-toolchain-005.md](./r04-stm32-g0-toolchain-005.md) | 工具链命令 | stm32-g0 | 电机/执行器：舵机供电与 PWM（命令与验证） | STM32G0 工具链命令速查表：舵机供电与 PWM（命令与验证）（STM32G031K8T6 · R04-005） |
| [r04-stm32-g0-toolchain-006.md](./r04-stm32-g0-toolchain-006.md) | 工具链命令 | stm32-g0 | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | STM32G0 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（STM32G030F6P6 · R04-006） |
| [r04-stm32-g0-error-001.md](./r04-stm32-g0-error-001.md) | 错误码 | stm32-g0 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | STM32G0 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32G030F6P6 · R04-001） |
| [r04-stm32-g0-error-002.md](./r04-stm32-g0-error-002.md) | 错误码 | stm32-g0 | 电池/充电管理：NTC 温度采样（定位与恢复） | STM32G0 错误码速查表：NTC 温度采样（定位与恢复）（STM32G071RBT6 · R04-002） |
| [r04-stm32-g0-error-003.md](./r04-stm32-g0-error-003.md) | 错误码 | stm32-g0 | 电池/充电管理：欠压与过流保护（定位与恢复） | STM32G0 错误码速查表：欠压与过流保护（定位与恢复）（STM32G0B1RET6 · R04-003） |
| [r04-stm32-g0-error-004.md](./r04-stm32-g0-error-004.md) | 错误码 | stm32-g0 | 电池/充电管理：电池保护板与均衡（定位与恢复） | STM32G0 错误码速查表：电池保护板与均衡（定位与恢复）（Nucleo-G071RB · R04-004） |
| [r04-stm32-g0-error-005.md](./r04-stm32-g0-error-005.md) | 错误码 | stm32-g0 | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | STM32G0 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（STM32G031K8T6 · R04-005） |
| [r04-stm32-g0-api-001.md](./r04-stm32-g0-api-001.md) | API 对照 | stm32-g0 | 电源/低功耗：复位与上电时序（API 与寄存器） | STM32G0 API 对照速查表：复位与上电时序（API 与寄存器）（STM32G030F6P6 · R04-001） |
| [r04-stm32-g0-api-002.md](./r04-stm32-g0-api-002.md) | API 对照 | stm32-g0 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | STM32G0 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32G071RBT6 · R04-002） |
| [r04-stm32-g0-api-003.md](./r04-stm32-g0-api-003.md) | API 对照 | stm32-g0 | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | STM32G0 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32G0B1RET6 · R04-003） |
| [r04-stm32-g0-api-004.md](./r04-stm32-g0-api-004.md) | API 对照 | stm32-g0 | 电源/低功耗：核心电压与电源域（API 与寄存器） | STM32G0 API 对照速查表：核心电压与电源域（API 与寄存器）（Nucleo-G071RB · R04-004） |
| [r04-stm32-g0-api-005.md](./r04-stm32-g0-api-005.md) | API 对照 | stm32-g0 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | STM32G0 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32G031K8T6 · R04-005） |
| [r04-stm32-g0-porting-001.md](./r04-stm32-g0-porting-001.md) | 移植/验证 | stm32-g0 | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | STM32G0 移植/验证速查表：从 STM32F1 迁到 STM32G0——ADC 噪声滤波与平均值（迁移与回归）（STM32F1 → STM32G0 · R04-001） |
| [r04-stm32-g0-porting-002.md](./r04-stm32-g0-porting-002.md) | 移植/验证 | stm32-g0 | ADC/模拟采样：ADC 过压保护与误差预算（迁移与回归） | STM32G0 移植/验证速查表：从 STM32WB/WL 迁到 STM32G0——ADC 过压保护与误差预算（迁移与回归）（STM32WB/WL → STM32G0 · R04-002） |
| [r04-stm32-g0-porting-003.md](./r04-stm32-g0-porting-003.md) | 移植/验证 | stm32-g0 | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | STM32G0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G0——PWM 定时器与输出通道（迁移与回归）（STM32L4/L4+ → STM32G0 · R04-003） |
| [r04-stm32-g4-pinout-001.md](./r04-stm32-g4-pinout-001.md) | 引脚映射 | stm32-g4 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | STM32G4 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STM32G431CBU6 · R04-001） |
| [r04-stm32-g4-pinout-002.md](./r04-stm32-g4-pinout-002.md) | 引脚映射 | stm32-g4 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | STM32G4 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（STM32G474RET6 · R04-002） |
| [r04-stm32-g4-pinout-003.md](./r04-stm32-g4-pinout-003.md) | 引脚映射 | stm32-g4 | 电机/执行器：电机电流采样（引脚与电气） | STM32G4 引脚映射速查表：电机电流采样（引脚与电气）（STM32G474QET6 · R04-003） |
| [r04-stm32-g4-pinout-004.md](./r04-stm32-g4-pinout-004.md) | 引脚映射 | stm32-g4 | 电机/执行器：限位开关与急停输入（引脚与电气） | STM32G4 引脚映射速查表：限位开关与急停输入（引脚与电气）（Nucleo-G474RE · R04-004） |
| [r04-stm32-g4-pinout-005.md](./r04-stm32-g4-pinout-005.md) | 引脚映射 | stm32-g4 | 电机/执行器：舵机供电与 PWM（引脚与电气） | STM32G4 引脚映射速查表：舵机供电与 PWM（引脚与电气）（STM32G431RBT6 · R04-005） |
| [r04-stm32-g4-pinout-006.md](./r04-stm32-g4-pinout-006.md) | 引脚映射 | stm32-g4 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | STM32G4 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STM32G431CBU6 · R04-006） |
| [r04-stm32-g4-pinout-007.md](./r04-stm32-g4-pinout-007.md) | 引脚映射 | stm32-g4 | 电池/充电管理：电池电压采样与分压（引脚与电气） | STM32G4 引脚映射速查表：电池电压采样与分压（引脚与电气）（STM32G474RET6 · R04-007） |
| [r04-stm32-g4-pinout-008.md](./r04-stm32-g4-pinout-008.md) | 引脚映射 | stm32-g4 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | STM32G4 引脚映射速查表：充电芯片使能与状态（引脚与电气）（STM32G474QET6 · R04-008） |
| [r04-stm32-g4-pinout-009.md](./r04-stm32-g4-pinout-009.md) | 引脚映射 | stm32-g4 | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | STM32G4 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Nucleo-G474RE · R04-009） |
| [r04-stm32-g4-pinout-010.md](./r04-stm32-g4-pinout-010.md) | 引脚映射 | stm32-g4 | 电池/充电管理：NTC 温度采样（引脚与电气） | STM32G4 引脚映射速查表：NTC 温度采样（引脚与电气）（STM32G431RBT6 · R04-010） |
| [r04-stm32-g4-periph-001.md](./r04-stm32-g4-periph-001.md) | 外设/寄存器 | stm32-g4 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | STM32G4 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（STM32G431CBU6 · R04-001） |
| [r04-stm32-g4-periph-002.md](./r04-stm32-g4-periph-002.md) | 外设/寄存器 | stm32-g4 | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | STM32G4 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（STM32G474RET6 · R04-002） |
| [r04-stm32-g4-periph-003.md](./r04-stm32-g4-periph-003.md) | 外设/寄存器 | stm32-g4 | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | STM32G4 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（STM32G474QET6 · R04-003） |
| [r04-stm32-g4-periph-004.md](./r04-stm32-g4-periph-004.md) | 外设/寄存器 | stm32-g4 | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | STM32G4 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（Nucleo-G474RE · R04-004） |
| [r04-stm32-g4-periph-005.md](./r04-stm32-g4-periph-005.md) | 外设/寄存器 | stm32-g4 | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | STM32G4 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（STM32G431RBT6 · R04-005） |
| [r04-stm32-g4-periph-006.md](./r04-stm32-g4-periph-006.md) | 外设/寄存器 | stm32-g4 | ADC/模拟采样：ADC 多通道扫描与 DMA（寄存器与配置） | STM32G4 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（STM32G431CBU6 · R04-006） |
| [r04-stm32-g4-periph-007.md](./r04-stm32-g4-periph-007.md) | 外设/寄存器 | stm32-g4 | ADC/模拟采样：ADC 校准与线性化（寄存器与配置） | STM32G4 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（STM32G474RET6 · R04-007） |
| [r04-stm32-g4-periph-008.md](./r04-stm32-g4-periph-008.md) | 外设/寄存器 | stm32-g4 | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | STM32G4 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（STM32G474QET6 · R04-008） |
| [r04-stm32-g4-periph-009.md](./r04-stm32-g4-periph-009.md) | 外设/寄存器 | stm32-g4 | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | STM32G4 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（Nucleo-G474RE · R04-009） |
| [r04-stm32-g4-periph-010.md](./r04-stm32-g4-periph-010.md) | 外设/寄存器 | stm32-g4 | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | STM32G4 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（STM32G431RBT6 · R04-010） |
| [r04-stm32-g4-wiring-001.md](./r04-stm32-g4-wiring-001.md) | 模块接线 | stm32-g4 | 电池/充电管理：电池电压采样与分压（接线与保护） | STM32G4 模块接线速查表：电池电压采样与分压（接线与保护）（STM32G431CBU6 · R04-001） |
| [r04-stm32-g4-wiring-002.md](./r04-stm32-g4-wiring-002.md) | 模块接线 | stm32-g4 | 电池/充电管理：充电芯片使能与状态（接线与保护） | STM32G4 模块接线速查表：充电芯片使能与状态（接线与保护）（STM32G474RET6 · R04-002） |
| [r04-stm32-g4-wiring-003.md](./r04-stm32-g4-wiring-003.md) | 模块接线 | stm32-g4 | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | STM32G4 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（STM32G474QET6 · R04-003） |
| [r04-stm32-g4-wiring-004.md](./r04-stm32-g4-wiring-004.md) | 模块接线 | stm32-g4 | 电池/充电管理：NTC 温度采样（接线与保护） | STM32G4 模块接线速查表：NTC 温度采样（接线与保护）（Nucleo-G474RE · R04-004） |
| [r04-stm32-g4-wiring-005.md](./r04-stm32-g4-wiring-005.md) | 模块接线 | stm32-g4 | 电池/充电管理：欠压与过流保护（接线与保护） | STM32G4 模块接线速查表：欠压与过流保护（接线与保护）（STM32G431RBT6 · R04-005） |
| [r04-stm32-g4-wiring-006.md](./r04-stm32-g4-wiring-006.md) | 模块接线 | stm32-g4 | 电池/充电管理：电池保护板与均衡（接线与保护） | STM32G4 模块接线速查表：电池保护板与均衡（接线与保护）（STM32G431CBU6 · R04-006） |
| [r04-stm32-g4-toolchain-001.md](./r04-stm32-g4-toolchain-001.md) | 工具链命令 | stm32-g4 | ADC/模拟采样：ADC 分压采样与量程换算（命令与验证） | STM32G4 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（STM32G431CBU6 · R04-001） |
| [r04-stm32-g4-toolchain-002.md](./r04-stm32-g4-toolchain-002.md) | 工具链命令 | stm32-g4 | ADC/模拟采样：ADC 多通道扫描与 DMA（命令与验证） | STM32G4 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（STM32G474RET6 · R04-002） |
| [r04-stm32-g4-toolchain-003.md](./r04-stm32-g4-toolchain-003.md) | 工具链命令 | stm32-g4 | ADC/模拟采样：ADC 校准与线性化（命令与验证） | STM32G4 工具链命令速查表：ADC 校准与线性化（命令与验证）（STM32G474QET6 · R04-003） |
| [r04-stm32-g4-toolchain-004.md](./r04-stm32-g4-toolchain-004.md) | 工具链命令 | stm32-g4 | ADC/模拟采样：ADC 噪声滤波与平均值（命令与验证） | STM32G4 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（Nucleo-G474RE · R04-004） |
| [r04-stm32-g4-toolchain-005.md](./r04-stm32-g4-toolchain-005.md) | 工具链命令 | stm32-g4 | ADC/模拟采样：ADC 过压保护与误差预算（命令与验证） | STM32G4 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（STM32G431RBT6 · R04-005） |
| [r04-stm32-g4-toolchain-006.md](./r04-stm32-g4-toolchain-006.md) | 工具链命令 | stm32-g4 | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | STM32G4 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（STM32G431CBU6 · R04-006） |
| [r04-stm32-g4-toolchain-007.md](./r04-stm32-g4-toolchain-007.md) | 工具链命令 | stm32-g4 | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | STM32G4 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（STM32G474RET6 · R04-007） |
| [r04-stm32-g4-error-001.md](./r04-stm32-g4-error-001.md) | 错误码 | stm32-g4 | 电源/低功耗：核心电压与电源域（定位与恢复） | STM32G4 错误码速查表：核心电压与电源域（定位与恢复）（STM32G431CBU6 · R04-001） |
| [r04-stm32-g4-error-002.md](./r04-stm32-g4-error-002.md) | 错误码 | stm32-g4 | 电源/低功耗：电流采样与功耗测量（定位与恢复） | STM32G4 错误码速查表：电流采样与功耗测量（定位与恢复）（STM32G474RET6 · R04-002） |
| [r04-stm32-g4-error-003.md](./r04-stm32-g4-error-003.md) | 错误码 | stm32-g4 | 电源/低功耗：保险丝与反接保护（定位与恢复） | STM32G4 错误码速查表：保险丝与反接保护（定位与恢复）（STM32G474QET6 · R04-003） |
| [r04-stm32-g4-error-004.md](./r04-stm32-g4-error-004.md) | 错误码 | stm32-g4 | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | STM32G4 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（Nucleo-G474RE · R04-004） |
| [r04-stm32-g4-error-005.md](./r04-stm32-g4-error-005.md) | 错误码 | stm32-g4 | 电机/执行器：H 桥互补 PWM 与死区（定位与恢复） | STM32G4 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（STM32G431RBT6 · R04-005） |
| [r04-stm32-g4-error-006.md](./r04-stm32-g4-error-006.md) | 错误码 | stm32-g4 | 电机/执行器：步进电机脉冲与方向（定位与恢复） | STM32G4 错误码速查表：步进电机脉冲与方向（定位与恢复）（STM32G431CBU6 · R04-006） |
| [r04-stm32-g4-error-007.md](./r04-stm32-g4-error-007.md) | 错误码 | stm32-g4 | 电机/执行器：编码器 A/B 相输入（定位与恢复） | STM32G4 错误码速查表：编码器 A/B 相输入（定位与恢复）（STM32G474RET6 · R04-007） |
| [r04-stm32-g4-api-001.md](./r04-stm32-g4-api-001.md) | API 对照 | stm32-g4 | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | STM32G4 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32G431CBU6 · R04-001） |
| [r04-stm32-g4-api-002.md](./r04-stm32-g4-api-002.md) | API 对照 | stm32-g4 | 电源/低功耗：核心电压与电源域（API 与寄存器） | STM32G4 API 对照速查表：核心电压与电源域（API 与寄存器）（STM32G474RET6 · R04-002） |
| [r04-stm32-g4-api-003.md](./r04-stm32-g4-api-003.md) | API 对照 | stm32-g4 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | STM32G4 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32G474QET6 · R04-003） |
| [r04-stm32-g4-api-004.md](./r04-stm32-g4-api-004.md) | API 对照 | stm32-g4 | 电源/低功耗：保险丝与反接保护（API 与寄存器） | STM32G4 API 对照速查表：保险丝与反接保护（API 与寄存器）（Nucleo-G474RE · R04-004） |
| [r04-stm32-g4-api-005.md](./r04-stm32-g4-api-005.md) | API 对照 | stm32-g4 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | STM32G4 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32G431RBT6 · R04-005） |
| [r04-stm32-g4-api-006.md](./r04-stm32-g4-api-006.md) | API 对照 | stm32-g4 | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | STM32G4 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（STM32G431CBU6 · R04-006） |
| [r04-stm32-g4-porting-001.md](./r04-stm32-g4-porting-001.md) | 移植/验证 | stm32-g4 | PWM/定时输出：PWM 互补输出与死区（迁移与回归） | STM32G4 移植/验证速查表：从 STM32G0 迁到 STM32G4——PWM 互补输出与死区（迁移与回归）（STM32G0 → STM32G4 · R04-001） |
| [r04-stm32-g4-porting-002.md](./r04-stm32-g4-porting-002.md) | 移植/验证 | stm32-g4 | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | STM32G4 移植/验证速查表：从 STM32U0/U5 迁到 STM32G4——PWM 舵机 50Hz 控制（迁移与回归）（STM32U0/U5 → STM32G4 · R04-002） |
| [r04-stm32-g4-porting-003.md](./r04-stm32-g4-porting-003.md) | 移植/验证 | stm32-g4 | PWM/定时输出：PWM 调光与限流（迁移与回归） | STM32G4 移植/验证速查表：从 STM32F2 迁到 STM32G4——PWM 调光与限流（迁移与回归）（STM32F2 → STM32G4 · R04-003） |
| [r04-stm32-g4-porting-004.md](./r04-stm32-g4-porting-004.md) | 移植/验证 | stm32-g4 | PWM/定时输出：PWM 输入捕获与编码器（迁移与回归） | STM32G4 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G4——PWM 输入捕获与编码器（迁移与回归）（STM32L4/L4+ → STM32G4 · R04-004） |
| [r04-stm32-h5-pinout-001.md](./r04-stm32-h5-pinout-001.md) | 引脚映射 | stm32-h5 | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | STM32H5 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（STM32H563ZIT6 · R04-001） |
| [r04-stm32-h5-pinout-002.md](./r04-stm32-h5-pinout-002.md) | 引脚映射 | stm32-h5 | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | STM32H5 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（STM32H503CBT6 · R04-002） |
| [r04-stm32-h5-pinout-003.md](./r04-stm32-h5-pinout-003.md) | 引脚映射 | stm32-h5 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | STM32H5 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（STM32H562RGT6 · R04-003） |
| [r04-stm32-h5-pinout-004.md](./r04-stm32-h5-pinout-004.md) | 引脚映射 | stm32-h5 | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | STM32H5 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（Nucleo-H563ZI · R04-004） |
| [r04-stm32-h5-pinout-005.md](./r04-stm32-h5-pinout-005.md) | 引脚映射 | stm32-h5 | PWM/定时输出：PWM 调光与限流（引脚与电气） | STM32H5 引脚映射速查表：PWM 调光与限流（引脚与电气）（STM32H533RET6 · R04-005） |
| [r04-stm32-h5-pinout-006.md](./r04-stm32-h5-pinout-006.md) | 引脚映射 | stm32-h5 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | STM32H5 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（STM32H563ZIT6 · R04-006） |
| [r04-stm32-h5-pinout-007.md](./r04-stm32-h5-pinout-007.md) | 引脚映射 | stm32-h5 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | STM32H5 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（STM32H503CBT6 · R04-007） |
| [r04-stm32-h5-periph-001.md](./r04-stm32-h5-periph-001.md) | 外设/寄存器 | stm32-h5 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | STM32H5 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STM32H563ZIT6 · R04-001） |
| [r04-stm32-h5-periph-002.md](./r04-stm32-h5-periph-002.md) | 外设/寄存器 | stm32-h5 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | STM32H5 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（STM32H503CBT6 · R04-002） |
| [r04-stm32-h5-periph-003.md](./r04-stm32-h5-periph-003.md) | 外设/寄存器 | stm32-h5 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | STM32H5 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32H562RGT6 · R04-003） |
| [r04-stm32-h5-periph-004.md](./r04-stm32-h5-periph-004.md) | 外设/寄存器 | stm32-h5 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | STM32H5 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Nucleo-H563ZI · R04-004） |
| [r04-stm32-h5-periph-005.md](./r04-stm32-h5-periph-005.md) | 外设/寄存器 | stm32-h5 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | STM32H5 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32H533RET6 · R04-005） |
| [r04-stm32-h5-periph-006.md](./r04-stm32-h5-periph-006.md) | 外设/寄存器 | stm32-h5 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | STM32H5 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（STM32H563ZIT6 · R04-006） |
| [r04-stm32-h5-periph-007.md](./r04-stm32-h5-periph-007.md) | 外设/寄存器 | stm32-h5 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | STM32H5 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（STM32H503CBT6 · R04-007） |
| [r04-stm32-h5-wiring-001.md](./r04-stm32-h5-wiring-001.md) | 模块接线 | stm32-h5 | 电池/充电管理：欠压与过流保护（接线与保护） | STM32H5 模块接线速查表：欠压与过流保护（接线与保护）（STM32H563ZIT6 · R04-001） |
| [r04-stm32-h5-wiring-002.md](./r04-stm32-h5-wiring-002.md) | 模块接线 | stm32-h5 | 电池/充电管理：电池保护板与均衡（接线与保护） | STM32H5 模块接线速查表：电池保护板与均衡（接线与保护）（STM32H503CBT6 · R04-002） |
| [r04-stm32-h5-wiring-003.md](./r04-stm32-h5-wiring-003.md) | 模块接线 | stm32-h5 | 电池/充电管理：电源路径与 USB 电池切换（接线与保护） | STM32H5 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（STM32H562RGT6 · R04-003） |
| [r04-stm32-h5-wiring-004.md](./r04-stm32-h5-wiring-004.md) | 模块接线 | stm32-h5 | 电池/充电管理：低功耗续航与休眠（接线与保护） | STM32H5 模块接线速查表：低功耗续航与休眠（接线与保护）（Nucleo-H563ZI · R04-004） |
| [r04-stm32-h5-toolchain-001.md](./r04-stm32-h5-toolchain-001.md) | 工具链命令 | stm32-h5 | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | STM32H5 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（STM32H563ZIT6 · R04-001） |
| [r04-stm32-h5-toolchain-002.md](./r04-stm32-h5-toolchain-002.md) | 工具链命令 | stm32-h5 | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | STM32H5 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（STM32H503CBT6 · R04-002） |
| [r04-stm32-h5-toolchain-003.md](./r04-stm32-h5-toolchain-003.md) | 工具链命令 | stm32-h5 | PWM/定时输出：PWM 互补输出与死区（命令与验证） | STM32H5 工具链命令速查表：PWM 互补输出与死区（命令与验证）（STM32H562RGT6 · R04-003） |
| [r04-stm32-h5-toolchain-004.md](./r04-stm32-h5-toolchain-004.md) | 工具链命令 | stm32-h5 | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | STM32H5 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Nucleo-H563ZI · R04-004） |
| [r04-stm32-h5-toolchain-005.md](./r04-stm32-h5-toolchain-005.md) | 工具链命令 | stm32-h5 | PWM/定时输出：PWM 调光与限流（命令与验证） | STM32H5 工具链命令速查表：PWM 调光与限流（命令与验证）（STM32H533RET6 · R04-005） |
| [r04-stm32-h5-error-001.md](./r04-stm32-h5-error-001.md) | 错误码 | stm32-h5 | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | STM32H5 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32H563ZIT6 · R04-001） |
| [r04-stm32-h5-error-002.md](./r04-stm32-h5-error-002.md) | 错误码 | stm32-h5 | 电池/充电管理：电池电压采样与分压（定位与恢复） | STM32H5 错误码速查表：电池电压采样与分压（定位与恢复）（STM32H503CBT6 · R04-002） |
| [r04-stm32-h5-error-003.md](./r04-stm32-h5-error-003.md) | 错误码 | stm32-h5 | 电池/充电管理：充电芯片使能与状态（定位与恢复） | STM32H5 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32H562RGT6 · R04-003） |
| [r04-stm32-h5-error-004.md](./r04-stm32-h5-error-004.md) | 错误码 | stm32-h5 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | STM32H5 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（Nucleo-H563ZI · R04-004） |
| [r04-stm32-h5-api-001.md](./r04-stm32-h5-api-001.md) | API 对照 | stm32-h5 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | STM32H5 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32H563ZIT6 · R04-001） |
| [r04-stm32-h5-api-002.md](./r04-stm32-h5-api-002.md) | API 对照 | stm32-h5 | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | STM32H5 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（STM32H503CBT6 · R04-002） |
| [r04-stm32-h5-api-003.md](./r04-stm32-h5-api-003.md) | API 对照 | stm32-h5 | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | STM32H5 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32H562RGT6 · R04-003） |
| [r04-stm32-h5-api-004.md](./r04-stm32-h5-api-004.md) | API 对照 | stm32-h5 | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | STM32H5 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Nucleo-H563ZI · R04-004） |
| [r04-stm32-h5-api-005.md](./r04-stm32-h5-api-005.md) | API 对照 | stm32-h5 | 电机/执行器：电机电流采样（API 与寄存器） | STM32H5 API 对照速查表：电机电流采样（API 与寄存器）（STM32H533RET6 · R04-005） |
| [r04-stm32-h5-porting-001.md](./r04-stm32-h5-porting-001.md) | 移植/验证 | stm32-h5 | 电池/充电管理：欠压与过流保护（迁移与回归） | STM32H5 移植/验证速查表：从 STM32F2 迁到 STM32H5——欠压与过流保护（迁移与回归）（STM32F2 → STM32H5 · R04-001） |
| [r04-stm32-h5-porting-002.md](./r04-stm32-h5-porting-002.md) | 移植/验证 | stm32-h5 | 电池/充电管理：电池保护板与均衡（迁移与回归） | STM32H5 移植/验证速查表：从 STM32F4 迁到 STM32H5——电池保护板与均衡（迁移与回归）（STM32F4 → STM32H5 · R04-002） |
| [r04-stm32-h5-porting-003.md](./r04-stm32-h5-porting-003.md) | 移植/验证 | stm32-h5 | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | STM32H5 移植/验证速查表：从 STM32WB/WL 迁到 STM32H5——电源路径与 USB 电池切换（迁移与回归）（STM32WB/WL → STM32H5 · R04-003） |
| [r04-stm32-h7-pinout-001.md](./r04-stm32-h7-pinout-001.md) | 引脚映射 | stm32-h7 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | STM32H7 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（STM32H743ZIT6 · R04-001） |
| [r04-stm32-h7-pinout-002.md](./r04-stm32-h7-pinout-002.md) | 引脚映射 | stm32-h7 | 电源/低功耗：主电源输入与稳压（引脚与电气） | STM32H7 引脚映射速查表：主电源输入与稳压（引脚与电气）（STM32H750VBT6 · R04-002） |
| [r04-stm32-h7-pinout-003.md](./r04-stm32-h7-pinout-003.md) | 引脚映射 | stm32-h7 | 电源/低功耗：电源去耦与地回流（引脚与电气） | STM32H7 引脚映射速查表：电源去耦与地回流（引脚与电气）（STM32H723ZGT6 · R04-003） |
| [r04-stm32-h7-pinout-004.md](./r04-stm32-h7-pinout-004.md) | 引脚映射 | stm32-h7 | 电源/低功耗：复位与上电时序（引脚与电气） | STM32H7 引脚映射速查表：复位与上电时序（引脚与电气）（Nucleo-H743ZI2 · R04-004） |
| [r04-stm32-h7-pinout-005.md](./r04-stm32-h7-pinout-005.md) | 引脚映射 | stm32-h7 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | STM32H7 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（STM32H745ZIT6（双核） · R04-005） |
| [r04-stm32-h7-pinout-006.md](./r04-stm32-h7-pinout-006.md) | 引脚映射 | stm32-h7 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | STM32H7 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（STM32H743ZIT6 · R04-006） |
| [r04-stm32-h7-pinout-007.md](./r04-stm32-h7-pinout-007.md) | 引脚映射 | stm32-h7 | 电源/低功耗：核心电压与电源域（引脚与电气） | STM32H7 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32H750VBT6 · R04-007） |
| [r04-stm32-h7-pinout-008.md](./r04-stm32-h7-pinout-008.md) | 引脚映射 | stm32-h7 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | STM32H7 引脚映射速查表：电流采样与功耗测量（引脚与电气）（STM32H723ZGT6 · R04-008） |
| [r04-stm32-h7-pinout-009.md](./r04-stm32-h7-pinout-009.md) | 引脚映射 | stm32-h7 | 电源/低功耗：保险丝与反接保护（引脚与电气） | STM32H7 引脚映射速查表：保险丝与反接保护（引脚与电气）（Nucleo-H743ZI2 · R04-009） |
| [r04-stm32-h7-pinout-010.md](./r04-stm32-h7-pinout-010.md) | 引脚映射 | stm32-h7 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | STM32H7 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STM32H745ZIT6（双核） · R04-010） |
| [r04-stm32-h7-pinout-011.md](./r04-stm32-h7-pinout-011.md) | 引脚映射 | stm32-h7 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | STM32H7 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STM32H743ZIT6 · R04-011） |
| [r04-stm32-h7-periph-001.md](./r04-stm32-h7-periph-001.md) | 外设/寄存器 | stm32-h7 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | STM32H7 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（STM32H743ZIT6 · R04-001） |
| [r04-stm32-h7-periph-002.md](./r04-stm32-h7-periph-002.md) | 外设/寄存器 | stm32-h7 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | STM32H7 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32H750VBT6 · R04-002） |
| [r04-stm32-h7-periph-003.md](./r04-stm32-h7-periph-003.md) | 外设/寄存器 | stm32-h7 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | STM32H7 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（STM32H723ZGT6 · R04-003） |
| [r04-stm32-h7-periph-004.md](./r04-stm32-h7-periph-004.md) | 外设/寄存器 | stm32-h7 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | STM32H7 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（Nucleo-H743ZI2 · R04-004） |
| [r04-stm32-h7-periph-005.md](./r04-stm32-h7-periph-005.md) | 外设/寄存器 | stm32-h7 | 电源/低功耗：复位与上电时序（寄存器与配置） | STM32H7 外设/寄存器速查表：复位与上电时序（寄存器与配置）（STM32H745ZIT6（双核） · R04-005） |
| [r04-stm32-h7-periph-006.md](./r04-stm32-h7-periph-006.md) | 外设/寄存器 | stm32-h7 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | STM32H7 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（STM32H743ZIT6 · R04-006） |
| [r04-stm32-h7-periph-007.md](./r04-stm32-h7-periph-007.md) | 外设/寄存器 | stm32-h7 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | STM32H7 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（STM32H750VBT6 · R04-007） |
| [r04-stm32-h7-periph-008.md](./r04-stm32-h7-periph-008.md) | 外设/寄存器 | stm32-h7 | 电源/低功耗：核心电压与电源域（寄存器与配置） | STM32H7 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（STM32H723ZGT6 · R04-008） |
| [r04-stm32-h7-periph-009.md](./r04-stm32-h7-periph-009.md) | 外设/寄存器 | stm32-h7 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | STM32H7 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（Nucleo-H743ZI2 · R04-009） |
| [r04-stm32-h7-periph-010.md](./r04-stm32-h7-periph-010.md) | 外设/寄存器 | stm32-h7 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | STM32H7 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（STM32H745ZIT6（双核） · R04-010） |
| [r04-stm32-h7-periph-011.md](./r04-stm32-h7-periph-011.md) | 外设/寄存器 | stm32-h7 | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | STM32H7 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（STM32H743ZIT6 · R04-011） |
| [r04-stm32-h7-wiring-001.md](./r04-stm32-h7-wiring-001.md) | 模块接线 | stm32-h7 | 电源/低功耗：保险丝与反接保护（接线与保护） | STM32H7 模块接线速查表：保险丝与反接保护（接线与保护）（STM32H743ZIT6 · R04-001） |
| [r04-stm32-h7-wiring-002.md](./r04-stm32-h7-wiring-002.md) | 模块接线 | stm32-h7 | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | STM32H7 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（STM32H750VBT6 · R04-002） |
| [r04-stm32-h7-wiring-003.md](./r04-stm32-h7-wiring-003.md) | 模块接线 | stm32-h7 | 电机/执行器：H 桥互补 PWM 与死区（接线与保护） | STM32H7 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（STM32H723ZGT6 · R04-003） |
| [r04-stm32-h7-wiring-004.md](./r04-stm32-h7-wiring-004.md) | 模块接线 | stm32-h7 | 电机/执行器：步进电机脉冲与方向（接线与保护） | STM32H7 模块接线速查表：步进电机脉冲与方向（接线与保护）（Nucleo-H743ZI2 · R04-004） |
| [r04-stm32-h7-wiring-005.md](./r04-stm32-h7-wiring-005.md) | 模块接线 | stm32-h7 | 电机/执行器：编码器 A/B 相输入（接线与保护） | STM32H7 模块接线速查表：编码器 A/B 相输入（接线与保护）（STM32H745ZIT6（双核） · R04-005） |
| [r04-stm32-h7-wiring-006.md](./r04-stm32-h7-wiring-006.md) | 模块接线 | stm32-h7 | 电机/执行器：电机电流采样（接线与保护） | STM32H7 模块接线速查表：电机电流采样（接线与保护）（STM32H743ZIT6 · R04-006） |
| [r04-stm32-h7-toolchain-001.md](./r04-stm32-h7-toolchain-001.md) | 工具链命令 | stm32-h7 | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | STM32H7 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（STM32H743ZIT6 · R04-001） |
| [r04-stm32-h7-toolchain-002.md](./r04-stm32-h7-toolchain-002.md) | 工具链命令 | stm32-h7 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | STM32H7 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（STM32H750VBT6 · R04-002） |
| [r04-stm32-h7-toolchain-003.md](./r04-stm32-h7-toolchain-003.md) | 工具链命令 | stm32-h7 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | STM32H7 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（STM32H723ZGT6 · R04-003） |
| [r04-stm32-h7-toolchain-004.md](./r04-stm32-h7-toolchain-004.md) | 工具链命令 | stm32-h7 | 电源/低功耗：主电源输入与稳压（命令与验证） | STM32H7 工具链命令速查表：主电源输入与稳压（命令与验证）（Nucleo-H743ZI2 · R04-004） |
| [r04-stm32-h7-toolchain-005.md](./r04-stm32-h7-toolchain-005.md) | 工具链命令 | stm32-h7 | 电源/低功耗：电源去耦与地回流（命令与验证） | STM32H7 工具链命令速查表：电源去耦与地回流（命令与验证）（STM32H745ZIT6（双核） · R04-005） |
| [r04-stm32-h7-toolchain-006.md](./r04-stm32-h7-toolchain-006.md) | 工具链命令 | stm32-h7 | 电源/低功耗：复位与上电时序（命令与验证） | STM32H7 工具链命令速查表：复位与上电时序（命令与验证）（STM32H743ZIT6 · R04-006） |
| [r04-stm32-h7-toolchain-007.md](./r04-stm32-h7-toolchain-007.md) | 工具链命令 | stm32-h7 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | STM32H7 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（STM32H750VBT6 · R04-007） |
| [r04-stm32-h7-toolchain-008.md](./r04-stm32-h7-toolchain-008.md) | 工具链命令 | stm32-h7 | 电源/低功耗：低功耗模式与唤醒（命令与验证） | STM32H7 工具链命令速查表：低功耗模式与唤醒（命令与验证）（STM32H723ZGT6 · R04-008） |
| [r04-stm32-h7-error-001.md](./r04-stm32-h7-error-001.md) | 错误码 | stm32-h7 | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | STM32H7 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（STM32H743ZIT6 · R04-001） |
| [r04-stm32-h7-error-002.md](./r04-stm32-h7-error-002.md) | 错误码 | stm32-h7 | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | STM32H7 错误码速查表：ADC 校准与线性化（定位与恢复）（STM32H750VBT6 · R04-002） |
| [r04-stm32-h7-error-003.md](./r04-stm32-h7-error-003.md) | 错误码 | stm32-h7 | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | STM32H7 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（STM32H723ZGT6 · R04-003） |
| [r04-stm32-h7-error-004.md](./r04-stm32-h7-error-004.md) | 错误码 | stm32-h7 | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | STM32H7 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（Nucleo-H743ZI2 · R04-004） |
| [r04-stm32-h7-error-005.md](./r04-stm32-h7-error-005.md) | 错误码 | stm32-h7 | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | STM32H7 错误码速查表：PWM 定时器与输出通道（定位与恢复）（STM32H745ZIT6（双核） · R04-005） |
| [r04-stm32-h7-error-006.md](./r04-stm32-h7-error-006.md) | 错误码 | stm32-h7 | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | STM32H7 错误码速查表：PWM 频率与占空比计算（定位与恢复）（STM32H743ZIT6 · R04-006） |
| [r04-stm32-h7-error-007.md](./r04-stm32-h7-error-007.md) | 错误码 | stm32-h7 | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | STM32H7 错误码速查表：PWM 互补输出与死区（定位与恢复）（STM32H750VBT6 · R04-007） |
| [r04-stm32-h7-api-001.md](./r04-stm32-h7-api-001.md) | API 对照 | stm32-h7 | ADC/模拟采样：ADC 分压采样与量程换算（API 与寄存器） | STM32H7 API 对照速查表：ADC 分压采样与量程换算（API 与寄存器）（STM32H743ZIT6 · R04-001） |
| [r04-stm32-h7-api-002.md](./r04-stm32-h7-api-002.md) | API 对照 | stm32-h7 | ADC/模拟采样：ADC 多通道扫描与 DMA（API 与寄存器） | STM32H7 API 对照速查表：ADC 多通道扫描与 DMA（API 与寄存器）（STM32H750VBT6 · R04-002） |
| [r04-stm32-h7-api-003.md](./r04-stm32-h7-api-003.md) | API 对照 | stm32-h7 | ADC/模拟采样：ADC 校准与线性化（API 与寄存器） | STM32H7 API 对照速查表：ADC 校准与线性化（API 与寄存器）（STM32H723ZGT6 · R04-003） |
| [r04-stm32-h7-api-004.md](./r04-stm32-h7-api-004.md) | API 对照 | stm32-h7 | ADC/模拟采样：ADC 噪声滤波与平均值（API 与寄存器） | STM32H7 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）（Nucleo-H743ZI2 · R04-004） |
| [r04-stm32-h7-api-005.md](./r04-stm32-h7-api-005.md) | API 对照 | stm32-h7 | ADC/模拟采样：ADC 过压保护与误差预算（API 与寄存器） | STM32H7 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）（STM32H745ZIT6（双核） · R04-005） |
| [r04-stm32-h7-api-006.md](./r04-stm32-h7-api-006.md) | API 对照 | stm32-h7 | PWM/定时输出：PWM 定时器与输出通道（API 与寄存器） | STM32H7 API 对照速查表：PWM 定时器与输出通道（API 与寄存器）（STM32H743ZIT6 · R04-006） |
| [r04-stm32-h7-api-007.md](./r04-stm32-h7-api-007.md) | API 对照 | stm32-h7 | PWM/定时输出：PWM 频率与占空比计算（API 与寄存器） | STM32H7 API 对照速查表：PWM 频率与占空比计算（API 与寄存器）（STM32H750VBT6 · R04-007） |
| [r04-stm32-h7-porting-001.md](./r04-stm32-h7-porting-001.md) | 移植/验证 | stm32-h7 | 电池/充电管理：电池保护板与均衡（迁移与回归） | STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——电池保护板与均衡（迁移与回归）（STM32H5 → STM32H7 · R04-001） |
| [r04-stm32-h7-porting-002.md](./r04-stm32-h7-porting-002.md) | 移植/验证 | stm32-h7 | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——电源路径与 USB 电池切换（迁移与回归）（STM32U0/U5 → STM32H7 · R04-002） |
| [r04-stm32-h7-porting-003.md](./r04-stm32-h7-porting-003.md) | 移植/验证 | stm32-h7 | 电池/充电管理：低功耗续航与休眠（迁移与回归） | STM32H7 移植/验证速查表：从 STM32G4 迁到 STM32H7——低功耗续航与休眠（迁移与回归）（STM32G4 → STM32H7 · R04-003） |
| [r04-stm32-h7-porting-004.md](./r04-stm32-h7-porting-004.md) | 移植/验证 | stm32-h7 | ADC/模拟采样：ADC 通道分配与输入引脚（迁移与回归） | STM32H7 移植/验证速查表：从 STM32F4 迁到 STM32H7——ADC 通道分配与输入引脚（迁移与回归）（STM32F4 → STM32H7 · R04-004） |
| [r04-stm32-h7-porting-005.md](./r04-stm32-h7-porting-005.md) | 移植/验证 | stm32-h7 | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——ADC 参考电压与去耦（迁移与回归）（STM32WB/WL → STM32H7 · R04-005） |
| [r04-stm32-l0-pinout-001.md](./r04-stm32-l0-pinout-001.md) | 引脚映射 | stm32-l0 | 电源/低功耗：核心电压与电源域（引脚与电气） | STM32L0 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32L053R8T6 · R04-001） |
| [r04-stm32-l0-pinout-002.md](./r04-stm32-l0-pinout-002.md) | 引脚映射 | stm32-l0 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | STM32L0 引脚映射速查表：电流采样与功耗测量（引脚与电气）（STM32L073RZT6 · R04-002） |
| [r04-stm32-l0-pinout-003.md](./r04-stm32-l0-pinout-003.md) | 引脚映射 | stm32-l0 | 电源/低功耗：保险丝与反接保护（引脚与电气） | STM32L0 引脚映射速查表：保险丝与反接保护（引脚与电气）（STM32L010F4P6 · R04-003） |
| [r04-stm32-l0-pinout-004.md](./r04-stm32-l0-pinout-004.md) | 引脚映射 | stm32-l0 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | STM32L0 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Nucleo-L053R8 · R04-004） |
| [r04-stm32-l0-pinout-005.md](./r04-stm32-l0-pinout-005.md) | 引脚映射 | stm32-l0 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | STM32L0 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STM32L031K6T6 · R04-005） |
| [r04-stm32-l0-pinout-006.md](./r04-stm32-l0-pinout-006.md) | 引脚映射 | stm32-l0 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | STM32L0 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STM32L053R8T6 · R04-006） |
| [r04-stm32-l0-periph-001.md](./r04-stm32-l0-periph-001.md) | 外设/寄存器 | stm32-l0 | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | STM32L0 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（STM32L053R8T6 · R04-001） |
| [r04-stm32-l0-periph-002.md](./r04-stm32-l0-periph-002.md) | 外设/寄存器 | stm32-l0 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | STM32L0 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（STM32L073RZT6 · R04-002） |
| [r04-stm32-l0-periph-003.md](./r04-stm32-l0-periph-003.md) | 外设/寄存器 | stm32-l0 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | STM32L0 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（STM32L010F4P6 · R04-003） |
| [r04-stm32-l0-periph-004.md](./r04-stm32-l0-periph-004.md) | 外设/寄存器 | stm32-l0 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | STM32L0 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Nucleo-L053R8 · R04-004） |
| [r04-stm32-l0-periph-005.md](./r04-stm32-l0-periph-005.md) | 外设/寄存器 | stm32-l0 | 电池/充电管理：NTC 温度采样（寄存器与配置） | STM32L0 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（STM32L031K6T6 · R04-005） |
| [r04-stm32-l0-periph-006.md](./r04-stm32-l0-periph-006.md) | 外设/寄存器 | stm32-l0 | 电池/充电管理：欠压与过流保护（寄存器与配置） | STM32L0 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（STM32L053R8T6 · R04-006） |
| [r04-stm32-l0-wiring-001.md](./r04-stm32-l0-wiring-001.md) | 模块接线 | stm32-l0 | 电源/低功耗：核心电压与电源域（接线与保护） | STM32L0 模块接线速查表：核心电压与电源域（接线与保护）（STM32L053R8T6 · R04-001） |
| [r04-stm32-l0-wiring-002.md](./r04-stm32-l0-wiring-002.md) | 模块接线 | stm32-l0 | 电源/低功耗：电流采样与功耗测量（接线与保护） | STM32L0 模块接线速查表：电流采样与功耗测量（接线与保护）（STM32L073RZT6 · R04-002） |
| [r04-stm32-l0-wiring-003.md](./r04-stm32-l0-wiring-003.md) | 模块接线 | stm32-l0 | 电源/低功耗：保险丝与反接保护（接线与保护） | STM32L0 模块接线速查表：保险丝与反接保护（接线与保护）（STM32L010F4P6 · R04-003） |
| [r04-stm32-l0-toolchain-001.md](./r04-stm32-l0-toolchain-001.md) | 工具链命令 | stm32-l0 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | STM32L0 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（STM32L053R8T6 · R04-001） |
| [r04-stm32-l0-toolchain-002.md](./r04-stm32-l0-toolchain-002.md) | 工具链命令 | stm32-l0 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | STM32L0 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（STM32L073RZT6 · R04-002） |
| [r04-stm32-l0-toolchain-003.md](./r04-stm32-l0-toolchain-003.md) | 工具链命令 | stm32-l0 | 电源/低功耗：主电源输入与稳压（命令与验证） | STM32L0 工具链命令速查表：主电源输入与稳压（命令与验证）（STM32L010F4P6 · R04-003） |
| [r04-stm32-l0-toolchain-004.md](./r04-stm32-l0-toolchain-004.md) | 工具链命令 | stm32-l0 | 电源/低功耗：电源去耦与地回流（命令与验证） | STM32L0 工具链命令速查表：电源去耦与地回流（命令与验证）（Nucleo-L053R8 · R04-004） |
| [r04-stm32-l0-error-001.md](./r04-stm32-l0-error-001.md) | 错误码 | stm32-l0 | 电池/充电管理：电池电压采样与分压（定位与恢复） | STM32L0 错误码速查表：电池电压采样与分压（定位与恢复）（STM32L053R8T6 · R04-001） |
| [r04-stm32-l0-error-002.md](./r04-stm32-l0-error-002.md) | 错误码 | stm32-l0 | 电池/充电管理：充电芯片使能与状态（定位与恢复） | STM32L0 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32L073RZT6 · R04-002） |
| [r04-stm32-l0-error-003.md](./r04-stm32-l0-error-003.md) | 错误码 | stm32-l0 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | STM32L0 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32L010F4P6 · R04-003） |
| [r04-stm32-l0-error-004.md](./r04-stm32-l0-error-004.md) | 错误码 | stm32-l0 | 电池/充电管理：NTC 温度采样（定位与恢复） | STM32L0 错误码速查表：NTC 温度采样（定位与恢复）（Nucleo-L053R8 · R04-004） |
| [r04-stm32-l0-api-001.md](./r04-stm32-l0-api-001.md) | API 对照 | stm32-l0 | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | STM32L0 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32L053R8T6 · R04-001） |
| [r04-stm32-l0-api-002.md](./r04-stm32-l0-api-002.md) | API 对照 | stm32-l0 | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | STM32L0 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32L073RZT6 · R04-002） |
| [r04-stm32-l0-api-003.md](./r04-stm32-l0-api-003.md) | API 对照 | stm32-l0 | 电机/执行器：电机电流采样（API 与寄存器） | STM32L0 API 对照速查表：电机电流采样（API 与寄存器）（STM32L010F4P6 · R04-003） |
| [r04-stm32-l0-api-004.md](./r04-stm32-l0-api-004.md) | API 对照 | stm32-l0 | 电机/执行器：限位开关与急停输入（API 与寄存器） | STM32L0 API 对照速查表：限位开关与急停输入（API 与寄存器）（Nucleo-L053R8 · R04-004） |
| [r04-stm32-l0-porting-001.md](./r04-stm32-l0-porting-001.md) | 移植/验证 | stm32-l0 | 电源/低功耗：保险丝与反接保护（迁移与回归） | STM32L0 移植/验证速查表：从 STM32H7 迁到 STM32L0——保险丝与反接保护（迁移与回归）（STM32H7 → STM32L0 · R04-001） |
| [r04-stm32-l0-porting-002.md](./r04-stm32-l0-porting-002.md) | 移植/验证 | stm32-l0 | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | STM32L0 移植/验证速查表：从 STM32H7 迁到 STM32L0——直流电机 PWM/DIR 驱动（迁移与回归）（STM32H7 → STM32L0 · R04-002） |
| [r04-stm32-l0-porting-003.md](./r04-stm32-l0-porting-003.md) | 移植/验证 | stm32-l0 | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | STM32L0 移植/验证速查表：从 STM32F1 迁到 STM32L0——H 桥互补 PWM 与死区（迁移与回归）（STM32F1 → STM32L0 · R04-003） |
| [r04-stm32-l1-pinout-001.md](./r04-stm32-l1-pinout-001.md) | 引脚映射 | stm32-l1 | 电源/低功耗：保险丝与反接保护（引脚与电气） | STM32L1 引脚映射速查表：保险丝与反接保护（引脚与电气）（STM32L151C8T6 · R04-001） |
| [r04-stm32-l1-pinout-002.md](./r04-stm32-l1-pinout-002.md) | 引脚映射 | stm32-l1 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | STM32L1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STM32L152RBT6 · R04-002） |
| [r04-stm32-l1-pinout-003.md](./r04-stm32-l1-pinout-003.md) | 引脚映射 | stm32-l1 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | STM32L1 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STM32L152RET6 · R04-003） |
| [r04-stm32-l1-pinout-004.md](./r04-stm32-l1-pinout-004.md) | 引脚映射 | stm32-l1 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | STM32L1 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Nucleo-L152RE · R04-004） |
| [r04-stm32-l1-pinout-005.md](./r04-stm32-l1-pinout-005.md) | 引脚映射 | stm32-l1 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | STM32L1 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（STM32L151RCT6 · R04-005） |
| [r04-stm32-l1-pinout-006.md](./r04-stm32-l1-pinout-006.md) | 引脚映射 | stm32-l1 | 电机/执行器：电机电流采样（引脚与电气） | STM32L1 引脚映射速查表：电机电流采样（引脚与电气）（STM32L151C8T6 · R04-006） |
| [r04-stm32-l1-pinout-007.md](./r04-stm32-l1-pinout-007.md) | 引脚映射 | stm32-l1 | 电机/执行器：限位开关与急停输入（引脚与电气） | STM32L1 引脚映射速查表：限位开关与急停输入（引脚与电气）（STM32L152RBT6 · R04-007） |
| [r04-stm32-l1-periph-001.md](./r04-stm32-l1-periph-001.md) | 外设/寄存器 | stm32-l1 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | STM32L1 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（STM32L151C8T6 · R04-001） |
| [r04-stm32-l1-periph-002.md](./r04-stm32-l1-periph-002.md) | 外设/寄存器 | stm32-l1 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | STM32L1 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（STM32L152RBT6 · R04-002） |
| [r04-stm32-l1-periph-003.md](./r04-stm32-l1-periph-003.md) | 外设/寄存器 | stm32-l1 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | STM32L1 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（STM32L152RET6 · R04-003） |
| [r04-stm32-l1-periph-004.md](./r04-stm32-l1-periph-004.md) | 外设/寄存器 | stm32-l1 | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | STM32L1 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（Nucleo-L152RE · R04-004） |
| [r04-stm32-l1-periph-005.md](./r04-stm32-l1-periph-005.md) | 外设/寄存器 | stm32-l1 | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | STM32L1 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（STM32L151RCT6 · R04-005） |
| [r04-stm32-l1-periph-006.md](./r04-stm32-l1-periph-006.md) | 外设/寄存器 | stm32-l1 | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | STM32L1 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（STM32L151C8T6 · R04-006） |
| [r04-stm32-l1-periph-007.md](./r04-stm32-l1-periph-007.md) | 外设/寄存器 | stm32-l1 | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | STM32L1 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（STM32L152RBT6 · R04-007） |
| [r04-stm32-l1-wiring-001.md](./r04-stm32-l1-wiring-001.md) | 模块接线 | stm32-l1 | 电机/执行器：编码器 A/B 相输入（接线与保护） | STM32L1 模块接线速查表：编码器 A/B 相输入（接线与保护）（STM32L151C8T6 · R04-001） |
| [r04-stm32-l1-wiring-002.md](./r04-stm32-l1-wiring-002.md) | 模块接线 | stm32-l1 | 电机/执行器：电机电流采样（接线与保护） | STM32L1 模块接线速查表：电机电流采样（接线与保护）（STM32L152RBT6 · R04-002） |
| [r04-stm32-l1-wiring-003.md](./r04-stm32-l1-wiring-003.md) | 模块接线 | stm32-l1 | 电机/执行器：限位开关与急停输入（接线与保护） | STM32L1 模块接线速查表：限位开关与急停输入（接线与保护）（STM32L152RET6 · R04-003） |
| [r04-stm32-l1-wiring-004.md](./r04-stm32-l1-wiring-004.md) | 模块接线 | stm32-l1 | 电机/执行器：舵机供电与 PWM（接线与保护） | STM32L1 模块接线速查表：舵机供电与 PWM（接线与保护）（Nucleo-L152RE · R04-004） |
| [r04-stm32-l1-toolchain-001.md](./r04-stm32-l1-toolchain-001.md) | 工具链命令 | stm32-l1 | 电池/充电管理：电池保护板与均衡（命令与验证） | STM32L1 工具链命令速查表：电池保护板与均衡（命令与验证）（STM32L151C8T6 · R04-001） |
| [r04-stm32-l1-toolchain-002.md](./r04-stm32-l1-toolchain-002.md) | 工具链命令 | stm32-l1 | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | STM32L1 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（STM32L152RBT6 · R04-002） |
| [r04-stm32-l1-toolchain-003.md](./r04-stm32-l1-toolchain-003.md) | 工具链命令 | stm32-l1 | 电池/充电管理：低功耗续航与休眠（命令与验证） | STM32L1 工具链命令速查表：低功耗续航与休眠（命令与验证）（STM32L152RET6 · R04-003） |
| [r04-stm32-l1-toolchain-004.md](./r04-stm32-l1-toolchain-004.md) | 工具链命令 | stm32-l1 | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | STM32L1 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（Nucleo-L152RE · R04-004） |
| [r04-stm32-l1-toolchain-005.md](./r04-stm32-l1-toolchain-005.md) | 工具链命令 | stm32-l1 | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | STM32L1 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（STM32L151RCT6 · R04-005） |
| [r04-stm32-l1-error-001.md](./r04-stm32-l1-error-001.md) | 错误码 | stm32-l1 | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | STM32L1 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（STM32L151C8T6 · R04-001） |
| [r04-stm32-l1-error-002.md](./r04-stm32-l1-error-002.md) | 错误码 | stm32-l1 | 电机/执行器：H 桥互补 PWM 与死区（定位与恢复） | STM32L1 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（STM32L152RBT6 · R04-002） |
| [r04-stm32-l1-error-003.md](./r04-stm32-l1-error-003.md) | 错误码 | stm32-l1 | 电机/执行器：步进电机脉冲与方向（定位与恢复） | STM32L1 错误码速查表：步进电机脉冲与方向（定位与恢复）（STM32L152RET6 · R04-003） |
| [r04-stm32-l1-error-004.md](./r04-stm32-l1-error-004.md) | 错误码 | stm32-l1 | 电机/执行器：编码器 A/B 相输入（定位与恢复） | STM32L1 错误码速查表：编码器 A/B 相输入（定位与恢复）（Nucleo-L152RE · R04-004） |
| [r04-stm32-l1-error-005.md](./r04-stm32-l1-error-005.md) | 错误码 | stm32-l1 | 电机/执行器：电机电流采样（定位与恢复） | STM32L1 错误码速查表：电机电流采样（定位与恢复）（STM32L151RCT6 · R04-005） |
| [r04-stm32-l1-api-001.md](./r04-stm32-l1-api-001.md) | API 对照 | stm32-l1 | ADC/模拟采样：ADC 分压采样与量程换算（API 与寄存器） | STM32L1 API 对照速查表：ADC 分压采样与量程换算（API 与寄存器）（STM32L151C8T6 · R04-001） |
| [r04-stm32-l1-api-002.md](./r04-stm32-l1-api-002.md) | API 对照 | stm32-l1 | ADC/模拟采样：ADC 多通道扫描与 DMA（API 与寄存器） | STM32L1 API 对照速查表：ADC 多通道扫描与 DMA（API 与寄存器）（STM32L152RBT6 · R04-002） |
| [r04-stm32-l1-api-003.md](./r04-stm32-l1-api-003.md) | API 对照 | stm32-l1 | ADC/模拟采样：ADC 校准与线性化（API 与寄存器） | STM32L1 API 对照速查表：ADC 校准与线性化（API 与寄存器）（STM32L152RET6 · R04-003） |
| [r04-stm32-l1-api-004.md](./r04-stm32-l1-api-004.md) | API 对照 | stm32-l1 | ADC/模拟采样：ADC 噪声滤波与平均值（API 与寄存器） | STM32L1 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）（Nucleo-L152RE · R04-004） |
| [r04-stm32-l1-porting-001.md](./r04-stm32-l1-porting-001.md) | 移植/验证 | stm32-l1 | ADC/模拟采样：ADC 过压保护与误差预算（迁移与回归） | STM32L1 移植/验证速查表：从 STM32WB/WL 迁到 STM32L1——ADC 过压保护与误差预算（迁移与回归）（STM32WB/WL → STM32L1 · R04-001） |
| [r04-stm32-l1-porting-002.md](./r04-stm32-l1-porting-002.md) | 移植/验证 | stm32-l1 | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | STM32L1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32L1——PWM 定时器与输出通道（迁移与回归）（STM32L4/L4+ → STM32L1 · R04-002） |
| [r04-stm32-l1-porting-003.md](./r04-stm32-l1-porting-003.md) | 移植/验证 | stm32-l1 | PWM/定时输出：PWM 频率与占空比计算（迁移与回归） | STM32L1 移植/验证速查表：从 STM32F2 迁到 STM32L1——PWM 频率与占空比计算（迁移与回归）（STM32F2 → STM32L1 · R04-003） |
| [r04-stm32-l4-pinout-001.md](./r04-stm32-l4-pinout-001.md) | 引脚映射 | stm32-l4 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | STM32L4/L4+ 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（STM32L476RGT6 · R04-001） |
| [r04-stm32-l4-pinout-002.md](./r04-stm32-l4-pinout-002.md) | 引脚映射 | stm32-l4 | 电源/低功耗：主电源输入与稳压（引脚与电气） | STM32L4/L4+ 引脚映射速查表：主电源输入与稳压（引脚与电气）（STM32L476VGT6 · R04-002） |
| [r04-stm32-l4-pinout-003.md](./r04-stm32-l4-pinout-003.md) | 引脚映射 | stm32-l4 | 电源/低功耗：电源去耦与地回流（引脚与电气） | STM32L4/L4+ 引脚映射速查表：电源去耦与地回流（引脚与电气）（STM32L431RCT6 · R04-003） |
| [r04-stm32-l4-pinout-004.md](./r04-stm32-l4-pinout-004.md) | 引脚映射 | stm32-l4 | 电源/低功耗：复位与上电时序（引脚与电气） | STM32L4/L4+ 引脚映射速查表：复位与上电时序（引脚与电气）（Nucleo-L476RG · R04-004） |
| [r04-stm32-l4-pinout-005.md](./r04-stm32-l4-pinout-005.md) | 引脚映射 | stm32-l4 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | STM32L4/L4+ 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（STM32L4R5ZI（L4+） · R04-005） |
| [r04-stm32-l4-pinout-006.md](./r04-stm32-l4-pinout-006.md) | 引脚映射 | stm32-l4 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | STM32L4/L4+ 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（STM32L476RGT6 · R04-006） |
| [r04-stm32-l4-pinout-007.md](./r04-stm32-l4-pinout-007.md) | 引脚映射 | stm32-l4 | 电源/低功耗：核心电压与电源域（引脚与电气） | STM32L4/L4+ 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32L476VGT6 · R04-007） |
| [r04-stm32-l4-pinout-008.md](./r04-stm32-l4-pinout-008.md) | 引脚映射 | stm32-l4 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | STM32L4/L4+ 引脚映射速查表：电流采样与功耗测量（引脚与电气）（STM32L431RCT6 · R04-008） |
| [r04-stm32-l4-pinout-009.md](./r04-stm32-l4-pinout-009.md) | 引脚映射 | stm32-l4 | 电源/低功耗：保险丝与反接保护（引脚与电气） | STM32L4/L4+ 引脚映射速查表：保险丝与反接保护（引脚与电气）（Nucleo-L476RG · R04-009） |
| [r04-stm32-l4-periph-001.md](./r04-stm32-l4-periph-001.md) | 外设/寄存器 | stm32-l4 | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（STM32L476RGT6 · R04-001） |
| [r04-stm32-l4-periph-002.md](./r04-stm32-l4-periph-002.md) | 外设/寄存器 | stm32-l4 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（STM32L476VGT6 · R04-002） |
| [r04-stm32-l4-periph-003.md](./r04-stm32-l4-periph-003.md) | 外设/寄存器 | stm32-l4 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STM32L431RCT6 · R04-003） |
| [r04-stm32-l4-periph-004.md](./r04-stm32-l4-periph-004.md) | 外设/寄存器 | stm32-l4 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（Nucleo-L476RG · R04-004） |
| [r04-stm32-l4-periph-005.md](./r04-stm32-l4-periph-005.md) | 外设/寄存器 | stm32-l4 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32L4R5ZI（L4+） · R04-005） |
| [r04-stm32-l4-periph-006.md](./r04-stm32-l4-periph-006.md) | 外设/寄存器 | stm32-l4 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（STM32L476RGT6 · R04-006） |
| [r04-stm32-l4-periph-007.md](./r04-stm32-l4-periph-007.md) | 外设/寄存器 | stm32-l4 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32L476VGT6 · R04-007） |
| [r04-stm32-l4-periph-008.md](./r04-stm32-l4-periph-008.md) | 外设/寄存器 | stm32-l4 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（STM32L431RCT6 · R04-008） |
| [r04-stm32-l4-periph-009.md](./r04-stm32-l4-periph-009.md) | 外设/寄存器 | stm32-l4 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | STM32L4/L4+ 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（Nucleo-L476RG · R04-009） |
| [r04-stm32-l4-wiring-001.md](./r04-stm32-l4-wiring-001.md) | 模块接线 | stm32-l4 | ADC/模拟采样：ADC 校准与线性化（接线与保护） | STM32L4/L4+ 模块接线速查表：ADC 校准与线性化（接线与保护）（STM32L476RGT6 · R04-001） |
| [r04-stm32-l4-wiring-002.md](./r04-stm32-l4-wiring-002.md) | 模块接线 | stm32-l4 | ADC/模拟采样：ADC 噪声滤波与平均值（接线与保护） | STM32L4/L4+ 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（STM32L476VGT6 · R04-002） |
| [r04-stm32-l4-wiring-003.md](./r04-stm32-l4-wiring-003.md) | 模块接线 | stm32-l4 | ADC/模拟采样：ADC 过压保护与误差预算（接线与保护） | STM32L4/L4+ 模块接线速查表：ADC 过压保护与误差预算（接线与保护）（STM32L431RCT6 · R04-003） |
| [r04-stm32-l4-wiring-004.md](./r04-stm32-l4-wiring-004.md) | 模块接线 | stm32-l4 | PWM/定时输出：PWM 定时器与输出通道（接线与保护） | STM32L4/L4+ 模块接线速查表：PWM 定时器与输出通道（接线与保护）（Nucleo-L476RG · R04-004） |
| [r04-stm32-l4-wiring-005.md](./r04-stm32-l4-wiring-005.md) | 模块接线 | stm32-l4 | PWM/定时输出：PWM 频率与占空比计算（接线与保护） | STM32L4/L4+ 模块接线速查表：PWM 频率与占空比计算（接线与保护）（STM32L4R5ZI（L4+） · R04-005） |
| [r04-stm32-l4-toolchain-001.md](./r04-stm32-l4-toolchain-001.md) | 工具链命令 | stm32-l4 | 电源/低功耗：核心电压与电源域（命令与验证） | STM32L4/L4+ 工具链命令速查表：核心电压与电源域（命令与验证）（STM32L476RGT6 · R04-001） |
| [r04-stm32-l4-toolchain-002.md](./r04-stm32-l4-toolchain-002.md) | 工具链命令 | stm32-l4 | 电源/低功耗：电流采样与功耗测量（命令与验证） | STM32L4/L4+ 工具链命令速查表：电流采样与功耗测量（命令与验证）（STM32L476VGT6 · R04-002） |
| [r04-stm32-l4-toolchain-003.md](./r04-stm32-l4-toolchain-003.md) | 工具链命令 | stm32-l4 | 电源/低功耗：保险丝与反接保护（命令与验证） | STM32L4/L4+ 工具链命令速查表：保险丝与反接保护（命令与验证）（STM32L431RCT6 · R04-003） |
| [r04-stm32-l4-toolchain-004.md](./r04-stm32-l4-toolchain-004.md) | 工具链命令 | stm32-l4 | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | STM32L4/L4+ 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（Nucleo-L476RG · R04-004） |
| [r04-stm32-l4-toolchain-005.md](./r04-stm32-l4-toolchain-005.md) | 工具链命令 | stm32-l4 | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | STM32L4/L4+ 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（STM32L4R5ZI（L4+） · R04-005） |
| [r04-stm32-l4-toolchain-006.md](./r04-stm32-l4-toolchain-006.md) | 工具链命令 | stm32-l4 | 电机/执行器：步进电机脉冲与方向（命令与验证） | STM32L4/L4+ 工具链命令速查表：步进电机脉冲与方向（命令与验证）（STM32L476RGT6 · R04-006） |
| [r04-stm32-l4-error-001.md](./r04-stm32-l4-error-001.md) | 错误码 | stm32-l4 | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | STM32L4/L4+ 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（STM32L476RGT6 · R04-001） |
| [r04-stm32-l4-error-002.md](./r04-stm32-l4-error-002.md) | 错误码 | stm32-l4 | 电池/充电管理：低功耗续航与休眠（定位与恢复） | STM32L4/L4+ 错误码速查表：低功耗续航与休眠（定位与恢复）（STM32L476VGT6 · R04-002） |
| [r04-stm32-l4-error-003.md](./r04-stm32-l4-error-003.md) | 错误码 | stm32-l4 | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | STM32L4/L4+ 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32L431RCT6 · R04-003） |
| [r04-stm32-l4-error-004.md](./r04-stm32-l4-error-004.md) | 错误码 | stm32-l4 | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | STM32L4/L4+ 错误码速查表：ADC 参考电压与去耦（定位与恢复）（Nucleo-L476RG · R04-004） |
| [r04-stm32-l4-error-005.md](./r04-stm32-l4-error-005.md) | 错误码 | stm32-l4 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | STM32L4/L4+ 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STM32L4R5ZI（L4+） · R04-005） |
| [r04-stm32-l4-error-006.md](./r04-stm32-l4-error-006.md) | 错误码 | stm32-l4 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | STM32L4/L4+ 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（STM32L476RGT6 · R04-006） |
| [r04-stm32-l4-api-001.md](./r04-stm32-l4-api-001.md) | API 对照 | stm32-l4 | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | STM32L4/L4+ API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（STM32L476RGT6 · R04-001） |
| [r04-stm32-l4-api-002.md](./r04-stm32-l4-api-002.md) | API 对照 | stm32-l4 | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | STM32L4/L4+ API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32L476VGT6 · R04-002） |
| [r04-stm32-l4-api-003.md](./r04-stm32-l4-api-003.md) | API 对照 | stm32-l4 | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | STM32L4/L4+ API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32L431RCT6 · R04-003） |
| [r04-stm32-l4-api-004.md](./r04-stm32-l4-api-004.md) | API 对照 | stm32-l4 | 电机/执行器：电机电流采样（API 与寄存器） | STM32L4/L4+ API 对照速查表：电机电流采样（API 与寄存器）（Nucleo-L476RG · R04-004） |
| [r04-stm32-l4-api-005.md](./r04-stm32-l4-api-005.md) | API 对照 | stm32-l4 | 电机/执行器：限位开关与急停输入（API 与寄存器） | STM32L4/L4+ API 对照速查表：限位开关与急停输入（API 与寄存器）（STM32L4R5ZI（L4+） · R04-005） |
| [r04-stm32-l4-api-006.md](./r04-stm32-l4-api-006.md) | API 对照 | stm32-l4 | 电机/执行器：舵机供电与 PWM（API 与寄存器） | STM32L4/L4+ API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32L476RGT6 · R04-006） |
| [r04-stm32-l4-porting-001.md](./r04-stm32-l4-porting-001.md) | 移植/验证 | stm32-l4 | 电机/执行器：MOSFET 栅极驱动与续流（迁移与回归） | STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——MOSFET 栅极驱动与续流（迁移与回归）（STM32G0 → STM32L4/L4+ · R04-001） |
| [r04-stm32-l4-porting-002.md](./r04-stm32-l4-porting-002.md) | 移植/验证 | stm32-l4 | 电池/充电管理：电池电压采样与分压（迁移与回归） | STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——电池电压采样与分压（迁移与回归）（STM32H7 → STM32L4/L4+ · R04-002） |
| [r04-stm32-l4-porting-003.md](./r04-stm32-l4-porting-003.md) | 移植/验证 | stm32-l4 | 电池/充电管理：充电芯片使能与状态（迁移与回归） | STM32L4/L4+ 移植/验证速查表：从 STM32L1 迁到 STM32L4/L4+——充电芯片使能与状态（迁移与回归）（STM32L1 → STM32L4/L4+ · R04-003） |
| [r04-stm32-l4-porting-004.md](./r04-stm32-l4-porting-004.md) | 移植/验证 | stm32-l4 | 电池/充电管理：电量计 I2C 与电压读取（迁移与回归） | STM32L4/L4+ 移植/验证速查表：从 STM32WB/WL 迁到 STM32L4/L4+——电量计 I2C 与电压读取（迁移与回归）（STM32WB/WL → STM32L4/L4+ · R04-004） |
| [r04-stm32-l5-pinout-001.md](./r04-stm32-l5-pinout-001.md) | 引脚映射 | stm32-l5 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | STM32L5 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（STM32L552ZET6 · R04-001） |
| [r04-stm32-l5-pinout-002.md](./r04-stm32-l5-pinout-002.md) | 引脚映射 | stm32-l5 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | STM32L5 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（STM32L562QEI6 · R04-002） |
| [r04-stm32-l5-pinout-003.md](./r04-stm32-l5-pinout-003.md) | 引脚映射 | stm32-l5 | 电源/低功耗：主电源输入与稳压（引脚与电气） | STM32L5 引脚映射速查表：主电源输入与稳压（引脚与电气）（STM32L552CET6 · R04-003） |
| [r04-stm32-l5-pinout-004.md](./r04-stm32-l5-pinout-004.md) | 引脚映射 | stm32-l5 | 电源/低功耗：电源去耦与地回流（引脚与电气） | STM32L5 引脚映射速查表：电源去耦与地回流（引脚与电气）（Nucleo-L552ZE-Q · R04-004） |
| [r04-stm32-l5-pinout-005.md](./r04-stm32-l5-pinout-005.md) | 引脚映射 | stm32-l5 | 电源/低功耗：复位与上电时序（引脚与电气） | STM32L5 引脚映射速查表：复位与上电时序（引脚与电气）（STM32L562RET6 · R04-005） |
| [r04-stm32-l5-pinout-006.md](./r04-stm32-l5-pinout-006.md) | 引脚映射 | stm32-l5 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | STM32L5 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（STM32L552ZET6 · R04-006） |
| [r04-stm32-l5-periph-001.md](./r04-stm32-l5-periph-001.md) | 外设/寄存器 | stm32-l5 | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | STM32L5 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（STM32L552ZET6 · R04-001） |
| [r04-stm32-l5-periph-002.md](./r04-stm32-l5-periph-002.md) | 外设/寄存器 | stm32-l5 | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | STM32L5 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（STM32L562QEI6 · R04-002） |
| [r04-stm32-l5-periph-003.md](./r04-stm32-l5-periph-003.md) | 外设/寄存器 | stm32-l5 | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | STM32L5 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（STM32L552CET6 · R04-003） |
| [r04-stm32-l5-periph-004.md](./r04-stm32-l5-periph-004.md) | 外设/寄存器 | stm32-l5 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | STM32L5 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（Nucleo-L552ZE-Q · R04-004） |
| [r04-stm32-l5-periph-005.md](./r04-stm32-l5-periph-005.md) | 外设/寄存器 | stm32-l5 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | STM32L5 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STM32L562RET6 · R04-005） |
| [r04-stm32-l5-periph-006.md](./r04-stm32-l5-periph-006.md) | 外设/寄存器 | stm32-l5 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | STM32L5 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（STM32L552ZET6 · R04-006） |
| [r04-stm32-l5-wiring-001.md](./r04-stm32-l5-wiring-001.md) | 模块接线 | stm32-l5 | 电机/执行器：步进电机脉冲与方向（接线与保护） | STM32L5 模块接线速查表：步进电机脉冲与方向（接线与保护）（STM32L552ZET6 · R04-001） |
| [r04-stm32-l5-wiring-002.md](./r04-stm32-l5-wiring-002.md) | 模块接线 | stm32-l5 | 电机/执行器：编码器 A/B 相输入（接线与保护） | STM32L5 模块接线速查表：编码器 A/B 相输入（接线与保护）（STM32L562QEI6 · R04-002） |
| [r04-stm32-l5-wiring-003.md](./r04-stm32-l5-wiring-003.md) | 模块接线 | stm32-l5 | 电机/执行器：电机电流采样（接线与保护） | STM32L5 模块接线速查表：电机电流采样（接线与保护）（STM32L552CET6 · R04-003） |
| [r04-stm32-l5-toolchain-001.md](./r04-stm32-l5-toolchain-001.md) | 工具链命令 | stm32-l5 | 电源/低功耗：电源去耦与地回流（命令与验证） | STM32L5 工具链命令速查表：电源去耦与地回流（命令与验证）（STM32L552ZET6 · R04-001） |
| [r04-stm32-l5-toolchain-002.md](./r04-stm32-l5-toolchain-002.md) | 工具链命令 | stm32-l5 | 电源/低功耗：复位与上电时序（命令与验证） | STM32L5 工具链命令速查表：复位与上电时序（命令与验证）（STM32L562QEI6 · R04-002） |
| [r04-stm32-l5-toolchain-003.md](./r04-stm32-l5-toolchain-003.md) | 工具链命令 | stm32-l5 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | STM32L5 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（STM32L552CET6 · R04-003） |
| [r04-stm32-l5-toolchain-004.md](./r04-stm32-l5-toolchain-004.md) | 工具链命令 | stm32-l5 | 电源/低功耗：低功耗模式与唤醒（命令与验证） | STM32L5 工具链命令速查表：低功耗模式与唤醒（命令与验证）（Nucleo-L552ZE-Q · R04-004） |
| [r04-stm32-l5-error-001.md](./r04-stm32-l5-error-001.md) | 错误码 | stm32-l5 | 电池/充电管理：低功耗续航与休眠（定位与恢复） | STM32L5 错误码速查表：低功耗续航与休眠（定位与恢复）（STM32L552ZET6 · R04-001） |
| [r04-stm32-l5-error-002.md](./r04-stm32-l5-error-002.md) | 错误码 | stm32-l5 | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | STM32L5 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32L562QEI6 · R04-002） |
| [r04-stm32-l5-error-003.md](./r04-stm32-l5-error-003.md) | 错误码 | stm32-l5 | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | STM32L5 错误码速查表：ADC 参考电压与去耦（定位与恢复）（STM32L552CET6 · R04-003） |
| [r04-stm32-l5-error-004.md](./r04-stm32-l5-error-004.md) | 错误码 | stm32-l5 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | STM32L5 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（Nucleo-L552ZE-Q · R04-004） |
| [r04-stm32-l5-api-001.md](./r04-stm32-l5-api-001.md) | API 对照 | stm32-l5 | ADC/模拟采样：ADC 校准与线性化（API 与寄存器） | STM32L5 API 对照速查表：ADC 校准与线性化（API 与寄存器）（STM32L552ZET6 · R04-001） |
| [r04-stm32-l5-api-002.md](./r04-stm32-l5-api-002.md) | API 对照 | stm32-l5 | ADC/模拟采样：ADC 噪声滤波与平均值（API 与寄存器） | STM32L5 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）（STM32L562QEI6 · R04-002） |
| [r04-stm32-l5-api-003.md](./r04-stm32-l5-api-003.md) | API 对照 | stm32-l5 | ADC/模拟采样：ADC 过压保护与误差预算（API 与寄存器） | STM32L5 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）（STM32L552CET6 · R04-003） |
| [r04-stm32-l5-api-004.md](./r04-stm32-l5-api-004.md) | API 对照 | stm32-l5 | PWM/定时输出：PWM 定时器与输出通道（API 与寄存器） | STM32L5 API 对照速查表：PWM 定时器与输出通道（API 与寄存器）（Nucleo-L552ZE-Q · R04-004） |
| [r04-stm32-l5-porting-001.md](./r04-stm32-l5-porting-001.md) | 移植/验证 | stm32-l5 | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | STM32L5 移植/验证速查表：从 STM32WB/WL 迁到 STM32L5——ADC 校准与线性化（迁移与回归）（STM32WB/WL → STM32L5 · R04-001） |
| [r04-stm32-l5-porting-002.md](./r04-stm32-l5-porting-002.md) | 移植/验证 | stm32-l5 | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | STM32L5 移植/验证速查表：从 STM32F2 迁到 STM32L5——ADC 噪声滤波与平均值（迁移与回归）（STM32F2 → STM32L5 · R04-002） |
| [r04-stm32-l5-porting-003.md](./r04-stm32-l5-porting-003.md) | 移植/验证 | stm32-l5 | ADC/模拟采样：ADC 过压保护与误差预算（迁移与回归） | STM32L5 移植/验证速查表：从 STM32F1 迁到 STM32L5——ADC 过压保护与误差预算（迁移与回归）（STM32F1 → STM32L5 · R04-003） |
| [r04-stm32-mp1-pinout-001.md](./r04-stm32-mp1-pinout-001.md) | 引脚映射 | stm32-mp1 | 电池/充电管理：NTC 温度采样（引脚与电气） | STM32MP1 引脚映射速查表：NTC 温度采样（引脚与电气）（STM32MP157A-DK1 · R04-001） |
| [r04-stm32-mp1-pinout-002.md](./r04-stm32-mp1-pinout-002.md) | 引脚映射 | stm32-mp1 | 电池/充电管理：欠压与过流保护（引脚与电气） | STM32MP1 引脚映射速查表：欠压与过流保护（引脚与电气）（STM32MP157C-DK2 · R04-002） |
| [r04-stm32-mp1-pinout-003.md](./r04-stm32-mp1-pinout-003.md) | 引脚映射 | stm32-mp1 | 电池/充电管理：电池保护板与均衡（引脚与电气） | STM32MP1 引脚映射速查表：电池保护板与均衡（引脚与电气）（STM32MP157F-DK2 · R04-003） |
| [r04-stm32-mp1-pinout-004.md](./r04-stm32-mp1-pinout-004.md) | 引脚映射 | stm32-mp1 | 电池/充电管理：电源路径与 USB 电池切换（引脚与电气） | STM32MP1 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（STM32MP135F-DK · R04-004） |
| [r04-stm32-mp1-pinout-005.md](./r04-stm32-mp1-pinout-005.md) | 引脚映射 | stm32-mp1 | 电池/充电管理：低功耗续航与休眠（引脚与电气） | STM32MP1 引脚映射速查表：低功耗续航与休眠（引脚与电气）（STM32MP157AAC · R04-005） |
| [r04-stm32-mp1-periph-001.md](./r04-stm32-mp1-periph-001.md) | 外设/寄存器 | stm32-mp1 | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | STM32MP1 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（STM32MP157A-DK1 · R04-001） |
| [r04-stm32-mp1-periph-002.md](./r04-stm32-mp1-periph-002.md) | 外设/寄存器 | stm32-mp1 | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | STM32MP1 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32MP157C-DK2 · R04-002） |
| [r04-stm32-mp1-periph-003.md](./r04-stm32-mp1-periph-003.md) | 外设/寄存器 | stm32-mp1 | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | STM32MP1 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（STM32MP157F-DK2 · R04-003） |
| [r04-stm32-mp1-periph-004.md](./r04-stm32-mp1-periph-004.md) | 外设/寄存器 | stm32-mp1 | 电机/执行器：电机电流采样（寄存器与配置） | STM32MP1 外设/寄存器速查表：电机电流采样（寄存器与配置）（STM32MP135F-DK · R04-004） |
| [r04-stm32-mp1-periph-005.md](./r04-stm32-mp1-periph-005.md) | 外设/寄存器 | stm32-mp1 | 电机/执行器：限位开关与急停输入（寄存器与配置） | STM32MP1 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（STM32MP157AAC · R04-005） |
| [r04-stm32-mp1-wiring-001.md](./r04-stm32-mp1-wiring-001.md) | 模块接线 | stm32-mp1 | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | STM32MP1 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（STM32MP157A-DK1 · R04-001） |
| [r04-stm32-mp1-wiring-002.md](./r04-stm32-mp1-wiring-002.md) | 模块接线 | stm32-mp1 | 电机/执行器：H 桥互补 PWM 与死区（接线与保护） | STM32MP1 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（STM32MP157C-DK2 · R04-002） |
| [r04-stm32-mp1-wiring-003.md](./r04-stm32-mp1-wiring-003.md) | 模块接线 | stm32-mp1 | 电机/执行器：步进电机脉冲与方向（接线与保护） | STM32MP1 模块接线速查表：步进电机脉冲与方向（接线与保护）（STM32MP157F-DK2 · R04-003） |
| [r04-stm32-mp1-toolchain-001.md](./r04-stm32-mp1-toolchain-001.md) | 工具链命令 | stm32-mp1 | 电池/充电管理：电池电压采样与分压（命令与验证） | STM32MP1 工具链命令速查表：电池电压采样与分压（命令与验证）（STM32MP157A-DK1 · R04-001） |
| [r04-stm32-mp1-toolchain-002.md](./r04-stm32-mp1-toolchain-002.md) | 工具链命令 | stm32-mp1 | 电池/充电管理：充电芯片使能与状态（命令与验证） | STM32MP1 工具链命令速查表：充电芯片使能与状态（命令与验证）（STM32MP157C-DK2 · R04-002） |
| [r04-stm32-mp1-toolchain-003.md](./r04-stm32-mp1-toolchain-003.md) | 工具链命令 | stm32-mp1 | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | STM32MP1 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（STM32MP157F-DK2 · R04-003） |
| [r04-stm32-mp1-toolchain-004.md](./r04-stm32-mp1-toolchain-004.md) | 工具链命令 | stm32-mp1 | 电池/充电管理：NTC 温度采样（命令与验证） | STM32MP1 工具链命令速查表：NTC 温度采样（命令与验证）（STM32MP135F-DK · R04-004） |
| [r04-stm32-mp1-error-001.md](./r04-stm32-mp1-error-001.md) | 错误码 | stm32-mp1 | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | STM32MP1 错误码速查表：PWM 互补输出与死区（定位与恢复）（STM32MP157A-DK1 · R04-001） |
| [r04-stm32-mp1-error-002.md](./r04-stm32-mp1-error-002.md) | 错误码 | stm32-mp1 | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | STM32MP1 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（STM32MP157C-DK2 · R04-002） |
| [r04-stm32-mp1-error-003.md](./r04-stm32-mp1-error-003.md) | 错误码 | stm32-mp1 | PWM/定时输出：PWM 调光与限流（定位与恢复） | STM32MP1 错误码速查表：PWM 调光与限流（定位与恢复）（STM32MP157F-DK2 · R04-003） |
| [r04-stm32-mp1-api-001.md](./r04-stm32-mp1-api-001.md) | API 对照 | stm32-mp1 | ADC/模拟采样：ADC 噪声滤波与平均值（API 与寄存器） | STM32MP1 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）（STM32MP157A-DK1 · R04-001） |
| [r04-stm32-mp1-api-002.md](./r04-stm32-mp1-api-002.md) | API 对照 | stm32-mp1 | ADC/模拟采样：ADC 过压保护与误差预算（API 与寄存器） | STM32MP1 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）（STM32MP157C-DK2 · R04-002） |
| [r04-stm32-mp1-api-003.md](./r04-stm32-mp1-api-003.md) | API 对照 | stm32-mp1 | PWM/定时输出：PWM 定时器与输出通道（API 与寄存器） | STM32MP1 API 对照速查表：PWM 定时器与输出通道（API 与寄存器）（STM32MP157F-DK2 · R04-003） |
| [r04-stm32-mp1-porting-001.md](./r04-stm32-mp1-porting-001.md) | 移植/验证 | stm32-mp1 | 电源/低功耗：核心电压与电源域（迁移与回归） | STM32MP1 移植/验证速查表：从 STM32F4 迁到 STM32MP1——核心电压与电源域（迁移与回归）（STM32F4 → STM32MP1 · R04-001） |
| [r04-stm32-mp1-porting-002.md](./r04-stm32-mp1-porting-002.md) | 移植/验证 | stm32-mp1 | 电源/低功耗：电流采样与功耗测量（迁移与回归） | STM32MP1 移植/验证速查表：从 STM32F7 迁到 STM32MP1——电流采样与功耗测量（迁移与回归）（STM32F7 → STM32MP1 · R04-002） |
| [r04-stm32-u0-u5-pinout-001.md](./r04-stm32-u0-u5-pinout-001.md) | 引脚映射 | stm32-u0-u5 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | STM32U0/U5 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（STM32U083RCT6 · R04-001） |
| [r04-stm32-u0-u5-pinout-002.md](./r04-stm32-u0-u5-pinout-002.md) | 引脚映射 | stm32-u0-u5 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | STM32U0/U5 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（STM32U545CET6 · R04-002） |
| [r04-stm32-u0-u5-pinout-003.md](./r04-stm32-u0-u5-pinout-003.md) | 引脚映射 | stm32-u0-u5 | 电源/低功耗：主电源输入与稳压（引脚与电气） | STM32U0/U5 引脚映射速查表：主电源输入与稳压（引脚与电气）（STM32U575ZIT6 · R04-003） |
| [r04-stm32-u0-u5-pinout-004.md](./r04-stm32-u0-u5-pinout-004.md) | 引脚映射 | stm32-u0-u5 | 电源/低功耗：电源去耦与地回流（引脚与电气） | STM32U0/U5 引脚映射速查表：电源去耦与地回流（引脚与电气）（STM32U599J-DK · R04-004） |
| [r04-stm32-u0-u5-pinout-005.md](./r04-stm32-u0-u5-pinout-005.md) | 引脚映射 | stm32-u0-u5 | 电源/低功耗：复位与上电时序（引脚与电气） | STM32U0/U5 引脚映射速查表：复位与上电时序（引脚与电气）（Nucleo-U575ZI-Q · R04-005） |
| [r04-stm32-u0-u5-pinout-006.md](./r04-stm32-u0-u5-pinout-006.md) | 引脚映射 | stm32-u0-u5 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | STM32U0/U5 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（STM32U083RCT6 · R04-006） |
| [r04-stm32-u0-u5-pinout-007.md](./r04-stm32-u0-u5-pinout-007.md) | 引脚映射 | stm32-u0-u5 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | STM32U0/U5 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（STM32U545CET6 · R04-007） |
| [r04-stm32-u0-u5-periph-001.md](./r04-stm32-u0-u5-periph-001.md) | 外设/寄存器 | stm32-u0-u5 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | STM32U0/U5 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（STM32U083RCT6 · R04-001） |
| [r04-stm32-u0-u5-periph-002.md](./r04-stm32-u0-u5-periph-002.md) | 外设/寄存器 | stm32-u0-u5 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | STM32U0/U5 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（STM32U545CET6 · R04-002） |
| [r04-stm32-u0-u5-periph-003.md](./r04-stm32-u0-u5-periph-003.md) | 外设/寄存器 | stm32-u0-u5 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | STM32U0/U5 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（STM32U575ZIT6 · R04-003） |
| [r04-stm32-u0-u5-periph-004.md](./r04-stm32-u0-u5-periph-004.md) | 外设/寄存器 | stm32-u0-u5 | 电池/充电管理：NTC 温度采样（寄存器与配置） | STM32U0/U5 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（STM32U599J-DK · R04-004） |
| [r04-stm32-u0-u5-periph-005.md](./r04-stm32-u0-u5-periph-005.md) | 外设/寄存器 | stm32-u0-u5 | 电池/充电管理：欠压与过流保护（寄存器与配置） | STM32U0/U5 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（Nucleo-U575ZI-Q · R04-005） |
| [r04-stm32-u0-u5-periph-006.md](./r04-stm32-u0-u5-periph-006.md) | 外设/寄存器 | stm32-u0-u5 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | STM32U0/U5 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（STM32U083RCT6 · R04-006） |
| [r04-stm32-u0-u5-periph-007.md](./r04-stm32-u0-u5-periph-007.md) | 外设/寄存器 | stm32-u0-u5 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | STM32U0/U5 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（STM32U545CET6 · R04-007） |
| [r04-stm32-u0-u5-wiring-001.md](./r04-stm32-u0-u5-wiring-001.md) | 模块接线 | stm32-u0-u5 | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | STM32U0/U5 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（STM32U083RCT6 · R04-001） |
| [r04-stm32-u0-u5-wiring-002.md](./r04-stm32-u0-u5-wiring-002.md) | 模块接线 | stm32-u0-u5 | PWM/定时输出：PWM 调光与限流（接线与保护） | STM32U0/U5 模块接线速查表：PWM 调光与限流（接线与保护）（STM32U545CET6 · R04-002） |
| [r04-stm32-u0-u5-wiring-003.md](./r04-stm32-u0-u5-wiring-003.md) | 模块接线 | stm32-u0-u5 | PWM/定时输出：PWM 输入捕获与编码器（接线与保护） | STM32U0/U5 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（STM32U575ZIT6 · R04-003） |
| [r04-stm32-u0-u5-wiring-004.md](./r04-stm32-u0-u5-wiring-004.md) | 模块接线 | stm32-u0-u5 | PWM/定时输出：PWM 刹车与急停保护（接线与保护） | STM32U0/U5 模块接线速查表：PWM 刹车与急停保护（接线与保护）（STM32U599J-DK · R04-004） |
| [r04-stm32-u0-u5-toolchain-001.md](./r04-stm32-u0-u5-toolchain-001.md) | 工具链命令 | stm32-u0-u5 | 电机/执行器：限位开关与急停输入（命令与验证） | STM32U0/U5 工具链命令速查表：限位开关与急停输入（命令与验证）（STM32U083RCT6 · R04-001） |
| [r04-stm32-u0-u5-toolchain-002.md](./r04-stm32-u0-u5-toolchain-002.md) | 工具链命令 | stm32-u0-u5 | 电机/执行器：舵机供电与 PWM（命令与验证） | STM32U0/U5 工具链命令速查表：舵机供电与 PWM（命令与验证）（STM32U545CET6 · R04-002） |
| [r04-stm32-u0-u5-toolchain-003.md](./r04-stm32-u0-u5-toolchain-003.md) | 工具链命令 | stm32-u0-u5 | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | STM32U0/U5 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（STM32U575ZIT6 · R04-003） |
| [r04-stm32-u0-u5-toolchain-004.md](./r04-stm32-u0-u5-toolchain-004.md) | 工具链命令 | stm32-u0-u5 | 电池/充电管理：电池电压采样与分压（命令与验证） | STM32U0/U5 工具链命令速查表：电池电压采样与分压（命令与验证）（STM32U599J-DK · R04-004） |
| [r04-stm32-u0-u5-toolchain-005.md](./r04-stm32-u0-u5-toolchain-005.md) | 工具链命令 | stm32-u0-u5 | 电池/充电管理：充电芯片使能与状态（命令与验证） | STM32U0/U5 工具链命令速查表：充电芯片使能与状态（命令与验证）（Nucleo-U575ZI-Q · R04-005） |
| [r04-stm32-u0-u5-error-001.md](./r04-stm32-u0-u5-error-001.md) | 错误码 | stm32-u0-u5 | 电池/充电管理：充电芯片使能与状态（定位与恢复） | STM32U0/U5 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32U083RCT6 · R04-001） |
| [r04-stm32-u0-u5-error-002.md](./r04-stm32-u0-u5-error-002.md) | 错误码 | stm32-u0-u5 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | STM32U0/U5 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32U545CET6 · R04-002） |
| [r04-stm32-u0-u5-error-003.md](./r04-stm32-u0-u5-error-003.md) | 错误码 | stm32-u0-u5 | 电池/充电管理：NTC 温度采样（定位与恢复） | STM32U0/U5 错误码速查表：NTC 温度采样（定位与恢复）（STM32U575ZIT6 · R04-003） |
| [r04-stm32-u0-u5-error-004.md](./r04-stm32-u0-u5-error-004.md) | 错误码 | stm32-u0-u5 | 电池/充电管理：欠压与过流保护（定位与恢复） | STM32U0/U5 错误码速查表：欠压与过流保护（定位与恢复）（STM32U599J-DK · R04-004） |
| [r04-stm32-u0-u5-api-001.md](./r04-stm32-u0-u5-api-001.md) | API 对照 | stm32-u0-u5 | 电源/低功耗：主电源输入与稳压（API 与寄存器） | STM32U0/U5 API 对照速查表：主电源输入与稳压（API 与寄存器）（STM32U083RCT6 · R04-001） |
| [r04-stm32-u0-u5-api-002.md](./r04-stm32-u0-u5-api-002.md) | API 对照 | stm32-u0-u5 | 电源/低功耗：电源去耦与地回流（API 与寄存器） | STM32U0/U5 API 对照速查表：电源去耦与地回流（API 与寄存器）（STM32U545CET6 · R04-002） |
| [r04-stm32-u0-u5-api-003.md](./r04-stm32-u0-u5-api-003.md) | API 对照 | stm32-u0-u5 | 电源/低功耗：复位与上电时序（API 与寄存器） | STM32U0/U5 API 对照速查表：复位与上电时序（API 与寄存器）（STM32U575ZIT6 · R04-003） |
| [r04-stm32-u0-u5-api-004.md](./r04-stm32-u0-u5-api-004.md) | API 对照 | stm32-u0-u5 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | STM32U0/U5 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32U599J-DK · R04-004） |
| [r04-stm32-u0-u5-api-005.md](./r04-stm32-u0-u5-api-005.md) | API 对照 | stm32-u0-u5 | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | STM32U0/U5 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（Nucleo-U575ZI-Q · R04-005） |
| [r04-stm32-u0-u5-porting-001.md](./r04-stm32-u0-u5-porting-001.md) | 移植/验证 | stm32-u0-u5 | 电源/低功耗：主电源输入与稳压（迁移与回归） | STM32U0/U5 移植/验证速查表：从 STM32MP1 迁到 STM32U0/U5——主电源输入与稳压（迁移与回归）（STM32MP1 → STM32U0/U5 · R04-001） |
| [r04-stm32-u0-u5-porting-002.md](./r04-stm32-u0-u5-porting-002.md) | 移植/验证 | stm32-u0-u5 | 电源/低功耗：电源去耦与地回流（迁移与回归） | STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5——电源去耦与地回流（迁移与回归）（STM32WB/WL → STM32U0/U5 · R04-002） |
| [r04-stm32-u0-u5-porting-003.md](./r04-stm32-u0-u5-porting-003.md) | 移植/验证 | stm32-u0-u5 | 电源/低功耗：复位与上电时序（迁移与回归） | STM32U0/U5 移植/验证速查表：从 STM32L1 迁到 STM32U0/U5——复位与上电时序（迁移与回归）（STM32L1 → STM32U0/U5 · R04-003） |
| [r04-stm32-wb-wl-pinout-001.md](./r04-stm32-wb-wl-pinout-001.md) | 引脚映射 | stm32-wb-wl | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | STM32WB/WL 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STM32WB55RGV6 · R04-001） |
| [r04-stm32-wb-wl-pinout-002.md](./r04-stm32-wb-wl-pinout-002.md) | 引脚映射 | stm32-wb-wl | 电机/执行器：步进电机脉冲与方向（引脚与电气） | STM32WB/WL 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STM32WB55CGU6 · R04-002） |
| [r04-stm32-wb-wl-pinout-003.md](./r04-stm32-wb-wl-pinout-003.md) | 引脚映射 | stm32-wb-wl | 电机/执行器：编码器 A/B 相输入（引脚与电气） | STM32WB/WL 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（Nucleo-WB55RG · R04-003） |
| [r04-stm32-wb-wl-pinout-004.md](./r04-stm32-wb-wl-pinout-004.md) | 引脚映射 | stm32-wb-wl | 电机/执行器：电机电流采样（引脚与电气） | STM32WB/WL 引脚映射速查表：电机电流采样（引脚与电气）（STM32WL55JCI6 · R04-004） |
| [r04-stm32-wb-wl-pinout-005.md](./r04-stm32-wb-wl-pinout-005.md) | 引脚映射 | stm32-wb-wl | 电机/执行器：限位开关与急停输入（引脚与电气） | STM32WB/WL 引脚映射速查表：限位开关与急停输入（引脚与电气）（STM32WL55JCI7 · R04-005） |
| [r04-stm32-wb-wl-pinout-006.md](./r04-stm32-wb-wl-pinout-006.md) | 引脚映射 | stm32-wb-wl | 电机/执行器：舵机供电与 PWM（引脚与电气） | STM32WB/WL 引脚映射速查表：舵机供电与 PWM（引脚与电气）（STM32WB55RGV6 · R04-006） |
| [r04-stm32-wb-wl-pinout-007.md](./r04-stm32-wb-wl-pinout-007.md) | 引脚映射 | stm32-wb-wl | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | STM32WB/WL 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STM32WB55CGU6 · R04-007） |
| [r04-stm32-wb-wl-periph-001.md](./r04-stm32-wb-wl-periph-001.md) | 外设/寄存器 | stm32-wb-wl | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | STM32WB/WL 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（STM32WB55RGV6 · R04-001） |
| [r04-stm32-wb-wl-periph-002.md](./r04-stm32-wb-wl-periph-002.md) | 外设/寄存器 | stm32-wb-wl | ADC/模拟采样：ADC 多通道扫描与 DMA（寄存器与配置） | STM32WB/WL 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（STM32WB55CGU6 · R04-002） |
| [r04-stm32-wb-wl-periph-003.md](./r04-stm32-wb-wl-periph-003.md) | 外设/寄存器 | stm32-wb-wl | ADC/模拟采样：ADC 校准与线性化（寄存器与配置） | STM32WB/WL 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（Nucleo-WB55RG · R04-003） |
| [r04-stm32-wb-wl-periph-004.md](./r04-stm32-wb-wl-periph-004.md) | 外设/寄存器 | stm32-wb-wl | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | STM32WB/WL 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（STM32WL55JCI6 · R04-004） |
| [r04-stm32-wb-wl-periph-005.md](./r04-stm32-wb-wl-periph-005.md) | 外设/寄存器 | stm32-wb-wl | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | STM32WB/WL 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（STM32WL55JCI7 · R04-005） |
| [r04-stm32-wb-wl-periph-006.md](./r04-stm32-wb-wl-periph-006.md) | 外设/寄存器 | stm32-wb-wl | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | STM32WB/WL 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（STM32WB55RGV6 · R04-006） |
| [r04-stm32-wb-wl-periph-007.md](./r04-stm32-wb-wl-periph-007.md) | 外设/寄存器 | stm32-wb-wl | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | STM32WB/WL 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（STM32WB55CGU6 · R04-007） |
| [r04-stm32-wb-wl-wiring-001.md](./r04-stm32-wb-wl-wiring-001.md) | 模块接线 | stm32-wb-wl | 电池/充电管理：欠压与过流保护（接线与保护） | STM32WB/WL 模块接线速查表：欠压与过流保护（接线与保护）（STM32WB55RGV6 · R04-001） |
| [r04-stm32-wb-wl-wiring-002.md](./r04-stm32-wb-wl-wiring-002.md) | 模块接线 | stm32-wb-wl | 电池/充电管理：电池保护板与均衡（接线与保护） | STM32WB/WL 模块接线速查表：电池保护板与均衡（接线与保护）（STM32WB55CGU6 · R04-002） |
| [r04-stm32-wb-wl-wiring-003.md](./r04-stm32-wb-wl-wiring-003.md) | 模块接线 | stm32-wb-wl | 电池/充电管理：电源路径与 USB 电池切换（接线与保护） | STM32WB/WL 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（Nucleo-WB55RG · R04-003） |
| [r04-stm32-wb-wl-wiring-004.md](./r04-stm32-wb-wl-wiring-004.md) | 模块接线 | stm32-wb-wl | 电池/充电管理：低功耗续航与休眠（接线与保护） | STM32WB/WL 模块接线速查表：低功耗续航与休眠（接线与保护）（STM32WL55JCI6 · R04-004） |
| [r04-stm32-wb-wl-toolchain-001.md](./r04-stm32-wb-wl-toolchain-001.md) | 工具链命令 | stm32-wb-wl | 电池/充电管理：低功耗续航与休眠（命令与验证） | STM32WB/WL 工具链命令速查表：低功耗续航与休眠（命令与验证）（STM32WB55RGV6 · R04-001） |
| [r04-stm32-wb-wl-toolchain-002.md](./r04-stm32-wb-wl-toolchain-002.md) | 工具链命令 | stm32-wb-wl | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | STM32WB/WL 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（STM32WB55CGU6 · R04-002） |
| [r04-stm32-wb-wl-toolchain-003.md](./r04-stm32-wb-wl-toolchain-003.md) | 工具链命令 | stm32-wb-wl | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | STM32WB/WL 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（Nucleo-WB55RG · R04-003） |
| [r04-stm32-wb-wl-toolchain-004.md](./r04-stm32-wb-wl-toolchain-004.md) | 工具链命令 | stm32-wb-wl | ADC/模拟采样：ADC 采样时间与输入阻抗（命令与验证） | STM32WB/WL 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（STM32WL55JCI6 · R04-004） |
| [r04-stm32-wb-wl-toolchain-005.md](./r04-stm32-wb-wl-toolchain-005.md) | 工具链命令 | stm32-wb-wl | ADC/模拟采样：ADC 分压采样与量程换算（命令与验证） | STM32WB/WL 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（STM32WL55JCI7 · R04-005） |
| [r04-stm32-wb-wl-toolchain-006.md](./r04-stm32-wb-wl-toolchain-006.md) | 工具链命令 | stm32-wb-wl | ADC/模拟采样：ADC 多通道扫描与 DMA（命令与验证） | STM32WB/WL 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（STM32WB55RGV6 · R04-006） |
| [r04-stm32-wb-wl-error-001.md](./r04-stm32-wb-wl-error-001.md) | 错误码 | stm32-wb-wl | 电源/低功耗：保险丝与反接保护（定位与恢复） | STM32WB/WL 错误码速查表：保险丝与反接保护（定位与恢复）（STM32WB55RGV6 · R04-001） |
| [r04-stm32-wb-wl-error-002.md](./r04-stm32-wb-wl-error-002.md) | 错误码 | stm32-wb-wl | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | STM32WB/WL 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（STM32WB55CGU6 · R04-002） |
| [r04-stm32-wb-wl-error-003.md](./r04-stm32-wb-wl-error-003.md) | 错误码 | stm32-wb-wl | 电机/执行器：H 桥互补 PWM 与死区（定位与恢复） | STM32WB/WL 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（Nucleo-WB55RG · R04-003） |
| [r04-stm32-wb-wl-error-004.md](./r04-stm32-wb-wl-error-004.md) | 错误码 | stm32-wb-wl | 电机/执行器：步进电机脉冲与方向（定位与恢复） | STM32WB/WL 错误码速查表：步进电机脉冲与方向（定位与恢复）（STM32WL55JCI6 · R04-004） |
| [r04-stm32-wb-wl-api-001.md](./r04-stm32-wb-wl-api-001.md) | API 对照 | stm32-wb-wl | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | STM32WB/WL API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32WB55RGV6 · R04-001） |
| [r04-stm32-wb-wl-api-002.md](./r04-stm32-wb-wl-api-002.md) | API 对照 | stm32-wb-wl | 电机/执行器：电机电流采样（API 与寄存器） | STM32WB/WL API 对照速查表：电机电流采样（API 与寄存器）（STM32WB55CGU6 · R04-002） |
| [r04-stm32-wb-wl-api-003.md](./r04-stm32-wb-wl-api-003.md) | API 对照 | stm32-wb-wl | 电机/执行器：限位开关与急停输入（API 与寄存器） | STM32WB/WL API 对照速查表：限位开关与急停输入（API 与寄存器）（Nucleo-WB55RG · R04-003） |
| [r04-stm32-wb-wl-api-004.md](./r04-stm32-wb-wl-api-004.md) | API 对照 | stm32-wb-wl | 电机/执行器：舵机供电与 PWM（API 与寄存器） | STM32WB/WL API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32WL55JCI6 · R04-004） |
| [r04-stm32-wb-wl-porting-001.md](./r04-stm32-wb-wl-porting-001.md) | 移植/验证 | stm32-wb-wl | 电源/低功耗：保险丝与反接保护（迁移与回归） | STM32WB/WL 移植/验证速查表：从 STM32H7 迁到 STM32WB/WL——保险丝与反接保护（迁移与回归）（STM32H7 → STM32WB/WL · R04-001） |
| [r04-stm32-wb-wl-porting-002.md](./r04-stm32-wb-wl-porting-002.md) | 移植/验证 | stm32-wb-wl | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | STM32WB/WL 移植/验证速查表：从 STM32F3 迁到 STM32WB/WL——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F3 → STM32WB/WL · R04-002） |
| [r04-stm32-wb-wl-porting-003.md](./r04-stm32-wb-wl-porting-003.md) | 移植/验证 | stm32-wb-wl | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | STM32WB/WL 移植/验证速查表：从 STM32G0 迁到 STM32WB/WL——H 桥互补 PWM 与死区（迁移与回归）（STM32G0 → STM32WB/WL · R04-003） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 700 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 18 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 96 |
| BLE/蓝牙低功耗（`ble`） | 81 |
| 以太网/LwIP（`ethernet`） | 79 |
| Thread/Zigbee/802.15.4（`thread`） | 83 |
| LoRaWAN/Sub-GHz（`lorawan`） | 85 |
| MQTT/HTTP/应用协议（`mqtt`） | 89 |
| TLS/DTLS/安全连接（`tls`） | 94 |
| TCP/UDP/IP/网络调试（`network`） | 93 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| stm32-f0 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f1 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 6、API 对照 7、移植/验证 4 |
| stm32-f2 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-f3 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f4 | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 8、移植/验证 5 |
| stm32-f7 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-g0 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |
| stm32-g4 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 7、API 对照 6、移植/验证 4 |
| stm32-h5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-h7 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 6、工具链命令 8、错误码 7、API 对照 7、移植/验证 5 |
| stm32-l0 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-l1 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-l4 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-l5 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-u0-u5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-wb-wl | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 6、错误码 4、API 对照 4、移植/验证 3 |
| stm32-mp1 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 4、错误码 3、API 对照 3、移植/验证 2 |
| stm32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 4、工具链命令 4、错误码 4、API 对照 4、移植/验证 2 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-stm32-cross-pinout-001.md](./r05-stm32-cross-pinout-001.md) | 引脚映射 | stm32-cross | BLE/蓝牙低功耗：BLE OTA/DFU | STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：BLE OTA/DFU（STM32F1 ↔ STM32F4 · R05-001） |
| [r05-stm32-cross-pinout-002.md](./r05-stm32-cross-pinout-002.md) | 引脚映射 | stm32-cross | 以太网/LwIP：以太网变压器与 RJ45 接线 | STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：以太网变压器与 RJ45 接线（STM32F1 ↔ STM32G4 · R05-002） |
| [r05-stm32-cross-pinout-003.md](./r05-stm32-cross-pinout-003.md) | 引脚映射 | stm32-cross | Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存 | STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：Thread 与 Wi-Fi 共存（STM32F1 ↔ STM32H7 · R05-003） |
| [r05-stm32-cross-pinout-004.md](./r05-stm32-cross-pinout-004.md) | 引脚映射 | stm32-cross | LoRaWAN/Sub-GHz：LoRa 低功耗测量与电池寿命 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：LoRa 低功耗测量与电池寿命（STM32F1 ↔ STM32L4/L4+ · R05-004） |
| [r05-stm32-cross-pinout-005.md](./r05-stm32-cross-pinout-005.md) | 引脚映射 | stm32-cross | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | STM32 跨系列｜STM32F1 ↔ STM32G0 引脚映射速查表：MQTT 抓包（Wireshark/tshark）（STM32F1 ↔ STM32G0 · R05-005） |
| [r05-stm32-cross-pinout-006.md](./r05-stm32-cross-pinout-006.md) | 引脚映射 | stm32-cross | TLS/DTLS/安全连接：安全启动与密钥存储 | STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：安全启动与密钥存储（STM32F4 ↔ STM32G4 · R05-006） |
| [r05-stm32-cross-periph-001.md](./r05-stm32-cross-periph-001.md) | 外设/寄存器 | stm32-cross | TLS/DTLS/安全连接：TLS 会话恢复与内存 | STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：TLS 会话恢复与内存（STM32F1 ↔ STM32H7 · R05-001） |
| [r05-stm32-cross-periph-002.md](./r05-stm32-cross-periph-002.md) | 外设/寄存器 | stm32-cross | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：TCP Keepalive 与重连（STM32F1 ↔ STM32L4/L4+ · R05-002） |
| [r05-stm32-cross-periph-003.md](./r05-stm32-cross-periph-003.md) | 外设/寄存器 | stm32-cross | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：Wi-Fi 低功耗 Modem-sleep/TWT（STM32F1 ↔ STM32G0 · R05-003） |
| [r05-stm32-cross-periph-004.md](./r05-stm32-cross-periph-004.md) | 外设/寄存器 | stm32-cross | BLE/蓝牙低功耗：BLE Beacon/iBeacon | STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：BLE Beacon/iBeacon（STM32F4 ↔ STM32G4 · R05-004） |
| [r05-stm32-cross-periph-005.md](./r05-stm32-cross-periph-005.md) | 外设/寄存器 | stm32-cross | 以太网/LwIP：W5500 Socket 寄存器与中断 | STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：W5500 Socket 寄存器与中断（STM32F4 ↔ STM32H7 · R05-005） |
| [r05-stm32-cross-periph-006.md](./r05-stm32-cross-periph-006.md) | 外设/寄存器 | stm32-cross | Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：802.15.4 帧格式与 ACK（STM32F4 ↔ STM32L4/L4+ · R05-006） |
| [r05-stm32-cross-wiring-001.md](./r05-stm32-cross-wiring-001.md) | 模块接线 | stm32-cross | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：MQTT 网关桥接 BLE/Modbus（STM32F1 ↔ STM32G0 · R05-001） |
| [r05-stm32-cross-wiring-002.md](./r05-stm32-cross-wiring-002.md) | 模块接线 | stm32-cross | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：TLS 内存/栈占用优化（STM32F4 ↔ STM32G4 · R05-002） |
| [r05-stm32-cross-wiring-003.md](./r05-stm32-cross-wiring-003.md) | 模块接线 | stm32-cross | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：代理 HTTP_PROXY 与 TLS（STM32F4 ↔ STM32H7 · R05-003） |
| [r05-stm32-cross-wiring-004.md](./r05-stm32-cross-wiring-004.md) | 模块接线 | stm32-cross | Wi-Fi/802.11：Wi-Fi 企业级 802.1X（按支持） | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：Wi-Fi 企业级 802.1X（按支持）（STM32F4 ↔ STM32L4/L4+ · R05-004） |
| [r05-stm32-cross-toolchain-001.md](./r05-stm32-cross-toolchain-001.md) | 工具链命令 | stm32-cross | BLE/蓝牙低功耗：BLE 天线匹配与净空 | STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：BLE 天线匹配与净空（STM32F4 ↔ STM32H7 · R05-001） |
| [r05-stm32-cross-toolchain-002.md](./r05-stm32-cross-toolchain-002.md) | 工具链命令 | stm32-cross | 以太网/LwIP：以太网低功耗/唤醒（按型号） | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：以太网低功耗/唤醒（按型号）（STM32F4 ↔ STM32L4/L4+ · R05-002） |
| [r05-stm32-cross-toolchain-003.md](./r05-stm32-cross-toolchain-003.md) | 工具链命令 | stm32-cross | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：Thread 安全与密钥轮换（STM32F4 ↔ STM32G0 · R05-003） |
| [r05-stm32-cross-toolchain-004.md](./r05-stm32-cross-toolchain-004.md) | 工具链命令 | stm32-cross | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：LoRaWAN 固件 OTA（按支持）（STM32G4 ↔ STM32H7 · R05-004） |
| [r05-stm32-cross-error-001.md](./r05-stm32-cross-error-001.md) | 错误码 | stm32-cross | BLE/蓝牙低功耗：BLE Notify/Indicate 通知 | STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：BLE Notify/Indicate 通知（STM32F4 ↔ STM32G0 · R05-001） |
| [r05-stm32-cross-error-002.md](./r05-stm32-cross-error-002.md) | 错误码 | stm32-cross | 以太网/LwIP：LwIP DHCP 客户端 | STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：LwIP DHCP 客户端（STM32G4 ↔ STM32H7 · R05-002） |
| [r05-stm32-cross-error-003.md](./r05-stm32-cross-error-003.md) | 错误码 | stm32-cross | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：Thread IPv6 地址与 SRP（STM32G4 ↔ STM32L4/L4+ · R05-003） |
| [r05-stm32-cross-error-004.md](./r05-stm32-cross-error-004.md) | 错误码 | stm32-cross | LoRaWAN/Sub-GHz：LoRaWAN 确认帧 ACK 与重传 | STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：LoRaWAN 确认帧 ACK 与重传（STM32G4 ↔ STM32G0 · R05-004） |
| [r05-stm32-cross-api-001.md](./r05-stm32-cross-api-001.md) | API 对照 | stm32-cross | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：MQTT over TLS 与 8883（STM32G4 ↔ STM32L4/L4+ · R05-001） |
| [r05-stm32-cross-api-002.md](./r05-stm32-cross-api-002.md) | API 对照 | stm32-cross | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32G4 ↔ STM32G0 · R05-002） |
| [r05-stm32-cross-api-003.md](./r05-stm32-cross-api-003.md) | API 对照 | stm32-cross | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：网络抓包 tcpdump/Wireshark（STM32H7 ↔ STM32L4/L4+ · R05-003） |
| [r05-stm32-cross-api-004.md](./r05-stm32-cross-api-004.md) | API 对照 | stm32-cross | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：Wi-Fi 2.4 GHz 频段选择（STM32H7 ↔ STM32G0 · R05-004） |
| [r05-stm32-cross-porting-001.md](./r05-stm32-cross-porting-001.md) | 移植/验证 | stm32-cross | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——外接 AT 网关：弱网/丢包/延迟模拟 tc netem（R05-001） |
| [r05-stm32-cross-porting-002.md](./r05-stm32-cross-porting-002.md) | 移植/验证 | stm32-cross | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（R05-002） |
| [r05-stm32-f0-pinout-001.md](./r05-stm32-f0-pinout-001.md) | 引脚映射 | stm32-f0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | STM32F0 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STM32F030F4P6 · R05-001） |
| [r05-stm32-f0-pinout-002.md](./r05-stm32-f0-pinout-002.md) | 引脚映射 | stm32-f0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | STM32F0 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（STM32F030C8T6 · R05-002） |
| [r05-stm32-f0-pinout-003.md](./r05-stm32-f0-pinout-003.md) | 引脚映射 | stm32-f0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | STM32F0 引脚映射速查表：外接 AT 网关：MQTT 断线重连与退避（STM32F072CBT6 · R05-003） |
| [r05-stm32-f0-pinout-004.md](./r05-stm32-f0-pinout-004.md) | 引脚映射 | stm32-f0 | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | STM32F0 引脚映射速查表：外接 AT 网关：DTLS 与 UDP 安全（Nucleo-F030R8 · R05-004） |
| [r05-stm32-f0-pinout-005.md](./r05-stm32-f0-pinout-005.md) | 引脚映射 | stm32-f0 | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | STM32F0 引脚映射速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（STM32F070F6P6 · R05-005） |
| [r05-stm32-f0-pinout-006.md](./r05-stm32-f0-pinout-006.md) | 引脚映射 | stm32-f0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STM32F0 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（STM32F030F4P6 · R05-006） |
| [r05-stm32-f0-pinout-007.md](./r05-stm32-f0-pinout-007.md) | 引脚映射 | stm32-f0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | STM32F0 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（STM32F030C8T6 · R05-007） |
| [r05-stm32-f0-periph-001.md](./r05-stm32-f0-periph-001.md) | 外设/寄存器 | stm32-f0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32F0 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32F030C8T6 · R05-001） |
| [r05-stm32-f0-periph-002.md](./r05-stm32-f0-periph-002.md) | 外设/寄存器 | stm32-f0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32F0 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（STM32F072CBT6 · R05-002） |
| [r05-stm32-f0-periph-003.md](./r05-stm32-f0-periph-003.md) | 外设/寄存器 | stm32-f0 | MQTT/HTTP/应用协议：外接 AT 网关：WebSocket 与即时消息 | STM32F0 外设/寄存器速查表：外接 AT 网关：WebSocket 与即时消息（Nucleo-F030R8 · R05-003） |
| [r05-stm32-f0-periph-004.md](./r05-stm32-f0-periph-004.md) | 外设/寄存器 | stm32-f0 | TLS/DTLS/安全连接：外接 AT 网关：HTTPS OTA 签名与防回滚 | STM32F0 外设/寄存器速查表：外接 AT 网关：HTTPS OTA 签名与防回滚（STM32F070F6P6 · R05-004） |
| [r05-stm32-f0-periph-005.md](./r05-stm32-f0-periph-005.md) | 外设/寄存器 | stm32-f0 | TCP/UDP/IP/网络调试：外接 AT 网关：iperf3 吞吐与丢包 | STM32F0 外设/寄存器速查表：外接 AT 网关：iperf3 吞吐与丢包（STM32F030F4P6 · R05-005） |
| [r05-stm32-f0-periph-006.md](./r05-stm32-f0-periph-006.md) | 外设/寄存器 | stm32-f0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | STM32F0 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（STM32F030C8T6 · R05-006） |
| [r05-stm32-f0-periph-007.md](./r05-stm32-f0-periph-007.md) | 外设/寄存器 | stm32-f0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | STM32F0 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（STM32F072CBT6 · R05-007） |
| [r05-stm32-f0-wiring-001.md](./r05-stm32-f0-wiring-001.md) | 模块接线 | stm32-f0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32F0 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32F072CBT6 · R05-001） |
| [r05-stm32-f0-wiring-002.md](./r05-stm32-f0-wiring-002.md) | 模块接线 | stm32-f0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STM32F0 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（Nucleo-F030R8 · R05-002） |
| [r05-stm32-f0-wiring-003.md](./r05-stm32-f0-wiring-003.md) | 模块接线 | stm32-f0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | STM32F0 模块接线速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（STM32F070F6P6 · R05-003） |
| [r05-stm32-f0-wiring-004.md](./r05-stm32-f0-wiring-004.md) | 模块接线 | stm32-f0 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | STM32F0 模块接线速查表：外接模组 TLS 内存与证书槽位优化（STM32F030F4P6 · R05-004） |
| [r05-stm32-f0-toolchain-001.md](./r05-stm32-f0-toolchain-001.md) | 工具链命令 | stm32-f0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | STM32F0 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（Nucleo-F030R8 · R05-001） |
| [r05-stm32-f0-toolchain-002.md](./r05-stm32-f0-toolchain-002.md) | 工具链命令 | stm32-f0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | STM32F0 工具链命令速查表：外接 AT 网关：MQTT over TLS 与 8883（STM32F070F6P6 · R05-002） |
| [r05-stm32-f0-toolchain-003.md](./r05-stm32-f0-toolchain-003.md) | 工具链命令 | stm32-f0 | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | STM32F0 工具链命令速查表：外接模组加密能力与主控硬件加密（按型号）（STM32F030F4P6 · R05-003） |
| [r05-stm32-f0-toolchain-004.md](./r05-stm32-f0-toolchain-004.md) | 工具链命令 | stm32-f0 | TCP/UDP/IP/网络调试：外接 AT 网关：网络抓包 tcpdump/Wireshark | STM32F0 工具链命令速查表：外接 AT 网关：网络抓包 tcpdump/Wireshark（STM32F030C8T6 · R05-004） |
| [r05-stm32-f0-toolchain-005.md](./r05-stm32-f0-toolchain-005.md) | 工具链命令 | stm32-f0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | STM32F0 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32F072CBT6 · R05-005） |
| [r05-stm32-f0-error-001.md](./r05-stm32-f0-error-001.md) | 错误码 | stm32-f0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | STM32F0 错误码速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（STM32F070F6P6 · R05-001） |
| [r05-stm32-f0-error-002.md](./r05-stm32-f0-error-002.md) | 错误码 | stm32-f0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STM32F0 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STM32F030F4P6 · R05-002） |
| [r05-stm32-f0-error-003.md](./r05-stm32-f0-error-003.md) | 错误码 | stm32-f0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STM32F0 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STM32F030C8T6 · R05-003） |
| [r05-stm32-f0-error-004.md](./r05-stm32-f0-error-004.md) | 错误码 | stm32-f0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STM32F0 错误码速查表：外接 AT 网关：MQTT 客户端 ID 冲突（STM32F072CBT6 · R05-004） |
| [r05-stm32-f0-error-005.md](./r05-stm32-f0-error-005.md) | 错误码 | stm32-f0 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32F0 错误码速查表：AT 模组 SSL 配置（AT+CIPSSL）（Nucleo-F030R8 · R05-005） |
| [r05-stm32-f0-api-001.md](./r05-stm32-f0-api-001.md) | API 对照 | stm32-f0 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | STM32F0 API 对照速查表：外接 AT 网关：DHCP 客户端与租约（STM32F030F4P6 · R05-001） |
| [r05-stm32-f0-api-002.md](./r05-stm32-f0-api-002.md) | API 对照 | stm32-f0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | STM32F0 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（STM32F030C8T6 · R05-002） |
| [r05-stm32-f0-api-003.md](./r05-stm32-f0-api-003.md) | API 对照 | stm32-f0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | STM32F0 API 对照速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（STM32F072CBT6 · R05-003） |
| [r05-stm32-f0-api-004.md](./r05-stm32-f0-api-004.md) | API 对照 | stm32-f0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | STM32F0 API 对照速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（Nucleo-F030R8 · R05-004） |
| [r05-stm32-f0-porting-001.md](./r05-stm32-f0-porting-001.md) | 移植/验证 | stm32-f0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | STM32F0 移植/验证速查表：从 STM32F2 迁到 STM32F0——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（STM32F2 → STM32F0 · R05-001） |
| [r05-stm32-f0-porting-002.md](./r05-stm32-f0-porting-002.md) | 移植/验证 | stm32-f0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | STM32F0 移植/验证速查表：从 STM32H7 迁到 STM32F0——外接 AT 网关：MQTT over TLS 与 8883（STM32H7 → STM32F0 · R05-002） |
| [r05-stm32-f0-porting-003.md](./r05-stm32-f0-porting-003.md) | 移植/验证 | stm32-f0 | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | STM32F0 移植/验证速查表：从 STM32G0 迁到 STM32F0——外接模组加密能力与主控硬件加密（按型号）（STM32G0 → STM32F0 · R05-003） |
| [r05-stm32-f1-pinout-001.md](./r05-stm32-f1-pinout-001.md) | 引脚映射 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | STM32F1 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STM32F103C8T6 · R05-001） |
| [r05-stm32-f1-pinout-002.md](./r05-stm32-f1-pinout-002.md) | 引脚映射 | stm32-f1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | STM32F1 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（STM32F103RBT6 · R05-002） |
| [r05-stm32-f1-pinout-003.md](./r05-stm32-f1-pinout-003.md) | 引脚映射 | stm32-f1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | STM32F1 引脚映射速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（STM32F103ZET6 · R05-003） |
| [r05-stm32-f1-pinout-004.md](./r05-stm32-f1-pinout-004.md) | 引脚映射 | stm32-f1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | STM32F1 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（Blue Pill F103C8T6 · R05-004） |
| [r05-stm32-f1-pinout-005.md](./r05-stm32-f1-pinout-005.md) | 引脚映射 | stm32-f1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | STM32F1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（Nucleo-F103RB · R05-005） |
| [r05-stm32-f1-pinout-006.md](./r05-stm32-f1-pinout-006.md) | 引脚映射 | stm32-f1 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | STM32F1 引脚映射速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（STM32F103C8T6 · R05-006） |
| [r05-stm32-f1-pinout-007.md](./r05-stm32-f1-pinout-007.md) | 引脚映射 | stm32-f1 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | STM32F1 引脚映射速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（STM32F103RBT6 · R05-007） |
| [r05-stm32-f1-pinout-008.md](./r05-stm32-f1-pinout-008.md) | 引脚映射 | stm32-f1 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | STM32F1 引脚映射速查表：外接 AT 网关：DHCP 客户端与租约（STM32F103ZET6 · R05-008） |
| [r05-stm32-f1-pinout-009.md](./r05-stm32-f1-pinout-009.md) | 引脚映射 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | STM32F1 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（Blue Pill F103C8T6 · R05-009） |
| [r05-stm32-f1-pinout-010.md](./r05-stm32-f1-pinout-010.md) | 引脚映射 | stm32-f1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | STM32F1 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（Nucleo-F103RB · R05-010） |
| [r05-stm32-f1-periph-001.md](./r05-stm32-f1-periph-001.md) | 外设/寄存器 | stm32-f1 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | STM32F1 外设/寄存器速查表：外接 AT 网关：TCP Keepalive 与重连（STM32F103RBT6 · R05-001） |
| [r05-stm32-f1-periph-002.md](./r05-stm32-f1-periph-002.md) | 外设/寄存器 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | STM32F1 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STM32F103ZET6 · R05-002） |
| [r05-stm32-f1-periph-003.md](./r05-stm32-f1-periph-003.md) | 外设/寄存器 | stm32-f1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | STM32F1 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（Blue Pill F103C8T6 · R05-003） |
| [r05-stm32-f1-periph-004.md](./r05-stm32-f1-periph-004.md) | 外设/寄存器 | stm32-f1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | STM32F1 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（Nucleo-F103RB · R05-004） |
| [r05-stm32-f1-periph-005.md](./r05-stm32-f1-periph-005.md) | 外设/寄存器 | stm32-f1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32F1 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32F103C8T6 · R05-005） |
| [r05-stm32-f1-periph-006.md](./r05-stm32-f1-periph-006.md) | 外设/寄存器 | stm32-f1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STM32F1 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（STM32F103RBT6 · R05-006） |
| [r05-stm32-f1-periph-007.md](./r05-stm32-f1-periph-007.md) | 外设/寄存器 | stm32-f1 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | STM32F1 外设/寄存器速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（STM32F103ZET6 · R05-007） |
| [r05-stm32-f1-periph-008.md](./r05-stm32-f1-periph-008.md) | 外设/寄存器 | stm32-f1 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | STM32F1 外设/寄存器速查表：外接模组 TLS 内存与证书槽位优化（Blue Pill F103C8T6 · R05-008） |
| [r05-stm32-f1-periph-009.md](./r05-stm32-f1-periph-009.md) | 外设/寄存器 | stm32-f1 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | STM32F1 外设/寄存器速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（Nucleo-F103RB · R05-009） |
| [r05-stm32-f1-periph-010.md](./r05-stm32-f1-periph-010.md) | 外设/寄存器 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | STM32F1 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（STM32F103C8T6 · R05-010） |
| [r05-stm32-f1-wiring-001.md](./r05-stm32-f1-wiring-001.md) | 模块接线 | stm32-f1 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | STM32F1 模块接线速查表：外接 AT 网关：MQTT over TLS 端口 8883（STM32F103ZET6 · R05-001） |
| [r05-stm32-f1-wiring-002.md](./r05-stm32-f1-wiring-002.md) | 模块接线 | stm32-f1 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | STM32F1 模块接线速查表：外接 AT 网关：防火墙 nftables/iptables（Blue Pill F103C8T6 · R05-002） |
| [r05-stm32-f1-wiring-003.md](./r05-stm32-f1-wiring-003.md) | 模块接线 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | STM32F1 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（Nucleo-F103RB · R05-003） |
| [r05-stm32-f1-wiring-004.md](./r05-stm32-f1-wiring-004.md) | 模块接线 | stm32-f1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | STM32F1 模块接线速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（STM32F103C8T6 · R05-004） |
| [r05-stm32-f1-wiring-005.md](./r05-stm32-f1-wiring-005.md) | 模块接线 | stm32-f1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | STM32F1 模块接线速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（STM32F103RBT6 · R05-005） |
| [r05-stm32-f1-wiring-006.md](./r05-stm32-f1-wiring-006.md) | 模块接线 | stm32-f1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | STM32F1 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（STM32F103ZET6 · R05-006） |
| [r05-stm32-f1-toolchain-001.md](./r05-stm32-f1-toolchain-001.md) | 工具链命令 | stm32-f1 | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | STM32F1 工具链命令速查表：外接 AT 网关：网络命名空间/容器网络（Blue Pill F103C8T6 · R05-001） |
| [r05-stm32-f1-toolchain-002.md](./r05-stm32-f1-toolchain-002.md) | 工具链命令 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | STM32F1 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（Nucleo-F103RB · R05-002） |
| [r05-stm32-f1-toolchain-003.md](./r05-stm32-f1-toolchain-003.md) | 工具链命令 | stm32-f1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | STM32F1 工具链命令速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（STM32F103C8T6 · R05-003） |
| [r05-stm32-f1-toolchain-004.md](./r05-stm32-f1-toolchain-004.md) | 工具链命令 | stm32-f1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | STM32F1 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（STM32F103RBT6 · R05-004） |
| [r05-stm32-f1-toolchain-005.md](./r05-stm32-f1-toolchain-005.md) | 工具链命令 | stm32-f1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | STM32F1 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（STM32F103ZET6 · R05-005） |
| [r05-stm32-f1-toolchain-006.md](./r05-stm32-f1-toolchain-006.md) | 工具链命令 | stm32-f1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | STM32F1 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（Blue Pill F103C8T6 · R05-006） |
| [r05-stm32-f1-toolchain-007.md](./r05-stm32-f1-toolchain-007.md) | 工具链命令 | stm32-f1 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | STM32F1 工具链命令速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain（Nucleo-F103RB · R05-007） |
| [r05-stm32-f1-error-001.md](./r05-stm32-f1-error-001.md) | 错误码 | stm32-f1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | STM32F1 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（Nucleo-F103RB · R05-001） |
| [r05-stm32-f1-error-002.md](./r05-stm32-f1-error-002.md) | 错误码 | stm32-f1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | STM32F1 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（STM32F103C8T6 · R05-002） |
| [r05-stm32-f1-error-003.md](./r05-stm32-f1-error-003.md) | 错误码 | stm32-f1 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | STM32F1 错误码速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（STM32F103RBT6 · R05-003） |
| [r05-stm32-f1-error-004.md](./r05-stm32-f1-error-004.md) | 错误码 | stm32-f1 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | STM32F1 错误码速查表：外接 AT 网关：随机数熵源与 RNG（STM32F103ZET6 · R05-004） |
| [r05-stm32-f1-error-005.md](./r05-stm32-f1-error-005.md) | 错误码 | stm32-f1 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | STM32F1 错误码速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（Blue Pill F103C8T6 · R05-005） |
| [r05-stm32-f1-error-006.md](./r05-stm32-f1-error-006.md) | 错误码 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STM32F1 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（Nucleo-F103RB · R05-006） |
| [r05-stm32-f1-api-001.md](./r05-stm32-f1-api-001.md) | API 对照 | stm32-f1 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | STM32F1 API 对照速查表：外接 AT 网关：MQTT 断线重连与退避（STM32F103C8T6 · R05-001） |
| [r05-stm32-f1-api-002.md](./r05-stm32-f1-api-002.md) | API 对照 | stm32-f1 | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | STM32F1 API 对照速查表：外接 AT 网关：DTLS 与 UDP 安全（STM32F103RBT6 · R05-002） |
| [r05-stm32-f1-api-003.md](./r05-stm32-f1-api-003.md) | API 对照 | stm32-f1 | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | STM32F1 API 对照速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（STM32F103ZET6 · R05-003） |
| [r05-stm32-f1-api-004.md](./r05-stm32-f1-api-004.md) | API 对照 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STM32F1 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（Blue Pill F103C8T6 · R05-004） |
| [r05-stm32-f1-api-005.md](./r05-stm32-f1-api-005.md) | API 对照 | stm32-f1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | STM32F1 API 对照速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（Nucleo-F103RB · R05-005） |
| [r05-stm32-f1-api-006.md](./r05-stm32-f1-api-006.md) | API 对照 | stm32-f1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | STM32F1 API 对照速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（STM32F103C8T6 · R05-006） |
| [r05-stm32-f1-api-007.md](./r05-stm32-f1-api-007.md) | API 对照 | stm32-f1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | STM32F1 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（STM32F103RBT6 · R05-007） |
| [r05-stm32-f1-porting-001.md](./r05-stm32-f1-porting-001.md) | 移植/验证 | stm32-f1 | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | STM32F1 移植/验证速查表：从 STM32F3 迁到 STM32F1——外接 AT 网关：ICMP ping 与连通性（STM32F3 → STM32F1 · R05-001） |
| [r05-stm32-f1-porting-002.md](./r05-stm32-f1-porting-002.md) | 移植/验证 | stm32-f1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | STM32F1 移植/验证速查表：从 STM32F2 迁到 STM32F1——外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（STM32F2 → STM32F1 · R05-002） |
| [r05-stm32-f1-porting-003.md](./r05-stm32-f1-porting-003.md) | 移植/验证 | stm32-f1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | STM32F1 移植/验证速查表：从 STM32WB/WL 迁到 STM32F1——外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（STM32WB/WL → STM32F1 · R05-003） |
| [r05-stm32-f1-porting-004.md](./r05-stm32-f1-porting-004.md) | 移植/验证 | stm32-f1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | STM32F1 移植/验证速查表：从 STM32L1 迁到 STM32F1——外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（STM32L1 → STM32F1 · R05-004） |
| [r05-stm32-f2-pinout-001.md](./r05-stm32-f2-pinout-001.md) | 引脚映射 | stm32-f2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32F2 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32F205RGT6 · R05-001） |
| [r05-stm32-f2-pinout-002.md](./r05-stm32-f2-pinout-002.md) | 引脚映射 | stm32-f2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32F2 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（STM32F207ZGT6 · R05-002） |
| [r05-stm32-f2-pinout-003.md](./r05-stm32-f2-pinout-003.md) | 引脚映射 | stm32-f2 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | STM32F2 引脚映射速查表：WebSocket 与即时消息（STM32F215RET6 · R05-003） |
| [r05-stm32-f2-pinout-004.md](./r05-stm32-f2-pinout-004.md) | 引脚映射 | stm32-f2 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | STM32F2 引脚映射速查表：HTTPS OTA 签名与防回滚（STM32F205RBT6 · R05-004） |
| [r05-stm32-f2-pinout-005.md](./r05-stm32-f2-pinout-005.md) | 引脚映射 | stm32-f2 | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | STM32F2 引脚映射速查表：iperf3 吞吐与丢包（STM32F207VGT6 · R05-005） |
| [r05-stm32-f2-pinout-006.md](./r05-stm32-f2-pinout-006.md) | 引脚映射 | stm32-f2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | STM32F2 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（STM32F205RGT6 · R05-006） |
| [r05-stm32-f2-periph-001.md](./r05-stm32-f2-periph-001.md) | 外设/寄存器 | stm32-f2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | STM32F2 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（STM32F207ZGT6 · R05-001） |
| [r05-stm32-f2-periph-002.md](./r05-stm32-f2-periph-002.md) | 外设/寄存器 | stm32-f2 | 以太网/LwIP：以太网吞吐与丢包测试 | STM32F2 外设/寄存器速查表：以太网吞吐与丢包测试（STM32F215RET6 · R05-002） |
| [r05-stm32-f2-periph-003.md](./r05-stm32-f2-periph-003.md) | 外设/寄存器 | stm32-f2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | STM32F2 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（STM32F205RBT6 · R05-003） |
| [r05-stm32-f2-periph-004.md](./r05-stm32-f2-periph-004.md) | 外设/寄存器 | stm32-f2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | STM32F2 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（STM32F207VGT6 · R05-004） |
| [r05-stm32-f2-periph-005.md](./r05-stm32-f2-periph-005.md) | 外设/寄存器 | stm32-f2 | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | STM32F2 外设/寄存器速查表：MQTT 吞吐与内存预算（STM32F205RGT6 · R05-005） |
| [r05-stm32-f2-periph-006.md](./r05-stm32-f2-periph-006.md) | 外设/寄存器 | stm32-f2 | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | STM32F2 外设/寄存器速查表：TLS 1.2/1.3 握手与证书链（STM32F207ZGT6 · R05-006） |
| [r05-stm32-f2-wiring-001.md](./r05-stm32-f2-wiring-001.md) | 模块接线 | stm32-f2 | TLS/DTLS/安全连接：随机数熵源与 RNG | STM32F2 模块接线速查表：随机数熵源与 RNG（STM32F215RET6 · R05-001） |
| [r05-stm32-f2-wiring-002.md](./r05-stm32-f2-wiring-002.md) | 模块接线 | stm32-f2 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | STM32F2 模块接线速查表：弱网/丢包/延迟模拟 tc netem（STM32F205RBT6 · R05-002） |
| [r05-stm32-f2-wiring-003.md](./r05-stm32-f2-wiring-003.md) | 模块接线 | stm32-f2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STM32F2 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（STM32F207VGT6 · R05-003） |
| [r05-stm32-f2-toolchain-001.md](./r05-stm32-f2-toolchain-001.md) | 工具链命令 | stm32-f2 | TLS/DTLS/安全连接：SNI 与主机名校验 | STM32F2 工具链命令速查表：SNI 与主机名校验（STM32F205RBT6 · R05-001） |
| [r05-stm32-f2-toolchain-002.md](./r05-stm32-f2-toolchain-002.md) | 工具链命令 | stm32-f2 | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | STM32F2 工具链命令速查表：ICMP ping 与连通性（STM32F207VGT6 · R05-002） |
| [r05-stm32-f2-toolchain-003.md](./r05-stm32-f2-toolchain-003.md) | 工具链命令 | stm32-f2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | STM32F2 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（STM32F205RGT6 · R05-003） |
| [r05-stm32-f2-toolchain-004.md](./r05-stm32-f2-toolchain-004.md) | 工具链命令 | stm32-f2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | STM32F2 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（STM32F207ZGT6 · R05-004） |
| [r05-stm32-f2-error-001.md](./r05-stm32-f2-error-001.md) | 错误码 | stm32-f2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STM32F2 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STM32F207VGT6 · R05-001） |
| [r05-stm32-f2-error-002.md](./r05-stm32-f2-error-002.md) | 错误码 | stm32-f2 | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | STM32F2 错误码速查表：MQTT PUBLISH QoS0/1/2（STM32F205RGT6 · R05-002） |
| [r05-stm32-f2-error-003.md](./r05-stm32-f2-error-003.md) | 错误码 | stm32-f2 | TLS/DTLS/安全连接：CA 证书与时间校验 | STM32F2 错误码速查表：CA 证书与时间校验（STM32F207ZGT6 · R05-003） |
| [r05-stm32-f2-error-004.md](./r05-stm32-f2-error-004.md) | 错误码 | stm32-f2 | TCP/UDP/IP/网络调试：DNS 解析与缓存 | STM32F2 错误码速查表：DNS 解析与缓存（STM32F215RET6 · R05-004） |
| [r05-stm32-f2-api-001.md](./r05-stm32-f2-api-001.md) | API 对照 | stm32-f2 | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | STM32F2 API 对照速查表：MQTT over TLS 与 8883（STM32F205RGT6 · R05-001） |
| [r05-stm32-f2-api-002.md](./r05-stm32-f2-api-002.md) | API 对照 | stm32-f2 | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | STM32F2 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32F207ZGT6 · R05-002） |
| [r05-stm32-f2-api-003.md](./r05-stm32-f2-api-003.md) | API 对照 | stm32-f2 | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | STM32F2 API 对照速查表：网络抓包 tcpdump/Wireshark（STM32F215RET6 · R05-003） |
| [r05-stm32-f2-api-004.md](./r05-stm32-f2-api-004.md) | API 对照 | stm32-f2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | STM32F2 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32F205RBT6 · R05-004） |
| [r05-stm32-f2-porting-001.md](./r05-stm32-f2-porting-001.md) | 移植/验证 | stm32-f2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32F2 移植/验证速查表：从 STM32H5 迁到 STM32F2——外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（STM32H5 → STM32F2 · R05-001） |
| [r05-stm32-f2-porting-002.md](./r05-stm32-f2-porting-002.md) | 移植/验证 | stm32-f2 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | STM32F2 移植/验证速查表：从 STM32MP1 迁到 STM32F2——WebSocket 与即时消息（STM32MP1 → STM32F2 · R05-002） |
| [r05-stm32-f2-porting-003.md](./r05-stm32-f2-porting-003.md) | 移植/验证 | stm32-f2 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | STM32F2 移植/验证速查表：从 STM32L0 迁到 STM32F2——HTTPS OTA 签名与防回滚（STM32L0 → STM32F2 · R05-003） |
| [r05-stm32-f3-pinout-001.md](./r05-stm32-f3-pinout-001.md) | 引脚映射 | stm32-f3 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32F3 引脚映射速查表：AT 模组 SSL 配置（AT+CIPSSL）（STM32F303RCT6 · R05-001） |
| [r05-stm32-f3-pinout-002.md](./r05-stm32-f3-pinout-002.md) | 引脚映射 | stm32-f3 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STM32F3 引脚映射速查表：外接 AT 网关：路由与默认网关（STM32F303VCT6 · R05-002） |
| [r05-stm32-f3-pinout-003.md](./r05-stm32-f3-pinout-003.md) | 引脚映射 | stm32-f3 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STM32F3 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STM32F334R8T6 · R05-003） |
| [r05-stm32-f3-pinout-004.md](./r05-stm32-f3-pinout-004.md) | 引脚映射 | stm32-f3 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | STM32F3 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（Nucleo-F303RE · R05-004） |
| [r05-stm32-f3-pinout-005.md](./r05-stm32-f3-pinout-005.md) | 引脚映射 | stm32-f3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | STM32F3 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（STM32F302R8T6 · R05-005） |
| [r05-stm32-f3-pinout-006.md](./r05-stm32-f3-pinout-006.md) | 引脚映射 | stm32-f3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | STM32F3 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（STM32F303RCT6 · R05-006） |
| [r05-stm32-f3-pinout-007.md](./r05-stm32-f3-pinout-007.md) | 引脚映射 | stm32-f3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | STM32F3 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（STM32F303VCT6 · R05-007） |
| [r05-stm32-f3-periph-001.md](./r05-stm32-f3-periph-001.md) | 外设/寄存器 | stm32-f3 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | STM32F3 外设/寄存器速查表：外接 AT 网关：TCP Keepalive 与重连（STM32F303VCT6 · R05-001） |
| [r05-stm32-f3-periph-002.md](./r05-stm32-f3-periph-002.md) | 外设/寄存器 | stm32-f3 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | STM32F3 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STM32F334R8T6 · R05-002） |
| [r05-stm32-f3-periph-003.md](./r05-stm32-f3-periph-003.md) | 外设/寄存器 | stm32-f3 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | STM32F3 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（Nucleo-F303RE · R05-003） |
| [r05-stm32-f3-periph-004.md](./r05-stm32-f3-periph-004.md) | 外设/寄存器 | stm32-f3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | STM32F3 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（STM32F302R8T6 · R05-004） |
| [r05-stm32-f3-periph-005.md](./r05-stm32-f3-periph-005.md) | 外设/寄存器 | stm32-f3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32F3 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32F303RCT6 · R05-005） |
| [r05-stm32-f3-periph-006.md](./r05-stm32-f3-periph-006.md) | 外设/寄存器 | stm32-f3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STM32F3 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（STM32F303VCT6 · R05-006） |
| [r05-stm32-f3-periph-007.md](./r05-stm32-f3-periph-007.md) | 外设/寄存器 | stm32-f3 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | STM32F3 外设/寄存器速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（STM32F334R8T6 · R05-007） |
| [r05-stm32-f3-wiring-001.md](./r05-stm32-f3-wiring-001.md) | 模块接线 | stm32-f3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32F3 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32F334R8T6 · R05-001） |
| [r05-stm32-f3-wiring-002.md](./r05-stm32-f3-wiring-002.md) | 模块接线 | stm32-f3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32F3 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（Nucleo-F303RE · R05-002） |
| [r05-stm32-f3-wiring-003.md](./r05-stm32-f3-wiring-003.md) | 模块接线 | stm32-f3 | MQTT/HTTP/应用协议：外接 AT 网关：WebSocket 与即时消息 | STM32F3 模块接线速查表：外接 AT 网关：WebSocket 与即时消息（STM32F302R8T6 · R05-003） |
| [r05-stm32-f3-wiring-004.md](./r05-stm32-f3-wiring-004.md) | 模块接线 | stm32-f3 | TLS/DTLS/安全连接：外接 AT 网关：HTTPS OTA 签名与防回滚 | STM32F3 模块接线速查表：外接 AT 网关：HTTPS OTA 签名与防回滚（STM32F303RCT6 · R05-004） |
| [r05-stm32-f3-toolchain-001.md](./r05-stm32-f3-toolchain-001.md) | 工具链命令 | stm32-f3 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | STM32F3 工具链命令速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（Nucleo-F303RE · R05-001） |
| [r05-stm32-f3-toolchain-002.md](./r05-stm32-f3-toolchain-002.md) | 工具链命令 | stm32-f3 | TLS/DTLS/安全连接：外接 AT 网关：X.509 证书解析与过期 | STM32F3 工具链命令速查表：外接 AT 网关：X.509 证书解析与过期（STM32F302R8T6 · R05-002） |
| [r05-stm32-f3-toolchain-003.md](./r05-stm32-f3-toolchain-003.md) | 工具链命令 | stm32-f3 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | STM32F3 工具链命令速查表：外接 AT 网关：NAT 与端口转发（STM32F303RCT6 · R05-003） |
| [r05-stm32-f3-toolchain-004.md](./r05-stm32-f3-toolchain-004.md) | 工具链命令 | stm32-f3 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | STM32F3 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STM32F303VCT6 · R05-004） |
| [r05-stm32-f3-toolchain-005.md](./r05-stm32-f3-toolchain-005.md) | 工具链命令 | stm32-f3 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | STM32F3 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（STM32F334R8T6 · R05-005） |
| [r05-stm32-f3-error-001.md](./r05-stm32-f3-error-001.md) | 错误码 | stm32-f3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | STM32F3 错误码速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（STM32F302R8T6 · R05-001） |
| [r05-stm32-f3-error-002.md](./r05-stm32-f3-error-002.md) | 错误码 | stm32-f3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | STM32F3 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（STM32F303RCT6 · R05-002） |
| [r05-stm32-f3-error-003.md](./r05-stm32-f3-error-003.md) | 错误码 | stm32-f3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | STM32F3 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（STM32F303VCT6 · R05-003） |
| [r05-stm32-f3-error-004.md](./r05-stm32-f3-error-004.md) | 错误码 | stm32-f3 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | STM32F3 错误码速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain（STM32F334R8T6 · R05-004） |
| [r05-stm32-f3-error-005.md](./r05-stm32-f3-error-005.md) | 错误码 | stm32-f3 | TLS/DTLS/安全连接：外接模组双向认证 mTLS 证书 | STM32F3 错误码速查表：外接模组双向认证 mTLS 证书（Nucleo-F303RE · R05-005） |
| [r05-stm32-f3-api-001.md](./r05-stm32-f3-api-001.md) | API 对照 | stm32-f3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32F3 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32F303RCT6 · R05-001） |
| [r05-stm32-f3-api-002.md](./r05-stm32-f3-api-002.md) | API 对照 | stm32-f3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STM32F3 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（STM32F303VCT6 · R05-002） |
| [r05-stm32-f3-api-003.md](./r05-stm32-f3-api-003.md) | API 对照 | stm32-f3 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | STM32F3 API 对照速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（STM32F334R8T6 · R05-003） |
| [r05-stm32-f3-api-004.md](./r05-stm32-f3-api-004.md) | API 对照 | stm32-f3 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | STM32F3 API 对照速查表：外接模组 TLS 内存与证书槽位优化（Nucleo-F303RE · R05-004） |
| [r05-stm32-f3-porting-001.md](./r05-stm32-f3-porting-001.md) | 移植/验证 | stm32-f3 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | STM32F3 移植/验证速查表：从 STM32U0/U5 迁到 STM32F3——外接 AT 网关：MQTT 主题设计与 QoS 选择（STM32U0/U5 → STM32F3 · R05-001） |
| [r05-stm32-f3-porting-002.md](./r05-stm32-f3-porting-002.md) | 移植/验证 | stm32-f3 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | STM32F3 移植/验证速查表：从 STM32F0 迁到 STM32F3——外接 AT 网关：随机数熵源与 RNG（STM32F0 → STM32F3 · R05-002） |
| [r05-stm32-f3-porting-003.md](./r05-stm32-f3-porting-003.md) | 移植/验证 | stm32-f3 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | STM32F3 移植/验证速查表：从 STM32L0 迁到 STM32F3——外接 AT 网关：弱网/丢包/延迟模拟 tc netem（STM32L0 → STM32F3 · R05-003） |
| [r05-stm32-f4-pinout-001.md](./r05-stm32-f4-pinout-001.md) | 引脚映射 | stm32-f4 | 以太网/LwIP：MAC 地址与协议栈配置 | STM32F4 引脚映射速查表：MAC 地址与协议栈配置（STM32F407VGT6 · R05-001） |
| [r05-stm32-f4-pinout-002.md](./r05-stm32-f4-pinout-002.md) | 引脚映射 | stm32-f4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | STM32F4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（STM32F405RGT6 · R05-002） |
| [r05-stm32-f4-pinout-003.md](./r05-stm32-f4-pinout-003.md) | 引脚映射 | stm32-f4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STM32F4 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STM32F411CEU6 · R05-003） |
| [r05-stm32-f4-pinout-004.md](./r05-stm32-f4-pinout-004.md) | 引脚映射 | stm32-f4 | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | STM32F4 引脚映射速查表：MQTT PUBLISH QoS0/1/2（STM32F429IGT6 · R05-004） |
| [r05-stm32-f4-pinout-005.md](./r05-stm32-f4-pinout-005.md) | 引脚映射 | stm32-f4 | TLS/DTLS/安全连接：CA 证书与时间校验 | STM32F4 引脚映射速查表：CA 证书与时间校验（Discovery STM32F407G-DISC1 · R05-005） |
| [r05-stm32-f4-pinout-006.md](./r05-stm32-f4-pinout-006.md) | 引脚映射 | stm32-f4 | TCP/UDP/IP/网络调试：DNS 解析与缓存 | STM32F4 引脚映射速查表：DNS 解析与缓存（STM32F407VGT6 · R05-006） |
| [r05-stm32-f4-pinout-007.md](./r05-stm32-f4-pinout-007.md) | 引脚映射 | stm32-f4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32F4 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32F405RGT6 · R05-007） |
| [r05-stm32-f4-pinout-008.md](./r05-stm32-f4-pinout-008.md) | 引脚映射 | stm32-f4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | STM32F4 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32F411CEU6 · R05-008） |
| [r05-stm32-f4-pinout-009.md](./r05-stm32-f4-pinout-009.md) | 引脚映射 | stm32-f4 | 以太网/LwIP：LwIP UDP 与广播 | STM32F4 引脚映射速查表：LwIP UDP 与广播（STM32F429IGT6 · R05-009） |
| [r05-stm32-f4-pinout-010.md](./r05-stm32-f4-pinout-010.md) | 引脚映射 | stm32-f4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32F4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（Discovery STM32F407G-DISC1 · R05-010） |
| [r05-stm32-f4-pinout-011.md](./r05-stm32-f4-pinout-011.md) | 引脚映射 | stm32-f4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32F4 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32F407VGT6 · R05-011） |
| [r05-stm32-f4-pinout-012.md](./r05-stm32-f4-pinout-012.md) | 引脚映射 | stm32-f4 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | STM32F4 引脚映射速查表：CoAP 请求/响应与 Observe（STM32F405RGT6 · R05-012） |
| [r05-stm32-f4-periph-001.md](./r05-stm32-f4-periph-001.md) | 外设/寄存器 | stm32-f4 | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | STM32F4 外设/寄存器速查表：双向认证 mTLS 客户端证书（STM32F405RGT6 · R05-001） |
| [r05-stm32-f4-periph-002.md](./r05-stm32-f4-periph-002.md) | 外设/寄存器 | stm32-f4 | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | STM32F4 外设/寄存器速查表：Socket 非阻塞与超时（STM32F411CEU6 · R05-002） |
| [r05-stm32-f4-periph-003.md](./r05-stm32-f4-periph-003.md) | 外设/寄存器 | stm32-f4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | STM32F4 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（STM32F429IGT6 · R05-003） |
| [r05-stm32-f4-periph-004.md](./r05-stm32-f4-periph-004.md) | 外设/寄存器 | stm32-f4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | STM32F4 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（Discovery STM32F407G-DISC1 · R05-004） |
| [r05-stm32-f4-periph-005.md](./r05-stm32-f4-periph-005.md) | 外设/寄存器 | stm32-f4 | 以太网/LwIP：SPI 以太网 W5500 接线 | STM32F4 外设/寄存器速查表：SPI 以太网 W5500 接线（STM32F407VGT6 · R05-005） |
| [r05-stm32-f4-periph-006.md](./r05-stm32-f4-periph-006.md) | 外设/寄存器 | stm32-f4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | STM32F4 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（STM32F405RGT6 · R05-006） |
| [r05-stm32-f4-periph-007.md](./r05-stm32-f4-periph-007.md) | 外设/寄存器 | stm32-f4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | STM32F4 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（STM32F411CEU6 · R05-007） |
| [r05-stm32-f4-periph-008.md](./r05-stm32-f4-periph-008.md) | 外设/寄存器 | stm32-f4 | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | STM32F4 外设/寄存器速查表：AT 模组 MQTT 指令（STM32F429IGT6 · R05-008） |
| [r05-stm32-f4-periph-009.md](./r05-stm32-f4-periph-009.md) | 外设/寄存器 | stm32-f4 | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | STM32F4 外设/寄存器速查表：TLS 抓包与密钥日志（Discovery STM32F407G-DISC1 · R05-009） |
| [r05-stm32-f4-periph-010.md](./r05-stm32-f4-periph-010.md) | 外设/寄存器 | stm32-f4 | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | STM32F4 外设/寄存器速查表：网络命名空间/容器网络（STM32F407VGT6 · R05-010） |
| [r05-stm32-f4-periph-011.md](./r05-stm32-f4-periph-011.md) | 外设/寄存器 | stm32-f4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | STM32F4 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（STM32F405RGT6 · R05-011） |
| [r05-stm32-f4-periph-012.md](./r05-stm32-f4-periph-012.md) | 外设/寄存器 | stm32-f4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | STM32F4 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（STM32F411CEU6 · R05-012） |
| [r05-stm32-f4-wiring-001.md](./r05-stm32-f4-wiring-001.md) | 模块接线 | stm32-f4 | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | STM32F4 模块接线速查表：MQTT 吞吐与内存预算（STM32F411CEU6 · R05-001） |
| [r05-stm32-f4-wiring-002.md](./r05-stm32-f4-wiring-002.md) | 模块接线 | stm32-f4 | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | STM32F4 模块接线速查表：TLS 1.2/1.3 握手与证书链（STM32F429IGT6 · R05-002） |
| [r05-stm32-f4-wiring-003.md](./r05-stm32-f4-wiring-003.md) | 模块接线 | stm32-f4 | TCP/UDP/IP/网络调试：UDP 广播与单播 | STM32F4 模块接线速查表：UDP 广播与单播（Discovery STM32F407G-DISC1 · R05-003） |
| [r05-stm32-f4-wiring-004.md](./r05-stm32-f4-wiring-004.md) | 模块接线 | stm32-f4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | STM32F4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（STM32F407VGT6 · R05-004） |
| [r05-stm32-f4-wiring-005.md](./r05-stm32-f4-wiring-005.md) | 模块接线 | stm32-f4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | STM32F4 模块接线速查表：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（STM32F405RGT6 · R05-005） |
| [r05-stm32-f4-wiring-006.md](./r05-stm32-f4-wiring-006.md) | 模块接线 | stm32-f4 | 以太网/LwIP：LwIP DHCP 客户端 | STM32F4 模块接线速查表：LwIP DHCP 客户端（STM32F411CEU6 · R05-006） |
| [r05-stm32-f4-wiring-007.md](./r05-stm32-f4-wiring-007.md) | 模块接线 | stm32-f4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STM32F4 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STM32F429IGT6 · R05-007） |
| [r05-stm32-f4-toolchain-001.md](./r05-stm32-f4-toolchain-001.md) | 工具链命令 | stm32-f4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | STM32F4 工具链命令速查表：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（STM32F429IGT6 · R05-001） |
| [r05-stm32-f4-toolchain-002.md](./r05-stm32-f4-toolchain-002.md) | 工具链命令 | stm32-f4 | 以太网/LwIP：LwIP DHCP 客户端 | STM32F4 工具链命令速查表：LwIP DHCP 客户端（Discovery STM32F407G-DISC1 · R05-002） |
| [r05-stm32-f4-toolchain-003.md](./r05-stm32-f4-toolchain-003.md) | 工具链命令 | stm32-f4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STM32F4 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STM32F407VGT6 · R05-003） |
| [r05-stm32-f4-toolchain-004.md](./r05-stm32-f4-toolchain-004.md) | 工具链命令 | stm32-f4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STM32F4 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STM32F405RGT6 · R05-004） |
| [r05-stm32-f4-toolchain-005.md](./r05-stm32-f4-toolchain-005.md) | 工具链命令 | stm32-f4 | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | STM32F4 工具链命令速查表：MQTT 客户端 ID 冲突（STM32F411CEU6 · R05-005） |
| [r05-stm32-f4-toolchain-006.md](./r05-stm32-f4-toolchain-006.md) | 工具链命令 | stm32-f4 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32F4 工具链命令速查表：AT 模组 SSL 配置（AT+CIPSSL）（STM32F429IGT6 · R05-006） |
| [r05-stm32-f4-toolchain-007.md](./r05-stm32-f4-toolchain-007.md) | 工具链命令 | stm32-f4 | TCP/UDP/IP/网络调试：路由与默认网关 | STM32F4 工具链命令速查表：路由与默认网关（Discovery STM32F407G-DISC1 · R05-007） |
| [r05-stm32-f4-toolchain-008.md](./r05-stm32-f4-toolchain-008.md) | 工具链命令 | stm32-f4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STM32F4 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STM32F407VGT6 · R05-008） |
| [r05-stm32-f4-toolchain-009.md](./r05-stm32-f4-toolchain-009.md) | 工具链命令 | stm32-f4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | STM32F4 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（STM32F405RGT6 · R05-009） |
| [r05-stm32-f4-error-001.md](./r05-stm32-f4-error-001.md) | 错误码 | stm32-f4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | STM32F4 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（Discovery STM32F407G-DISC1 · R05-001） |
| [r05-stm32-f4-error-002.md](./r05-stm32-f4-error-002.md) | 错误码 | stm32-f4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | STM32F4 错误码速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（STM32F407VGT6 · R05-002） |
| [r05-stm32-f4-error-003.md](./r05-stm32-f4-error-003.md) | 错误码 | stm32-f4 | 以太网/LwIP：以太网抓包与 ARP 排错 | STM32F4 错误码速查表：以太网抓包与 ARP 排错（STM32F405RGT6 · R05-003） |
| [r05-stm32-f4-error-004.md](./r05-stm32-f4-error-004.md) | 错误码 | stm32-f4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | STM32F4 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（STM32F411CEU6 · R05-004） |
| [r05-stm32-f4-error-005.md](./r05-stm32-f4-error-005.md) | 错误码 | stm32-f4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | STM32F4 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STM32F429IGT6 · R05-005） |
| [r05-stm32-f4-error-006.md](./r05-stm32-f4-error-006.md) | 错误码 | stm32-f4 | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | STM32F4 错误码速查表：MQTT SUBSCRIBE 与主题通配符（Discovery STM32F407G-DISC1 · R05-006） |
| [r05-stm32-f4-error-007.md](./r05-stm32-f4-error-007.md) | 错误码 | stm32-f4 | TLS/DTLS/安全连接：SNI 与主机名校验 | STM32F4 错误码速查表：SNI 与主机名校验（STM32F407VGT6 · R05-007） |
| [r05-stm32-f4-api-001.md](./r05-stm32-f4-api-001.md) | API 对照 | stm32-f4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32F4 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（STM32F407VGT6 · R05-001） |
| [r05-stm32-f4-api-002.md](./r05-stm32-f4-api-002.md) | API 对照 | stm32-f4 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | STM32F4 API 对照速查表：WebSocket 与即时消息（STM32F405RGT6 · R05-002） |
| [r05-stm32-f4-api-003.md](./r05-stm32-f4-api-003.md) | API 对照 | stm32-f4 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | STM32F4 API 对照速查表：HTTPS OTA 签名与防回滚（STM32F411CEU6 · R05-003） |
| [r05-stm32-f4-api-004.md](./r05-stm32-f4-api-004.md) | API 对照 | stm32-f4 | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | STM32F4 API 对照速查表：iperf3 吞吐与丢包（STM32F429IGT6 · R05-004） |
| [r05-stm32-f4-api-005.md](./r05-stm32-f4-api-005.md) | API 对照 | stm32-f4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | STM32F4 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（Discovery STM32F407G-DISC1 · R05-005） |
| [r05-stm32-f4-api-006.md](./r05-stm32-f4-api-006.md) | API 对照 | stm32-f4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | STM32F4 API 对照速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（STM32F407VGT6 · R05-006） |
| [r05-stm32-f4-api-007.md](./r05-stm32-f4-api-007.md) | API 对照 | stm32-f4 | 以太网/LwIP：以太网抓包与 ARP 排错 | STM32F4 API 对照速查表：以太网抓包与 ARP 排错（STM32F405RGT6 · R05-007） |
| [r05-stm32-f4-api-008.md](./r05-stm32-f4-api-008.md) | API 对照 | stm32-f4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | STM32F4 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（STM32F411CEU6 · R05-008） |
| [r05-stm32-f4-porting-001.md](./r05-stm32-f4-porting-001.md) | 移植/验证 | stm32-f4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32L5 → STM32F4 · R05-001） |
| [r05-stm32-f4-porting-002.md](./r05-stm32-f4-porting-002.md) | 移植/验证 | stm32-f4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32F4 移植/验证速查表：从 STM32F2 迁到 STM32F4——外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32F2 → STM32F4 · R05-002） |
| [r05-stm32-f4-porting-003.md](./r05-stm32-f4-porting-003.md) | 移植/验证 | stm32-f4 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | STM32F4 移植/验证速查表：从 STM32G0 迁到 STM32F4——CoAP 请求/响应与 Observe（STM32G0 → STM32F4 · R05-003） |
| [r05-stm32-f4-porting-004.md](./r05-stm32-f4-porting-004.md) | 移植/验证 | stm32-f4 | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | STM32F4 移植/验证速查表：从 STM32F1 迁到 STM32F4——MQTT over TLS 端口 8883（STM32F1 → STM32F4 · R05-004） |
| [r05-stm32-f4-porting-005.md](./r05-stm32-f4-porting-005.md) | 移植/验证 | stm32-f4 | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | STM32F4 移植/验证速查表：从 STM32F7 迁到 STM32F4——防火墙 nftables/iptables（STM32F7 → STM32F4 · R05-005） |
| [r05-stm32-f7-pinout-001.md](./r05-stm32-f7-pinout-001.md) | 引脚映射 | stm32-f7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STM32F7 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（STM32F746ZGT6 · R05-001） |
| [r05-stm32-f7-pinout-002.md](./r05-stm32-f7-pinout-002.md) | 引脚映射 | stm32-f7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | STM32F7 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（STM32F767ZIT6 · R05-002） |
| [r05-stm32-f7-pinout-003.md](./r05-stm32-f7-pinout-003.md) | 引脚映射 | stm32-f7 | 以太网/LwIP：PHY 链路协商与自协商 | STM32F7 引脚映射速查表：PHY 链路协商与自协商（STM32F722RET6 · R05-003） |
| [r05-stm32-f7-pinout-004.md](./r05-stm32-f7-pinout-004.md) | 引脚映射 | stm32-f7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | STM32F7 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STM32F746G-DISCO · R05-004） |
| [r05-stm32-f7-pinout-005.md](./r05-stm32-f7-pinout-005.md) | 引脚映射 | stm32-f7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | STM32F7 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（Nucleo-F767ZI · R05-005） |
| [r05-stm32-f7-pinout-006.md](./r05-stm32-f7-pinout-006.md) | 引脚映射 | stm32-f7 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | STM32F7 引脚映射速查表：MQTT 断线重连与退避（STM32F746ZGT6 · R05-006） |
| [r05-stm32-f7-pinout-007.md](./r05-stm32-f7-pinout-007.md) | 引脚映射 | stm32-f7 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | STM32F7 引脚映射速查表：DTLS 与 UDP 安全（STM32F767ZIT6 · R05-007） |
| [r05-stm32-f7-pinout-008.md](./r05-stm32-f7-pinout-008.md) | 引脚映射 | stm32-f7 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | STM32F7 引脚映射速查表：LwIP 内存与 pbuf 调优（STM32F722RET6 · R05-008） |
| [r05-stm32-f7-pinout-009.md](./r05-stm32-f7-pinout-009.md) | 引脚映射 | stm32-f7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STM32F7 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（STM32F746G-DISCO · R05-009） |
| [r05-stm32-f7-periph-001.md](./r05-stm32-f7-periph-001.md) | 外设/寄存器 | stm32-f7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | STM32F7 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（STM32F767ZIT6 · R05-001） |
| [r05-stm32-f7-periph-002.md](./r05-stm32-f7-periph-002.md) | 外设/寄存器 | stm32-f7 | 以太网/LwIP：LwIP TCP 服务器/客户端 | STM32F7 外设/寄存器速查表：LwIP TCP 服务器/客户端（STM32F722RET6 · R05-002） |
| [r05-stm32-f7-periph-003.md](./r05-stm32-f7-periph-003.md) | 外设/寄存器 | stm32-f7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | STM32F7 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（STM32F746G-DISCO · R05-003） |
| [r05-stm32-f7-periph-004.md](./r05-stm32-f7-periph-004.md) | 外设/寄存器 | stm32-f7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | STM32F7 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（Nucleo-F767ZI · R05-004） |
| [r05-stm32-f7-periph-005.md](./r05-stm32-f7-periph-005.md) | 外设/寄存器 | stm32-f7 | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | STM32F7 外设/寄存器速查表：HTTP/HTTPS 请求与 JSON（STM32F746ZGT6 · R05-005） |
| [r05-stm32-f7-periph-006.md](./r05-stm32-f7-periph-006.md) | 外设/寄存器 | stm32-f7 | TLS/DTLS/安全连接：X.509 证书解析与过期 | STM32F7 外设/寄存器速查表：X.509 证书解析与过期（STM32F767ZIT6 · R05-006） |
| [r05-stm32-f7-periph-007.md](./r05-stm32-f7-periph-007.md) | 外设/寄存器 | stm32-f7 | TCP/UDP/IP/网络调试：NAT 与端口转发 | STM32F7 外设/寄存器速查表：NAT 与端口转发（STM32F722RET6 · R05-007） |
| [r05-stm32-f7-periph-008.md](./r05-stm32-f7-periph-008.md) | 外设/寄存器 | stm32-f7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | STM32F7 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STM32F746G-DISCO · R05-008） |
| [r05-stm32-f7-periph-009.md](./r05-stm32-f7-periph-009.md) | 外设/寄存器 | stm32-f7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | STM32F7 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（Nucleo-F767ZI · R05-009） |
| [r05-stm32-f7-wiring-001.md](./r05-stm32-f7-wiring-001.md) | 模块接线 | stm32-f7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | STM32F7 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（STM32F722RET6 · R05-001） |
| [r05-stm32-f7-wiring-002.md](./r05-stm32-f7-wiring-002.md) | 模块接线 | stm32-f7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | STM32F7 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STM32F746G-DISCO · R05-002） |
| [r05-stm32-f7-wiring-003.md](./r05-stm32-f7-wiring-003.md) | 模块接线 | stm32-f7 | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | STM32F7 模块接线速查表：MQTT SUBSCRIBE 与主题通配符（Nucleo-F767ZI · R05-003） |
| [r05-stm32-f7-wiring-004.md](./r05-stm32-f7-wiring-004.md) | 模块接线 | stm32-f7 | TLS/DTLS/安全连接：SNI 与主机名校验 | STM32F7 模块接线速查表：SNI 与主机名校验（STM32F746ZGT6 · R05-004） |
| [r05-stm32-f7-wiring-005.md](./r05-stm32-f7-wiring-005.md) | 模块接线 | stm32-f7 | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | STM32F7 模块接线速查表：ICMP ping 与连通性（STM32F767ZIT6 · R05-005） |
| [r05-stm32-f7-toolchain-001.md](./r05-stm32-f7-toolchain-001.md) | 工具链命令 | stm32-f7 | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | STM32F7 工具链命令速查表：TLS 内存/栈占用优化（STM32F746G-DISCO · R05-001） |
| [r05-stm32-f7-toolchain-002.md](./r05-stm32-f7-toolchain-002.md) | 工具链命令 | stm32-f7 | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | STM32F7 工具链命令速查表：代理 HTTP_PROXY 与 TLS（Nucleo-F767ZI · R05-002） |
| [r05-stm32-f7-toolchain-003.md](./r05-stm32-f7-toolchain-003.md) | 工具链命令 | stm32-f7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | STM32F7 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（STM32F746ZGT6 · R05-003） |
| [r05-stm32-f7-toolchain-004.md](./r05-stm32-f7-toolchain-004.md) | 工具链命令 | stm32-f7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | STM32F7 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32F767ZIT6 · R05-004） |
| [r05-stm32-f7-toolchain-005.md](./r05-stm32-f7-toolchain-005.md) | 工具链命令 | stm32-f7 | 以太网/LwIP：PHY 复位与地址（MDIO） | STM32F7 工具链命令速查表：PHY 复位与地址（MDIO）（STM32F722RET6 · R05-005） |
| [r05-stm32-f7-toolchain-006.md](./r05-stm32-f7-toolchain-006.md) | 工具链命令 | stm32-f7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STM32F7 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32F746G-DISCO · R05-006） |
| [r05-stm32-f7-error-001.md](./r05-stm32-f7-error-001.md) | 错误码 | stm32-f7 | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | STM32F7 错误码速查表：代理 HTTP_PROXY 与 TLS（Nucleo-F767ZI · R05-001） |
| [r05-stm32-f7-error-002.md](./r05-stm32-f7-error-002.md) | 错误码 | stm32-f7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | STM32F7 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（STM32F746ZGT6 · R05-002） |
| [r05-stm32-f7-error-003.md](./r05-stm32-f7-error-003.md) | 错误码 | stm32-f7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | STM32F7 错误码速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32F767ZIT6 · R05-003） |
| [r05-stm32-f7-error-004.md](./r05-stm32-f7-error-004.md) | 错误码 | stm32-f7 | 以太网/LwIP：PHY 复位与地址（MDIO） | STM32F7 错误码速查表：PHY 复位与地址（MDIO）（STM32F722RET6 · R05-004） |
| [r05-stm32-f7-error-005.md](./r05-stm32-f7-error-005.md) | 错误码 | stm32-f7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STM32F7 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32F746G-DISCO · R05-005） |
| [r05-stm32-f7-error-006.md](./r05-stm32-f7-error-006.md) | 错误码 | stm32-f7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | STM32F7 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（Nucleo-F767ZI · R05-006） |
| [r05-stm32-f7-api-001.md](./r05-stm32-f7-api-001.md) | API 对照 | stm32-f7 | 以太网/LwIP：W5500 Socket 寄存器与中断 | STM32F7 API 对照速查表：W5500 Socket 寄存器与中断（STM32F746ZGT6 · R05-001） |
| [r05-stm32-f7-api-002.md](./r05-stm32-f7-api-002.md) | API 对照 | stm32-f7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32F7 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32F767ZIT6 · R05-002） |
| [r05-stm32-f7-api-003.md](./r05-stm32-f7-api-003.md) | API 对照 | stm32-f7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STM32F7 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（STM32F722RET6 · R05-003） |
| [r05-stm32-f7-api-004.md](./r05-stm32-f7-api-004.md) | API 对照 | stm32-f7 | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | STM32F7 API 对照速查表：MQTT 网关桥接 BLE/Modbus（STM32F746G-DISCO · R05-004） |
| [r05-stm32-f7-api-005.md](./r05-stm32-f7-api-005.md) | API 对照 | stm32-f7 | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | STM32F7 API 对照速查表：TLS 内存/栈占用优化（Nucleo-F767ZI · R05-005） |
| [r05-stm32-f7-api-006.md](./r05-stm32-f7-api-006.md) | API 对照 | stm32-f7 | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | STM32F7 API 对照速查表：代理 HTTP_PROXY 与 TLS（STM32F746ZGT6 · R05-006） |
| [r05-stm32-f7-porting-001.md](./r05-stm32-f7-porting-001.md) | 移植/验证 | stm32-f7 | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——代理 HTTP_PROXY 与 TLS（STM32F4 → STM32F7 · R05-001） |
| [r05-stm32-f7-porting-002.md](./r05-stm32-f7-porting-002.md) | 移植/验证 | stm32-f7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | STM32F7 移植/验证速查表：从 STM32F3 迁到 STM32F7——外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（STM32F3 → STM32F7 · R05-002） |
| [r05-stm32-f7-porting-003.md](./r05-stm32-f7-porting-003.md) | 移植/验证 | stm32-f7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | STM32F7 移植/验证速查表：从 STM32F3 迁到 STM32F7——外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32F3 → STM32F7 · R05-003） |
| [r05-stm32-f7-porting-004.md](./r05-stm32-f7-porting-004.md) | 移植/验证 | stm32-f7 | 以太网/LwIP：PHY 复位与地址（MDIO） | STM32F7 移植/验证速查表：从 STM32MP1 迁到 STM32F7——PHY 复位与地址（MDIO）（STM32MP1 → STM32F7 · R05-004） |
| [r05-stm32-g0-pinout-001.md](./r05-stm32-g0-pinout-001.md) | 引脚映射 | stm32-g0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | STM32G0 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32G030F6P6 · R05-001） |
| [r05-stm32-g0-pinout-002.md](./r05-stm32-g0-pinout-002.md) | 引脚映射 | stm32-g0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组固件升级（按型号） | STM32G0 引脚映射速查表：外接 BLE 模组（UART AT）：模组固件升级（按型号）（STM32G071RBT6 · R05-002） |
| [r05-stm32-g0-pinout-003.md](./r05-stm32-g0-pinout-003.md) | 引脚映射 | stm32-g0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | STM32G0 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（STM32G0B1RET6 · R05-003） |
| [r05-stm32-g0-pinout-004.md](./r05-stm32-g0-pinout-004.md) | 引脚映射 | stm32-g0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | STM32G0 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（Nucleo-G071RB · R05-004） |
| [r05-stm32-g0-pinout-005.md](./r05-stm32-g0-pinout-005.md) | 引脚映射 | stm32-g0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | STM32G0 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（STM32G031K8T6 · R05-005） |
| [r05-stm32-g0-pinout-006.md](./r05-stm32-g0-pinout-006.md) | 引脚映射 | stm32-g0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 抓包（Wireshark/tshark） | STM32G0 引脚映射速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）（STM32G030F6P6 · R05-006） |
| [r05-stm32-g0-pinout-007.md](./r05-stm32-g0-pinout-007.md) | 引脚映射 | stm32-g0 | TLS/DTLS/安全连接：外接 AT 网关：安全启动与密钥存储 | STM32G0 引脚映射速查表：外接 AT 网关：安全启动与密钥存储（STM32G071RBT6 · R05-007） |
| [r05-stm32-g0-pinout-008.md](./r05-stm32-g0-pinout-008.md) | 引脚映射 | stm32-g0 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP 服务器与客户端 | STM32G0 引脚映射速查表：外接 AT 网关：TCP 服务器与客户端（STM32G0B1RET6 · R05-008） |
| [r05-stm32-g0-periph-001.md](./r05-stm32-g0-periph-001.md) | 外设/寄存器 | stm32-g0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32G0 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32G071RBT6 · R05-001） |
| [r05-stm32-g0-periph-002.md](./r05-stm32-g0-periph-002.md) | 外设/寄存器 | stm32-g0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | STM32G0 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32G0B1RET6 · R05-002） |
| [r05-stm32-g0-periph-003.md](./r05-stm32-g0-periph-003.md) | 外设/寄存器 | stm32-g0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | STM32G0 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Nucleo-G071RB · R05-003） |
| [r05-stm32-g0-periph-004.md](./r05-stm32-g0-periph-004.md) | 外设/寄存器 | stm32-g0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32G0 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32G031K8T6 · R05-004） |
| [r05-stm32-g0-periph-005.md](./r05-stm32-g0-periph-005.md) | 外设/寄存器 | stm32-g0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32G0 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32G030F6P6 · R05-005） |
| [r05-stm32-g0-periph-006.md](./r05-stm32-g0-periph-006.md) | 外设/寄存器 | stm32-g0 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | STM32G0 外设/寄存器速查表：外接 AT 网关：CoAP 请求/响应与 Observe（STM32G071RBT6 · R05-006） |
| [r05-stm32-g0-periph-007.md](./r05-stm32-g0-periph-007.md) | 外设/寄存器 | stm32-g0 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | STM32G0 外设/寄存器速查表：外接 AT 网关：MQTT over TLS 端口 8883（STM32G0B1RET6 · R05-007） |
| [r05-stm32-g0-periph-008.md](./r05-stm32-g0-periph-008.md) | 外设/寄存器 | stm32-g0 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | STM32G0 外设/寄存器速查表：外接 AT 网关：防火墙 nftables/iptables（Nucleo-G071RB · R05-008） |
| [r05-stm32-g0-wiring-001.md](./r05-stm32-g0-wiring-001.md) | 模块接线 | stm32-g0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STM32G0 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STM32G0B1RET6 · R05-001） |
| [r05-stm32-g0-wiring-002.md](./r05-stm32-g0-wiring-002.md) | 模块接线 | stm32-g0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STM32G0 模块接线速查表：外接 AT 网关：MQTT 客户端 ID 冲突（Nucleo-G071RB · R05-002） |
| [r05-stm32-g0-wiring-003.md](./r05-stm32-g0-wiring-003.md) | 模块接线 | stm32-g0 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32G0 模块接线速查表：AT 模组 SSL 配置（AT+CIPSSL）（STM32G031K8T6 · R05-003） |
| [r05-stm32-g0-wiring-004.md](./r05-stm32-g0-wiring-004.md) | 模块接线 | stm32-g0 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STM32G0 模块接线速查表：外接 AT 网关：路由与默认网关（STM32G030F6P6 · R05-004） |
| [r05-stm32-g0-wiring-005.md](./r05-stm32-g0-wiring-005.md) | 模块接线 | stm32-g0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STM32G0 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STM32G071RBT6 · R05-005） |
| [r05-stm32-g0-toolchain-001.md](./r05-stm32-g0-toolchain-001.md) | 工具链命令 | stm32-g0 | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | STM32G0 工具链命令速查表：外接 AT 网关：ICMP ping 与连通性（Nucleo-G071RB · R05-001） |
| [r05-stm32-g0-toolchain-002.md](./r05-stm32-g0-toolchain-002.md) | 工具链命令 | stm32-g0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | STM32G0 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（STM32G031K8T6 · R05-002） |
| [r05-stm32-g0-toolchain-003.md](./r05-stm32-g0-toolchain-003.md) | 工具链命令 | stm32-g0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | STM32G0 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（STM32G030F6P6 · R05-003） |
| [r05-stm32-g0-toolchain-004.md](./r05-stm32-g0-toolchain-004.md) | 工具链命令 | stm32-g0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | STM32G0 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（STM32G071RBT6 · R05-004） |
| [r05-stm32-g0-toolchain-005.md](./r05-stm32-g0-toolchain-005.md) | 工具链命令 | stm32-g0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32G0 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32G0B1RET6 · R05-005） |
| [r05-stm32-g0-toolchain-006.md](./r05-stm32-g0-toolchain-006.md) | 工具链命令 | stm32-g0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32G0 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（Nucleo-G071RB · R05-006） |
| [r05-stm32-g0-error-001.md](./r05-stm32-g0-error-001.md) | 错误码 | stm32-g0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STM32G0 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STM32G031K8T6 · R05-001） |
| [r05-stm32-g0-error-002.md](./r05-stm32-g0-error-002.md) | 错误码 | stm32-g0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | STM32G0 错误码速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（STM32G030F6P6 · R05-002） |
| [r05-stm32-g0-error-003.md](./r05-stm32-g0-error-003.md) | 错误码 | stm32-g0 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | STM32G0 错误码速查表：外接模组 CA 证书与时间校验（STM32G071RBT6 · R05-003） |
| [r05-stm32-g0-error-004.md](./r05-stm32-g0-error-004.md) | 错误码 | stm32-g0 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | STM32G0 错误码速查表：外接 AT 网关：DNS 解析与缓存（STM32G0B1RET6 · R05-004） |
| [r05-stm32-g0-error-005.md](./r05-stm32-g0-error-005.md) | 错误码 | stm32-g0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32G0 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（Nucleo-G071RB · R05-005） |
| [r05-stm32-g0-api-001.md](./r05-stm32-g0-api-001.md) | API 对照 | stm32-g0 | TLS/DTLS/安全连接：外接 AT 网关：安全启动与密钥存储 | STM32G0 API 对照速查表：外接 AT 网关：安全启动与密钥存储（STM32G030F6P6 · R05-001） |
| [r05-stm32-g0-api-002.md](./r05-stm32-g0-api-002.md) | API 对照 | stm32-g0 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP 服务器与客户端 | STM32G0 API 对照速查表：外接 AT 网关：TCP 服务器与客户端（STM32G071RBT6 · R05-002） |
| [r05-stm32-g0-api-003.md](./r05-stm32-g0-api-003.md) | API 对照 | stm32-g0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持） | STM32G0 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持）（STM32G0B1RET6 · R05-003） |
| [r05-stm32-g0-api-004.md](./r05-stm32-g0-api-004.md) | API 对照 | stm32-g0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值 | STM32G0 API 对照速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值（Nucleo-G071RB · R05-004） |
| [r05-stm32-g0-api-005.md](./r05-stm32-g0-api-005.md) | API 对照 | stm32-g0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | STM32G0 API 对照速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（STM32G031K8T6 · R05-005） |
| [r05-stm32-g0-porting-001.md](./r05-stm32-g0-porting-001.md) | 移植/验证 | stm32-g0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | STM32G0 移植/验证速查表：从 STM32MP1 迁到 STM32G0——外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（STM32MP1 → STM32G0 · R05-001） |
| [r05-stm32-g0-porting-002.md](./r05-stm32-g0-porting-002.md) | 移植/验证 | stm32-g0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | STM32G0 移植/验证速查表：从 STM32L1 迁到 STM32G0——外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（STM32L1 → STM32G0 · R05-002） |
| [r05-stm32-g0-porting-003.md](./r05-stm32-g0-porting-003.md) | 移植/验证 | stm32-g0 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | STM32G0 移植/验证速查表：从 STM32L0 迁到 STM32G0——外接 AT 网关：HTTP/HTTPS 请求与 JSON（STM32L0 → STM32G0 · R05-003） |
| [r05-stm32-g4-pinout-001.md](./r05-stm32-g4-pinout-001.md) | 引脚映射 | stm32-g4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STM32G4 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STM32G431CBU6 · R05-001） |
| [r05-stm32-g4-pinout-002.md](./r05-stm32-g4-pinout-002.md) | 引脚映射 | stm32-g4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | STM32G4 引脚映射速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（STM32G474RET6 · R05-002） |
| [r05-stm32-g4-pinout-003.md](./r05-stm32-g4-pinout-003.md) | 引脚映射 | stm32-g4 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | STM32G4 引脚映射速查表：外接模组 CA 证书与时间校验（STM32G474QET6 · R05-003） |
| [r05-stm32-g4-pinout-004.md](./r05-stm32-g4-pinout-004.md) | 引脚映射 | stm32-g4 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | STM32G4 引脚映射速查表：外接 AT 网关：DNS 解析与缓存（Nucleo-G474RE · R05-004） |
| [r05-stm32-g4-pinout-005.md](./r05-stm32-g4-pinout-005.md) | 引脚映射 | stm32-g4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32G4 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32G431RBT6 · R05-005） |
| [r05-stm32-g4-pinout-006.md](./r05-stm32-g4-pinout-006.md) | 引脚映射 | stm32-g4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | STM32G4 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32G431CBU6 · R05-006） |
| [r05-stm32-g4-pinout-007.md](./r05-stm32-g4-pinout-007.md) | 引脚映射 | stm32-g4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | STM32G4 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STM32G474RET6 · R05-007） |
| [r05-stm32-g4-pinout-008.md](./r05-stm32-g4-pinout-008.md) | 引脚映射 | stm32-g4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32G4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32G474QET6 · R05-008） |
| [r05-stm32-g4-pinout-009.md](./r05-stm32-g4-pinout-009.md) | 引脚映射 | stm32-g4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32G4 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Nucleo-G474RE · R05-009） |
| [r05-stm32-g4-pinout-010.md](./r05-stm32-g4-pinout-010.md) | 引脚映射 | stm32-g4 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | STM32G4 引脚映射速查表：外接 AT 网关：CoAP 请求/响应与 Observe（STM32G431RBT6 · R05-010） |
| [r05-stm32-g4-periph-001.md](./r05-stm32-g4-periph-001.md) | 外设/寄存器 | stm32-g4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | STM32G4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（STM32G474RET6 · R05-001） |
| [r05-stm32-g4-periph-002.md](./r05-stm32-g4-periph-002.md) | 外设/寄存器 | stm32-g4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | STM32G4 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（STM32G474QET6 · R05-002） |
| [r05-stm32-g4-periph-003.md](./r05-stm32-g4-periph-003.md) | 外设/寄存器 | stm32-g4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | STM32G4 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（Nucleo-G474RE · R05-003） |
| [r05-stm32-g4-periph-004.md](./r05-stm32-g4-periph-004.md) | 外设/寄存器 | stm32-g4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 抓包（Wireshark/tshark） | STM32G4 外设/寄存器速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）（STM32G431RBT6 · R05-004） |
| [r05-stm32-g4-periph-005.md](./r05-stm32-g4-periph-005.md) | 外设/寄存器 | stm32-g4 | TLS/DTLS/安全连接：外接 AT 网关：安全启动与密钥存储 | STM32G4 外设/寄存器速查表：外接 AT 网关：安全启动与密钥存储（STM32G431CBU6 · R05-005） |
| [r05-stm32-g4-periph-006.md](./r05-stm32-g4-periph-006.md) | 外设/寄存器 | stm32-g4 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP 服务器与客户端 | STM32G4 外设/寄存器速查表：外接 AT 网关：TCP 服务器与客户端（STM32G474RET6 · R05-006） |
| [r05-stm32-g4-periph-007.md](./r05-stm32-g4-periph-007.md) | 外设/寄存器 | stm32-g4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持） | STM32G4 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持）（STM32G474QET6 · R05-007） |
| [r05-stm32-g4-periph-008.md](./r05-stm32-g4-periph-008.md) | 外设/寄存器 | stm32-g4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值 | STM32G4 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值（Nucleo-G474RE · R05-008） |
| [r05-stm32-g4-periph-009.md](./r05-stm32-g4-periph-009.md) | 外设/寄存器 | stm32-g4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | STM32G4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（STM32G431RBT6 · R05-009） |
| [r05-stm32-g4-periph-010.md](./r05-stm32-g4-periph-010.md) | 外设/寄存器 | stm32-g4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | STM32G4 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（STM32G431CBU6 · R05-010） |
| [r05-stm32-g4-wiring-001.md](./r05-stm32-g4-wiring-001.md) | 模块接线 | stm32-g4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32G4 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32G474QET6 · R05-001） |
| [r05-stm32-g4-wiring-002.md](./r05-stm32-g4-wiring-002.md) | 模块接线 | stm32-g4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32G4 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Nucleo-G474RE · R05-002） |
| [r05-stm32-g4-wiring-003.md](./r05-stm32-g4-wiring-003.md) | 模块接线 | stm32-g4 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | STM32G4 模块接线速查表：外接 AT 网关：CoAP 请求/响应与 Observe（STM32G431RBT6 · R05-003） |
| [r05-stm32-g4-wiring-004.md](./r05-stm32-g4-wiring-004.md) | 模块接线 | stm32-g4 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | STM32G4 模块接线速查表：外接 AT 网关：MQTT over TLS 端口 8883（STM32G431CBU6 · R05-004） |
| [r05-stm32-g4-wiring-005.md](./r05-stm32-g4-wiring-005.md) | 模块接线 | stm32-g4 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | STM32G4 模块接线速查表：外接 AT 网关：防火墙 nftables/iptables（STM32G474RET6 · R05-005） |
| [r05-stm32-g4-wiring-006.md](./r05-stm32-g4-wiring-006.md) | 模块接线 | stm32-g4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | STM32G4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32G474QET6 · R05-006） |
| [r05-stm32-g4-toolchain-001.md](./r05-stm32-g4-toolchain-001.md) | 工具链命令 | stm32-g4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32G4 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Nucleo-G474RE · R05-001） |
| [r05-stm32-g4-toolchain-002.md](./r05-stm32-g4-toolchain-002.md) | 工具链命令 | stm32-g4 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | STM32G4 工具链命令速查表：外接 AT 网关：CoAP 请求/响应与 Observe（STM32G431RBT6 · R05-002） |
| [r05-stm32-g4-toolchain-003.md](./r05-stm32-g4-toolchain-003.md) | 工具链命令 | stm32-g4 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | STM32G4 工具链命令速查表：外接 AT 网关：MQTT over TLS 端口 8883（STM32G431CBU6 · R05-003） |
| [r05-stm32-g4-toolchain-004.md](./r05-stm32-g4-toolchain-004.md) | 工具链命令 | stm32-g4 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | STM32G4 工具链命令速查表：外接 AT 网关：防火墙 nftables/iptables（STM32G474RET6 · R05-004） |
| [r05-stm32-g4-toolchain-005.md](./r05-stm32-g4-toolchain-005.md) | 工具链命令 | stm32-g4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | STM32G4 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32G474QET6 · R05-005） |
| [r05-stm32-g4-toolchain-006.md](./r05-stm32-g4-toolchain-006.md) | 工具链命令 | stm32-g4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | STM32G4 工具链命令速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（Nucleo-G474RE · R05-006） |
| [r05-stm32-g4-toolchain-007.md](./r05-stm32-g4-toolchain-007.md) | 工具链命令 | stm32-g4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | STM32G4 工具链命令速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（STM32G431RBT6 · R05-007） |
| [r05-stm32-g4-error-001.md](./r05-stm32-g4-error-001.md) | 错误码 | stm32-g4 | TLS/DTLS/安全连接：外接 AT 网关：HTTPS OTA 签名与防回滚 | STM32G4 错误码速查表：外接 AT 网关：HTTPS OTA 签名与防回滚（STM32G431RBT6 · R05-001） |
| [r05-stm32-g4-error-002.md](./r05-stm32-g4-error-002.md) | 错误码 | stm32-g4 | TCP/UDP/IP/网络调试：外接 AT 网关：iperf3 吞吐与丢包 | STM32G4 错误码速查表：外接 AT 网关：iperf3 吞吐与丢包（STM32G431CBU6 · R05-002） |
| [r05-stm32-g4-error-003.md](./r05-stm32-g4-error-003.md) | 错误码 | stm32-g4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | STM32G4 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（STM32G474RET6 · R05-003） |
| [r05-stm32-g4-error-004.md](./r05-stm32-g4-error-004.md) | 错误码 | stm32-g4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | STM32G4 错误码速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（STM32G474QET6 · R05-004） |
| [r05-stm32-g4-error-005.md](./r05-stm32-g4-error-005.md) | 错误码 | stm32-g4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | STM32G4 错误码速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（Nucleo-G474RE · R05-005） |
| [r05-stm32-g4-error-006.md](./r05-stm32-g4-error-006.md) | 错误码 | stm32-g4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | STM32G4 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（STM32G431RBT6 · R05-006） |
| [r05-stm32-g4-error-007.md](./r05-stm32-g4-error-007.md) | 错误码 | stm32-g4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | STM32G4 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STM32G431CBU6 · R05-007） |
| [r05-stm32-g4-api-001.md](./r05-stm32-g4-api-001.md) | API 对照 | stm32-g4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | STM32G4 API 对照速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STM32G431CBU6 · R05-001） |
| [r05-stm32-g4-api-002.md](./r05-stm32-g4-api-002.md) | API 对照 | stm32-g4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32G4 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32G474RET6 · R05-002） |
| [r05-stm32-g4-api-003.md](./r05-stm32-g4-api-003.md) | API 对照 | stm32-g4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32G4 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32G474QET6 · R05-003） |
| [r05-stm32-g4-api-004.md](./r05-stm32-g4-api-004.md) | API 对照 | stm32-g4 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | STM32G4 API 对照速查表：外接 AT 网关：CoAP 请求/响应与 Observe（Nucleo-G474RE · R05-004） |
| [r05-stm32-g4-api-005.md](./r05-stm32-g4-api-005.md) | API 对照 | stm32-g4 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | STM32G4 API 对照速查表：外接 AT 网关：MQTT over TLS 端口 8883（STM32G431RBT6 · R05-005） |
| [r05-stm32-g4-api-006.md](./r05-stm32-g4-api-006.md) | API 对照 | stm32-g4 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | STM32G4 API 对照速查表：外接 AT 网关：防火墙 nftables/iptables（STM32G431CBU6 · R05-006） |
| [r05-stm32-g4-porting-001.md](./r05-stm32-g4-porting-001.md) | 移植/验证 | stm32-g4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STM32G4 移植/验证速查表：从 STM32H5 迁到 STM32G4——外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STM32H5 → STM32G4 · R05-001） |
| [r05-stm32-g4-porting-002.md](./r05-stm32-g4-porting-002.md) | 移植/验证 | stm32-g4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STM32G4 移植/验证速查表：从 STM32H7 迁到 STM32G4——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STM32H7 → STM32G4 · R05-002） |
| [r05-stm32-g4-porting-003.md](./r05-stm32-g4-porting-003.md) | 移植/验证 | stm32-g4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STM32G4 移植/验证速查表：从 STM32L0 迁到 STM32G4——外接 AT 网关：MQTT 客户端 ID 冲突（STM32L0 → STM32G4 · R05-003） |
| [r05-stm32-g4-porting-004.md](./r05-stm32-g4-porting-004.md) | 移植/验证 | stm32-g4 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32G4 移植/验证速查表：从 STM32L0 迁到 STM32G4——AT 模组 SSL 配置（AT+CIPSSL）（STM32L0 → STM32G4 · R05-004） |
| [r05-stm32-h5-pinout-001.md](./r05-stm32-h5-pinout-001.md) | 引脚映射 | stm32-h5 | 以太网/LwIP：W5500 Socket 寄存器与中断 | STM32H5 引脚映射速查表：W5500 Socket 寄存器与中断（STM32H563ZIT6 · R05-001） |
| [r05-stm32-h5-pinout-002.md](./r05-stm32-h5-pinout-002.md) | 引脚映射 | stm32-h5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32H5 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32H503CBT6 · R05-002） |
| [r05-stm32-h5-pinout-003.md](./r05-stm32-h5-pinout-003.md) | 引脚映射 | stm32-h5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STM32H5 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（STM32H562RGT6 · R05-003） |
| [r05-stm32-h5-pinout-004.md](./r05-stm32-h5-pinout-004.md) | 引脚映射 | stm32-h5 | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | STM32H5 引脚映射速查表：MQTT 网关桥接 BLE/Modbus（Nucleo-H563ZI · R05-004） |
| [r05-stm32-h5-pinout-005.md](./r05-stm32-h5-pinout-005.md) | 引脚映射 | stm32-h5 | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | STM32H5 引脚映射速查表：TLS 内存/栈占用优化（STM32H533RET6 · R05-005） |
| [r05-stm32-h5-pinout-006.md](./r05-stm32-h5-pinout-006.md) | 引脚映射 | stm32-h5 | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | STM32H5 引脚映射速查表：代理 HTTP_PROXY 与 TLS（STM32H563ZIT6 · R05-006） |
| [r05-stm32-h5-pinout-007.md](./r05-stm32-h5-pinout-007.md) | 引脚映射 | stm32-h5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | STM32H5 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（STM32H503CBT6 · R05-007） |
| [r05-stm32-h5-periph-001.md](./r05-stm32-h5-periph-001.md) | 外设/寄存器 | stm32-h5 | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | STM32H5 外设/寄存器速查表：防火墙 nftables/iptables（STM32H503CBT6 · R05-001） |
| [r05-stm32-h5-periph-002.md](./r05-stm32-h5-periph-002.md) | 外设/寄存器 | stm32-h5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | STM32H5 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32H562RGT6 · R05-002） |
| [r05-stm32-h5-periph-003.md](./r05-stm32-h5-periph-003.md) | 外设/寄存器 | stm32-h5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | STM32H5 外设/寄存器速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（Nucleo-H563ZI · R05-003） |
| [r05-stm32-h5-periph-004.md](./r05-stm32-h5-periph-004.md) | 外设/寄存器 | stm32-h5 | 以太网/LwIP：MAC 地址与协议栈配置 | STM32H5 外设/寄存器速查表：MAC 地址与协议栈配置（STM32H533RET6 · R05-004） |
| [r05-stm32-h5-periph-005.md](./r05-stm32-h5-periph-005.md) | 外设/寄存器 | stm32-h5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | STM32H5 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（STM32H563ZIT6 · R05-005） |
| [r05-stm32-h5-periph-006.md](./r05-stm32-h5-periph-006.md) | 外设/寄存器 | stm32-h5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STM32H5 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STM32H503CBT6 · R05-006） |
| [r05-stm32-h5-periph-007.md](./r05-stm32-h5-periph-007.md) | 外设/寄存器 | stm32-h5 | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | STM32H5 外设/寄存器速查表：MQTT PUBLISH QoS0/1/2（STM32H562RGT6 · R05-007） |
| [r05-stm32-h5-wiring-001.md](./r05-stm32-h5-wiring-001.md) | 模块接线 | stm32-h5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STM32H5 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32H562RGT6 · R05-001） |
| [r05-stm32-h5-wiring-002.md](./r05-stm32-h5-wiring-002.md) | 模块接线 | stm32-h5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | STM32H5 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（Nucleo-H563ZI · R05-002） |
| [r05-stm32-h5-wiring-003.md](./r05-stm32-h5-wiring-003.md) | 模块接线 | stm32-h5 | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | STM32H5 模块接线速查表：MQTT Keep Alive 与 PINGREQ（STM32H533RET6 · R05-003） |
| [r05-stm32-h5-wiring-004.md](./r05-stm32-h5-wiring-004.md) | 模块接线 | stm32-h5 | TLS/DTLS/安全连接：TLS 会话恢复与内存 | STM32H5 模块接线速查表：TLS 会话恢复与内存（STM32H563ZIT6 · R05-004） |
| [r05-stm32-h5-toolchain-001.md](./r05-stm32-h5-toolchain-001.md) | 工具链命令 | stm32-h5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | STM32H5 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（Nucleo-H563ZI · R05-001） |
| [r05-stm32-h5-toolchain-002.md](./r05-stm32-h5-toolchain-002.md) | 工具链命令 | stm32-h5 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | STM32H5 工具链命令速查表：MQTT 主题设计与 QoS 选择（STM32H533RET6 · R05-002） |
| [r05-stm32-h5-toolchain-003.md](./r05-stm32-h5-toolchain-003.md) | 工具链命令 | stm32-h5 | TLS/DTLS/安全连接：随机数熵源与 RNG | STM32H5 工具链命令速查表：随机数熵源与 RNG（STM32H563ZIT6 · R05-003） |
| [r05-stm32-h5-toolchain-004.md](./r05-stm32-h5-toolchain-004.md) | 工具链命令 | stm32-h5 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | STM32H5 工具链命令速查表：弱网/丢包/延迟模拟 tc netem（STM32H503CBT6 · R05-004） |
| [r05-stm32-h5-toolchain-005.md](./r05-stm32-h5-toolchain-005.md) | 工具链命令 | stm32-h5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STM32H5 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（STM32H562RGT6 · R05-005） |
| [r05-stm32-h5-error-001.md](./r05-stm32-h5-error-001.md) | 错误码 | stm32-h5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | STM32H5 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（STM32H533RET6 · R05-001） |
| [r05-stm32-h5-error-002.md](./r05-stm32-h5-error-002.md) | 错误码 | stm32-h5 | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | STM32H5 错误码速查表：MQTT 抓包（Wireshark/tshark）（STM32H563ZIT6 · R05-002） |
| [r05-stm32-h5-error-003.md](./r05-stm32-h5-error-003.md) | 错误码 | stm32-h5 | TLS/DTLS/安全连接：安全启动与密钥存储 | STM32H5 错误码速查表：安全启动与密钥存储（STM32H503CBT6 · R05-003） |
| [r05-stm32-h5-error-004.md](./r05-stm32-h5-error-004.md) | 错误码 | stm32-h5 | TCP/UDP/IP/网络调试：TCP 服务器与客户端 | STM32H5 错误码速查表：TCP 服务器与客户端（STM32H562RGT6 · R05-004） |
| [r05-stm32-h5-api-001.md](./r05-stm32-h5-api-001.md) | API 对照 | stm32-h5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | STM32H5 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（STM32H563ZIT6 · R05-001） |
| [r05-stm32-h5-api-002.md](./r05-stm32-h5-api-002.md) | API 对照 | stm32-h5 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | STM32H5 API 对照速查表：MQTT 断线重连与退避（STM32H503CBT6 · R05-002） |
| [r05-stm32-h5-api-003.md](./r05-stm32-h5-api-003.md) | API 对照 | stm32-h5 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | STM32H5 API 对照速查表：DTLS 与 UDP 安全（STM32H562RGT6 · R05-003） |
| [r05-stm32-h5-api-004.md](./r05-stm32-h5-api-004.md) | API 对照 | stm32-h5 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | STM32H5 API 对照速查表：LwIP 内存与 pbuf 调优（Nucleo-H563ZI · R05-004） |
| [r05-stm32-h5-api-005.md](./r05-stm32-h5-api-005.md) | API 对照 | stm32-h5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STM32H5 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（STM32H533RET6 · R05-005） |
| [r05-stm32-h5-porting-001.md](./r05-stm32-h5-porting-001.md) | 移植/验证 | stm32-h5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32H5 移植/验证速查表：从 STM32F0 迁到 STM32H5——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32F0 → STM32H5 · R05-001） |
| [r05-stm32-h5-porting-002.md](./r05-stm32-h5-porting-002.md) | 移植/验证 | stm32-h5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | STM32H5 移植/验证速查表：从 STM32L0 迁到 STM32H5——外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32L0 → STM32H5 · R05-002） |
| [r05-stm32-h5-porting-003.md](./r05-stm32-h5-porting-003.md) | 移植/验证 | stm32-h5 | 以太网/LwIP：LwIP UDP 与广播 | STM32H5 移植/验证速查表：从 STM32G0 迁到 STM32H5——LwIP UDP 与广播（STM32G0 → STM32H5 · R05-003） |
| [r05-stm32-h7-pinout-001.md](./r05-stm32-h7-pinout-001.md) | 引脚映射 | stm32-h7 | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | STM32H7 引脚映射速查表：MQTT over TLS 端口 8883（STM32H743ZIT6 · R05-001） |
| [r05-stm32-h7-pinout-002.md](./r05-stm32-h7-pinout-002.md) | 引脚映射 | stm32-h7 | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | STM32H7 引脚映射速查表：防火墙 nftables/iptables（STM32H750VBT6 · R05-002） |
| [r05-stm32-h7-pinout-003.md](./r05-stm32-h7-pinout-003.md) | 引脚映射 | stm32-h7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | STM32H7 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32H723ZGT6 · R05-003） |
| [r05-stm32-h7-pinout-004.md](./r05-stm32-h7-pinout-004.md) | 引脚映射 | stm32-h7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | STM32H7 引脚映射速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（Nucleo-H743ZI2 · R05-004） |
| [r05-stm32-h7-pinout-005.md](./r05-stm32-h7-pinout-005.md) | 引脚映射 | stm32-h7 | 以太网/LwIP：MAC 地址与协议栈配置 | STM32H7 引脚映射速查表：MAC 地址与协议栈配置（STM32H745ZIT6（双核） · R05-005） |
| [r05-stm32-h7-pinout-006.md](./r05-stm32-h7-pinout-006.md) | 引脚映射 | stm32-h7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | STM32H7 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（STM32H743ZIT6 · R05-006） |
| [r05-stm32-h7-pinout-007.md](./r05-stm32-h7-pinout-007.md) | 引脚映射 | stm32-h7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STM32H7 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STM32H750VBT6 · R05-007） |
| [r05-stm32-h7-pinout-008.md](./r05-stm32-h7-pinout-008.md) | 引脚映射 | stm32-h7 | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | STM32H7 引脚映射速查表：MQTT PUBLISH QoS0/1/2（STM32H723ZGT6 · R05-008） |
| [r05-stm32-h7-pinout-009.md](./r05-stm32-h7-pinout-009.md) | 引脚映射 | stm32-h7 | TLS/DTLS/安全连接：CA 证书与时间校验 | STM32H7 引脚映射速查表：CA 证书与时间校验（Nucleo-H743ZI2 · R05-009） |
| [r05-stm32-h7-pinout-010.md](./r05-stm32-h7-pinout-010.md) | 引脚映射 | stm32-h7 | TCP/UDP/IP/网络调试：DNS 解析与缓存 | STM32H7 引脚映射速查表：DNS 解析与缓存（STM32H745ZIT6（双核） · R05-010） |
| [r05-stm32-h7-pinout-011.md](./r05-stm32-h7-pinout-011.md) | 引脚映射 | stm32-h7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32H7 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32H743ZIT6 · R05-011） |
| [r05-stm32-h7-periph-001.md](./r05-stm32-h7-periph-001.md) | 外设/寄存器 | stm32-h7 | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | STM32H7 外设/寄存器速查表：ICMP ping 与连通性（STM32H750VBT6 · R05-001） |
| [r05-stm32-h7-periph-002.md](./r05-stm32-h7-periph-002.md) | 外设/寄存器 | stm32-h7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | STM32H7 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（STM32H723ZGT6 · R05-002） |
| [r05-stm32-h7-periph-003.md](./r05-stm32-h7-periph-003.md) | 外设/寄存器 | stm32-h7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | STM32H7 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（Nucleo-H743ZI2 · R05-003） |
| [r05-stm32-h7-periph-004.md](./r05-stm32-h7-periph-004.md) | 外设/寄存器 | stm32-h7 | 以太网/LwIP：以太网 DMA 描述符与缓冲 | STM32H7 外设/寄存器速查表：以太网 DMA 描述符与缓冲（STM32H745ZIT6（双核） · R05-004） |
| [r05-stm32-h7-periph-005.md](./r05-stm32-h7-periph-005.md) | 外设/寄存器 | stm32-h7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32H7 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32H743ZIT6 · R05-005） |
| [r05-stm32-h7-periph-006.md](./r05-stm32-h7-periph-006.md) | 外设/寄存器 | stm32-h7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32H7 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（STM32H750VBT6 · R05-006） |
| [r05-stm32-h7-periph-007.md](./r05-stm32-h7-periph-007.md) | 外设/寄存器 | stm32-h7 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | STM32H7 外设/寄存器速查表：WebSocket 与即时消息（STM32H723ZGT6 · R05-007） |
| [r05-stm32-h7-periph-008.md](./r05-stm32-h7-periph-008.md) | 外设/寄存器 | stm32-h7 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | STM32H7 外设/寄存器速查表：HTTPS OTA 签名与防回滚（Nucleo-H743ZI2 · R05-008） |
| [r05-stm32-h7-periph-009.md](./r05-stm32-h7-periph-009.md) | 外设/寄存器 | stm32-h7 | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | STM32H7 外设/寄存器速查表：iperf3 吞吐与丢包（STM32H745ZIT6（双核） · R05-009） |
| [r05-stm32-h7-periph-010.md](./r05-stm32-h7-periph-010.md) | 外设/寄存器 | stm32-h7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | STM32H7 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（STM32H743ZIT6 · R05-010） |
| [r05-stm32-h7-periph-011.md](./r05-stm32-h7-periph-011.md) | 外设/寄存器 | stm32-h7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | STM32H7 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（STM32H750VBT6 · R05-011） |
| [r05-stm32-h7-wiring-001.md](./r05-stm32-h7-wiring-001.md) | 模块接线 | stm32-h7 | 以太网/LwIP：LwIP netif 初始化 | STM32H7 模块接线速查表：LwIP netif 初始化（STM32H723ZGT6 · R05-001） |
| [r05-stm32-h7-wiring-002.md](./r05-stm32-h7-wiring-002.md) | 模块接线 | stm32-h7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | STM32H7 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（Nucleo-H743ZI2 · R05-002） |
| [r05-stm32-h7-wiring-003.md](./r05-stm32-h7-wiring-003.md) | 模块接线 | stm32-h7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | STM32H7 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（STM32H745ZIT6（双核） · R05-003） |
| [r05-stm32-h7-wiring-004.md](./r05-stm32-h7-wiring-004.md) | 模块接线 | stm32-h7 | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | STM32H7 模块接线速查表：MQTT over TLS 与 8883（STM32H743ZIT6 · R05-004） |
| [r05-stm32-h7-wiring-005.md](./r05-stm32-h7-wiring-005.md) | 模块接线 | stm32-h7 | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | STM32H7 模块接线速查表：PSA Crypto/硬件加密加速（按型号）（STM32H750VBT6 · R05-005） |
| [r05-stm32-h7-wiring-006.md](./r05-stm32-h7-wiring-006.md) | 模块接线 | stm32-h7 | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | STM32H7 模块接线速查表：网络抓包 tcpdump/Wireshark（STM32H723ZGT6 · R05-006） |
| [r05-stm32-h7-toolchain-001.md](./r05-stm32-h7-toolchain-001.md) | 工具链命令 | stm32-h7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | STM32H7 工具链命令速查表：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（Nucleo-H743ZI2 · R05-001） |
| [r05-stm32-h7-toolchain-002.md](./r05-stm32-h7-toolchain-002.md) | 工具链命令 | stm32-h7 | 以太网/LwIP：LwIP DHCP 客户端 | STM32H7 工具链命令速查表：LwIP DHCP 客户端（STM32H745ZIT6（双核） · R05-002） |
| [r05-stm32-h7-toolchain-003.md](./r05-stm32-h7-toolchain-003.md) | 工具链命令 | stm32-h7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STM32H7 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STM32H743ZIT6 · R05-003） |
| [r05-stm32-h7-toolchain-004.md](./r05-stm32-h7-toolchain-004.md) | 工具链命令 | stm32-h7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STM32H7 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STM32H750VBT6 · R05-004） |
| [r05-stm32-h7-toolchain-005.md](./r05-stm32-h7-toolchain-005.md) | 工具链命令 | stm32-h7 | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | STM32H7 工具链命令速查表：MQTT 客户端 ID 冲突（STM32H723ZGT6 · R05-005） |
| [r05-stm32-h7-toolchain-006.md](./r05-stm32-h7-toolchain-006.md) | 工具链命令 | stm32-h7 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32H7 工具链命令速查表：AT 模组 SSL 配置（AT+CIPSSL）（Nucleo-H743ZI2 · R05-006） |
| [r05-stm32-h7-toolchain-007.md](./r05-stm32-h7-toolchain-007.md) | 工具链命令 | stm32-h7 | TCP/UDP/IP/网络调试：路由与默认网关 | STM32H7 工具链命令速查表：路由与默认网关（STM32H745ZIT6（双核） · R05-007） |
| [r05-stm32-h7-toolchain-008.md](./r05-stm32-h7-toolchain-008.md) | 工具链命令 | stm32-h7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STM32H7 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STM32H743ZIT6 · R05-008） |
| [r05-stm32-h7-error-001.md](./r05-stm32-h7-error-001.md) | 错误码 | stm32-h7 | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | STM32H7 错误码速查表：MQTT 客户端 ID 冲突（STM32H745ZIT6（双核） · R05-001） |
| [r05-stm32-h7-error-002.md](./r05-stm32-h7-error-002.md) | 错误码 | stm32-h7 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32H7 错误码速查表：AT 模组 SSL 配置（AT+CIPSSL）（STM32H743ZIT6 · R05-002） |
| [r05-stm32-h7-error-003.md](./r05-stm32-h7-error-003.md) | 错误码 | stm32-h7 | TCP/UDP/IP/网络调试：路由与默认网关 | STM32H7 错误码速查表：路由与默认网关（STM32H750VBT6 · R05-003） |
| [r05-stm32-h7-error-004.md](./r05-stm32-h7-error-004.md) | 错误码 | stm32-h7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STM32H7 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STM32H723ZGT6 · R05-004） |
| [r05-stm32-h7-error-005.md](./r05-stm32-h7-error-005.md) | 错误码 | stm32-h7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | STM32H7 错误码速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（Nucleo-H743ZI2 · R05-005） |
| [r05-stm32-h7-error-006.md](./r05-stm32-h7-error-006.md) | 错误码 | stm32-h7 | 以太网/LwIP：以太网吞吐与丢包测试 | STM32H7 错误码速查表：以太网吞吐与丢包测试（STM32H745ZIT6（双核） · R05-006） |
| [r05-stm32-h7-error-007.md](./r05-stm32-h7-error-007.md) | 错误码 | stm32-h7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | STM32H7 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（STM32H743ZIT6 · R05-007） |
| [r05-stm32-h7-api-001.md](./r05-stm32-h7-api-001.md) | API 对照 | stm32-h7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STM32H7 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（STM32H743ZIT6 · R05-001） |
| [r05-stm32-h7-api-002.md](./r05-stm32-h7-api-002.md) | API 对照 | stm32-h7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | STM32H7 API 对照速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（STM32H750VBT6 · R05-002） |
| [r05-stm32-h7-api-003.md](./r05-stm32-h7-api-003.md) | API 对照 | stm32-h7 | 以太网/LwIP：PHY 链路协商与自协商 | STM32H7 API 对照速查表：PHY 链路协商与自协商（STM32H723ZGT6 · R05-003） |
| [r05-stm32-h7-api-004.md](./r05-stm32-h7-api-004.md) | API 对照 | stm32-h7 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | STM32H7 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（Nucleo-H743ZI2 · R05-004） |
| [r05-stm32-h7-api-005.md](./r05-stm32-h7-api-005.md) | API 对照 | stm32-h7 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | STM32H7 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（STM32H745ZIT6（双核） · R05-005） |
| [r05-stm32-h7-api-006.md](./r05-stm32-h7-api-006.md) | API 对照 | stm32-h7 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | STM32H7 API 对照速查表：MQTT 断线重连与退避（STM32H743ZIT6 · R05-006） |
| [r05-stm32-h7-api-007.md](./r05-stm32-h7-api-007.md) | API 对照 | stm32-h7 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | STM32H7 API 对照速查表：DTLS 与 UDP 安全（STM32H750VBT6 · R05-007） |
| [r05-stm32-h7-porting-001.md](./r05-stm32-h7-porting-001.md) | 移植/验证 | stm32-h7 | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | STM32H7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32H7——MQTT over TLS 与 8883（STM32L4/L4+ → STM32H7 · R05-001） |
| [r05-stm32-h7-porting-002.md](./r05-stm32-h7-porting-002.md) | 移植/验证 | stm32-h7 | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——PSA Crypto/硬件加密加速（按型号）（STM32WB/WL → STM32H7 · R05-002） |
| [r05-stm32-h7-porting-003.md](./r05-stm32-h7-porting-003.md) | 移植/验证 | stm32-h7 | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | STM32H7 移植/验证速查表：从 STM32F1 迁到 STM32H7——网络抓包 tcpdump/Wireshark（STM32F1 → STM32H7 · R05-003） |
| [r05-stm32-h7-porting-004.md](./r05-stm32-h7-porting-004.md) | 移植/验证 | stm32-h7 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32WB/WL → STM32H7 · R05-004） |
| [r05-stm32-h7-porting-005.md](./r05-stm32-h7-porting-005.md) | 移植/验证 | stm32-h7 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组固件升级（按型号） | STM32H7 移植/验证速查表：从 STM32MP1 迁到 STM32H7——外接 BLE 模组（UART AT）：模组固件升级（按型号）（STM32MP1 → STM32H7 · R05-005） |
| [r05-stm32-l0-pinout-001.md](./r05-stm32-l0-pinout-001.md) | 引脚映射 | stm32-l0 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | STM32L0 引脚映射速查表：外接模组 TLS 内存与证书槽位优化（STM32L053R8T6 · R05-001） |
| [r05-stm32-l0-pinout-002.md](./r05-stm32-l0-pinout-002.md) | 引脚映射 | stm32-l0 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | STM32L0 引脚映射速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（STM32L073RZT6 · R05-002） |
| [r05-stm32-l0-pinout-003.md](./r05-stm32-l0-pinout-003.md) | 引脚映射 | stm32-l0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | STM32L0 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（STM32L010F4P6 · R05-003） |
| [r05-stm32-l0-pinout-004.md](./r05-stm32-l0-pinout-004.md) | 引脚映射 | stm32-l0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | STM32L0 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（Nucleo-L053R8 · R05-004） |
| [r05-stm32-l0-pinout-005.md](./r05-stm32-l0-pinout-005.md) | 引脚映射 | stm32-l0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | STM32L0 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（STM32L031K6T6 · R05-005） |
| [r05-stm32-l0-pinout-006.md](./r05-stm32-l0-pinout-006.md) | 引脚映射 | stm32-l0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STM32L0 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32L053R8T6 · R05-006） |
| [r05-stm32-l0-periph-001.md](./r05-stm32-l0-periph-001.md) | 外设/寄存器 | stm32-l0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | STM32L0 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（STM32L073RZT6 · R05-001） |
| [r05-stm32-l0-periph-002.md](./r05-stm32-l0-periph-002.md) | 外设/寄存器 | stm32-l0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32L0 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32L010F4P6 · R05-002） |
| [r05-stm32-l0-periph-003.md](./r05-stm32-l0-periph-003.md) | 外设/寄存器 | stm32-l0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STM32L0 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（Nucleo-L053R8 · R05-003） |
| [r05-stm32-l0-periph-004.md](./r05-stm32-l0-periph-004.md) | 外设/寄存器 | stm32-l0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | STM32L0 外设/寄存器速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（STM32L031K6T6 · R05-004） |
| [r05-stm32-l0-periph-005.md](./r05-stm32-l0-periph-005.md) | 外设/寄存器 | stm32-l0 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | STM32L0 外设/寄存器速查表：外接模组 TLS 内存与证书槽位优化（STM32L053R8T6 · R05-005） |
| [r05-stm32-l0-periph-006.md](./r05-stm32-l0-periph-006.md) | 外设/寄存器 | stm32-l0 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | STM32L0 外设/寄存器速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（STM32L073RZT6 · R05-006） |
| [r05-stm32-l0-wiring-001.md](./r05-stm32-l0-wiring-001.md) | 模块接线 | stm32-l0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32L0 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32L010F4P6 · R05-001） |
| [r05-stm32-l0-wiring-002.md](./r05-stm32-l0-wiring-002.md) | 模块接线 | stm32-l0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32L0 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（Nucleo-L053R8 · R05-002） |
| [r05-stm32-l0-wiring-003.md](./r05-stm32-l0-wiring-003.md) | 模块接线 | stm32-l0 | MQTT/HTTP/应用协议：外接 AT 网关：WebSocket 与即时消息 | STM32L0 模块接线速查表：外接 AT 网关：WebSocket 与即时消息（STM32L031K6T6 · R05-003） |
| [r05-stm32-l0-toolchain-001.md](./r05-stm32-l0-toolchain-001.md) | 工具链命令 | stm32-l0 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | STM32L0 工具链命令速查表：外接 AT 网关：DHCP 客户端与租约（Nucleo-L053R8 · R05-001） |
| [r05-stm32-l0-toolchain-002.md](./r05-stm32-l0-toolchain-002.md) | 工具链命令 | stm32-l0 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | STM32L0 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（STM32L031K6T6 · R05-002） |
| [r05-stm32-l0-toolchain-003.md](./r05-stm32-l0-toolchain-003.md) | 工具链命令 | stm32-l0 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | STM32L0 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（STM32L053R8T6 · R05-003） |
| [r05-stm32-l0-toolchain-004.md](./r05-stm32-l0-toolchain-004.md) | 工具链命令 | stm32-l0 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | STM32L0 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（STM32L073RZT6 · R05-004） |
| [r05-stm32-l0-error-001.md](./r05-stm32-l0-error-001.md) | 错误码 | stm32-l0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | STM32L0 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（STM32L031K6T6 · R05-001） |
| [r05-stm32-l0-error-002.md](./r05-stm32-l0-error-002.md) | 错误码 | stm32-l0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | STM32L0 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（STM32L053R8T6 · R05-002） |
| [r05-stm32-l0-error-003.md](./r05-stm32-l0-error-003.md) | 错误码 | stm32-l0 | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | STM32L0 错误码速查表：AT 模组 MQTT 指令（STM32L073RZT6 · R05-003） |
| [r05-stm32-l0-error-004.md](./r05-stm32-l0-error-004.md) | 错误码 | stm32-l0 | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | STM32L0 错误码速查表：外接 AT 网关 TLS 抓包与日志（STM32L010F4P6 · R05-004） |
| [r05-stm32-l0-api-001.md](./r05-stm32-l0-api-001.md) | API 对照 | stm32-l0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STM32L0 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STM32L053R8T6 · R05-001） |
| [r05-stm32-l0-api-002.md](./r05-stm32-l0-api-002.md) | API 对照 | stm32-l0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STM32L0 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STM32L073RZT6 · R05-002） |
| [r05-stm32-l0-api-003.md](./r05-stm32-l0-api-003.md) | API 对照 | stm32-l0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STM32L0 API 对照速查表：外接 AT 网关：MQTT 客户端 ID 冲突（STM32L010F4P6 · R05-003） |
| [r05-stm32-l0-api-004.md](./r05-stm32-l0-api-004.md) | API 对照 | stm32-l0 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32L0 API 对照速查表：AT 模组 SSL 配置（AT+CIPSSL）（Nucleo-L053R8 · R05-004） |
| [r05-stm32-l0-porting-001.md](./r05-stm32-l0-porting-001.md) | 移植/验证 | stm32-l0 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32F4 → STM32L0 · R05-001） |
| [r05-stm32-l0-porting-002.md](./r05-stm32-l0-porting-002.md) | 移植/验证 | stm32-l0 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | STM32L0 移植/验证速查表：从 STM32F1 迁到 STM32L0——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STM32F1 → STM32L0 · R05-002） |
| [r05-stm32-l0-porting-003.md](./r05-stm32-l0-porting-003.md) | 移植/验证 | stm32-l0 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | STM32L0 移植/验证速查表：从 STM32F2 迁到 STM32L0——外接 AT 网关：MQTT Keep Alive 与 PINGREQ（STM32F2 → STM32L0 · R05-003） |
| [r05-stm32-l1-pinout-001.md](./r05-stm32-l1-pinout-001.md) | 引脚映射 | stm32-l1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STM32L1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STM32L151C8T6 · R05-001） |
| [r05-stm32-l1-pinout-002.md](./r05-stm32-l1-pinout-002.md) | 引脚映射 | stm32-l1 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | STM32L1 引脚映射速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（STM32L152RBT6 · R05-002） |
| [r05-stm32-l1-pinout-003.md](./r05-stm32-l1-pinout-003.md) | 引脚映射 | stm32-l1 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | STM32L1 引脚映射速查表：外接模组 CA 证书与时间校验（STM32L152RET6 · R05-003） |
| [r05-stm32-l1-pinout-004.md](./r05-stm32-l1-pinout-004.md) | 引脚映射 | stm32-l1 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | STM32L1 引脚映射速查表：外接 AT 网关：DNS 解析与缓存（Nucleo-L152RE · R05-004） |
| [r05-stm32-l1-pinout-005.md](./r05-stm32-l1-pinout-005.md) | 引脚映射 | stm32-l1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32L1 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32L151RCT6 · R05-005） |
| [r05-stm32-l1-pinout-006.md](./r05-stm32-l1-pinout-006.md) | 引脚映射 | stm32-l1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | STM32L1 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32L151C8T6 · R05-006） |
| [r05-stm32-l1-pinout-007.md](./r05-stm32-l1-pinout-007.md) | 引脚映射 | stm32-l1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | STM32L1 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STM32L152RBT6 · R05-007） |
| [r05-stm32-l1-periph-001.md](./r05-stm32-l1-periph-001.md) | 外设/寄存器 | stm32-l1 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | STM32L1 外设/寄存器速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（STM32L152RBT6 · R05-001） |
| [r05-stm32-l1-periph-002.md](./r05-stm32-l1-periph-002.md) | 外设/寄存器 | stm32-l1 | TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存 | STM32L1 外设/寄存器速查表：外接模组 TLS 会话槽位与内存（STM32L152RET6 · R05-002） |
| [r05-stm32-l1-periph-003.md](./r05-stm32-l1-periph-003.md) | 外设/寄存器 | stm32-l1 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | STM32L1 外设/寄存器速查表：外接 AT 网关：TCP Keepalive 与重连（Nucleo-L152RE · R05-003） |
| [r05-stm32-l1-periph-004.md](./r05-stm32-l1-periph-004.md) | 外设/寄存器 | stm32-l1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | STM32L1 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STM32L151RCT6 · R05-004） |
| [r05-stm32-l1-periph-005.md](./r05-stm32-l1-periph-005.md) | 外设/寄存器 | stm32-l1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | STM32L1 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（STM32L151C8T6 · R05-005） |
| [r05-stm32-l1-periph-006.md](./r05-stm32-l1-periph-006.md) | 外设/寄存器 | stm32-l1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | STM32L1 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（STM32L152RBT6 · R05-006） |
| [r05-stm32-l1-periph-007.md](./r05-stm32-l1-periph-007.md) | 外设/寄存器 | stm32-l1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32L1 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32L152RET6 · R05-007） |
| [r05-stm32-l1-wiring-001.md](./r05-stm32-l1-wiring-001.md) | 模块接线 | stm32-l1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | STM32L1 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（STM32L152RET6 · R05-001） |
| [r05-stm32-l1-wiring-002.md](./r05-stm32-l1-wiring-002.md) | 模块接线 | stm32-l1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | STM32L1 模块接线速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（Nucleo-L152RE · R05-002） |
| [r05-stm32-l1-wiring-003.md](./r05-stm32-l1-wiring-003.md) | 模块接线 | stm32-l1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | STM32L1 模块接线速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（STM32L151RCT6 · R05-003） |
| [r05-stm32-l1-wiring-004.md](./r05-stm32-l1-wiring-004.md) | 模块接线 | stm32-l1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32L1 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32L151C8T6 · R05-004） |
| [r05-stm32-l1-toolchain-001.md](./r05-stm32-l1-toolchain-001.md) | 工具链命令 | stm32-l1 | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | STM32L1 工具链命令速查表：外接模组 SNI 与主机名校验（Nucleo-L152RE · R05-001） |
| [r05-stm32-l1-toolchain-002.md](./r05-stm32-l1-toolchain-002.md) | 工具链命令 | stm32-l1 | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | STM32L1 工具链命令速查表：外接 AT 网关：ICMP ping 与连通性（STM32L151RCT6 · R05-002） |
| [r05-stm32-l1-toolchain-003.md](./r05-stm32-l1-toolchain-003.md) | 工具链命令 | stm32-l1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | STM32L1 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（STM32L151C8T6 · R05-003） |
| [r05-stm32-l1-toolchain-004.md](./r05-stm32-l1-toolchain-004.md) | 工具链命令 | stm32-l1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | STM32L1 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（STM32L152RBT6 · R05-004） |
| [r05-stm32-l1-toolchain-005.md](./r05-stm32-l1-toolchain-005.md) | 工具链命令 | stm32-l1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | STM32L1 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（STM32L152RET6 · R05-005） |
| [r05-stm32-l1-error-001.md](./r05-stm32-l1-error-001.md) | 错误码 | stm32-l1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | STM32L1 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（STM32L151RCT6 · R05-001） |
| [r05-stm32-l1-error-002.md](./r05-stm32-l1-error-002.md) | 错误码 | stm32-l1 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | STM32L1 错误码速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（STM32L151C8T6 · R05-002） |
| [r05-stm32-l1-error-003.md](./r05-stm32-l1-error-003.md) | 错误码 | stm32-l1 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | STM32L1 错误码速查表：外接 AT 网关：随机数熵源与 RNG（STM32L152RBT6 · R05-003） |
| [r05-stm32-l1-error-004.md](./r05-stm32-l1-error-004.md) | 错误码 | stm32-l1 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | STM32L1 错误码速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（STM32L152RET6 · R05-004） |
| [r05-stm32-l1-error-005.md](./r05-stm32-l1-error-005.md) | 错误码 | stm32-l1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STM32L1 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（Nucleo-L152RE · R05-005） |
| [r05-stm32-l1-api-001.md](./r05-stm32-l1-api-001.md) | API 对照 | stm32-l1 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | STM32L1 API 对照速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（STM32L151C8T6 · R05-001） |
| [r05-stm32-l1-api-002.md](./r05-stm32-l1-api-002.md) | API 对照 | stm32-l1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STM32L1 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（STM32L152RBT6 · R05-002） |
| [r05-stm32-l1-api-003.md](./r05-stm32-l1-api-003.md) | API 对照 | stm32-l1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | STM32L1 API 对照速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（STM32L152RET6 · R05-003） |
| [r05-stm32-l1-api-004.md](./r05-stm32-l1-api-004.md) | API 对照 | stm32-l1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | STM32L1 API 对照速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（Nucleo-L152RE · R05-004） |
| [r05-stm32-l1-porting-001.md](./r05-stm32-l1-porting-001.md) | 移植/验证 | stm32-l1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | STM32L1 移植/验证速查表：从 STM32F1 迁到 STM32L1——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（STM32F1 → STM32L1 · R05-001） |
| [r05-stm32-l1-porting-002.md](./r05-stm32-l1-porting-002.md) | 移植/验证 | stm32-l1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | STM32L1 移植/验证速查表：从 STM32H5 迁到 STM32L1——外接 BLE 模组（UART AT）：BLE 配对与绑定（STM32H5 → STM32L1 · R05-002） |
| [r05-stm32-l1-porting-003.md](./r05-stm32-l1-porting-003.md) | 移植/验证 | stm32-l1 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | STM32L1 移植/验证速查表：从 STM32G0 迁到 STM32L1——外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（STM32G0 → STM32L1 · R05-003） |
| [r05-stm32-l4-pinout-001.md](./r05-stm32-l4-pinout-001.md) | 引脚映射 | stm32-l4 | TLS/DTLS/安全连接：外接 AT 网关：安全启动与密钥存储 | STM32L4/L4+ 引脚映射速查表：外接 AT 网关：安全启动与密钥存储（STM32L476RGT6 · R05-001） |
| [r05-stm32-l4-pinout-002.md](./r05-stm32-l4-pinout-002.md) | 引脚映射 | stm32-l4 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP 服务器与客户端 | STM32L4/L4+ 引脚映射速查表：外接 AT 网关：TCP 服务器与客户端（STM32L476VGT6 · R05-002） |
| [r05-stm32-l4-pinout-003.md](./r05-stm32-l4-pinout-003.md) | 引脚映射 | stm32-l4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持） | STM32L4/L4+ 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持）（STM32L431RCT6 · R05-003） |
| [r05-stm32-l4-pinout-004.md](./r05-stm32-l4-pinout-004.md) | 引脚映射 | stm32-l4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值 | STM32L4/L4+ 引脚映射速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值（Nucleo-L476RG · R05-004） |
| [r05-stm32-l4-pinout-005.md](./r05-stm32-l4-pinout-005.md) | 引脚映射 | stm32-l4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | STM32L4/L4+ 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（STM32L4R5ZI（L4+） · R05-005） |
| [r05-stm32-l4-pinout-006.md](./r05-stm32-l4-pinout-006.md) | 引脚映射 | stm32-l4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | STM32L4/L4+ 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（STM32L476RGT6 · R05-006） |
| [r05-stm32-l4-pinout-007.md](./r05-stm32-l4-pinout-007.md) | 引脚映射 | stm32-l4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | STM32L4/L4+ 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（STM32L476VGT6 · R05-007） |
| [r05-stm32-l4-pinout-008.md](./r05-stm32-l4-pinout-008.md) | 引脚映射 | stm32-l4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | STM32L4/L4+ 引脚映射速查表：外接 AT 网关：MQTT over TLS 与 8883（STM32L431RCT6 · R05-008） |
| [r05-stm32-l4-pinout-009.md](./r05-stm32-l4-pinout-009.md) | 引脚映射 | stm32-l4 | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | STM32L4/L4+ 引脚映射速查表：外接模组加密能力与主控硬件加密（按型号）（Nucleo-L476RG · R05-009） |
| [r05-stm32-l4-periph-001.md](./r05-stm32-l4-periph-001.md) | 外设/寄存器 | stm32-l4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | STM32L4/L4+ 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（STM32L476VGT6 · R05-001） |
| [r05-stm32-l4-periph-002.md](./r05-stm32-l4-periph-002.md) | 外设/寄存器 | stm32-l4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | STM32L4/L4+ 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STM32L431RCT6 · R05-002） |
| [r05-stm32-l4-periph-003.md](./r05-stm32-l4-periph-003.md) | 外设/寄存器 | stm32-l4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符 | STM32L4/L4+ 外设/寄存器速查表：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符（Nucleo-L476RG · R05-003） |
| [r05-stm32-l4-periph-004.md](./r05-stm32-l4-periph-004.md) | 外设/寄存器 | stm32-l4 | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | STM32L4/L4+ 外设/寄存器速查表：外接模组 SNI 与主机名校验（STM32L4R5ZI（L4+） · R05-004） |
| [r05-stm32-l4-periph-005.md](./r05-stm32-l4-periph-005.md) | 外设/寄存器 | stm32-l4 | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | STM32L4/L4+ 外设/寄存器速查表：外接 AT 网关：ICMP ping 与连通性（STM32L476RGT6 · R05-005） |
| [r05-stm32-l4-periph-006.md](./r05-stm32-l4-periph-006.md) | 外设/寄存器 | stm32-l4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | STM32L4/L4+ 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（STM32L476VGT6 · R05-006） |
| [r05-stm32-l4-periph-007.md](./r05-stm32-l4-periph-007.md) | 外设/寄存器 | stm32-l4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | STM32L4/L4+ 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（STM32L431RCT6 · R05-007） |
| [r05-stm32-l4-periph-008.md](./r05-stm32-l4-periph-008.md) | 外设/寄存器 | stm32-l4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | STM32L4/L4+ 外设/寄存器速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（Nucleo-L476RG · R05-008） |
| [r05-stm32-l4-periph-009.md](./r05-stm32-l4-periph-009.md) | 外设/寄存器 | stm32-l4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32L4/L4+ 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32L4R5ZI（L4+） · R05-009） |
| [r05-stm32-l4-wiring-001.md](./r05-stm32-l4-wiring-001.md) | 模块接线 | stm32-l4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | STM32L4/L4+ 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（STM32L431RCT6 · R05-001） |
| [r05-stm32-l4-wiring-002.md](./r05-stm32-l4-wiring-002.md) | 模块接线 | stm32-l4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | STM32L4/L4+ 模块接线速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（Nucleo-L476RG · R05-002） |
| [r05-stm32-l4-wiring-003.md](./r05-stm32-l4-wiring-003.md) | 模块接线 | stm32-l4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | STM32L4/L4+ 模块接线速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（STM32L4R5ZI（L4+） · R05-003） |
| [r05-stm32-l4-wiring-004.md](./r05-stm32-l4-wiring-004.md) | 模块接线 | stm32-l4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | STM32L4/L4+ 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（STM32L476RGT6 · R05-004） |
| [r05-stm32-l4-wiring-005.md](./r05-stm32-l4-wiring-005.md) | 模块接线 | stm32-l4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | STM32L4/L4+ 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（STM32L476VGT6 · R05-005） |
| [r05-stm32-l4-toolchain-001.md](./r05-stm32-l4-toolchain-001.md) | 工具链命令 | stm32-l4 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | STM32L4/L4+ 工具链命令速查表：外接 AT 网关：TCP Keepalive 与重连（Nucleo-L476RG · R05-001） |
| [r05-stm32-l4-toolchain-002.md](./r05-stm32-l4-toolchain-002.md) | 工具链命令 | stm32-l4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | STM32L4/L4+ 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STM32L4R5ZI（L4+） · R05-002） |
| [r05-stm32-l4-toolchain-003.md](./r05-stm32-l4-toolchain-003.md) | 工具链命令 | stm32-l4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | STM32L4/L4+ 工具链命令速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（STM32L476RGT6 · R05-003） |
| [r05-stm32-l4-toolchain-004.md](./r05-stm32-l4-toolchain-004.md) | 工具链命令 | stm32-l4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | STM32L4/L4+ 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（STM32L476VGT6 · R05-004） |
| [r05-stm32-l4-toolchain-005.md](./r05-stm32-l4-toolchain-005.md) | 工具链命令 | stm32-l4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STM32L4/L4+ 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STM32L431RCT6 · R05-005） |
| [r05-stm32-l4-toolchain-006.md](./r05-stm32-l4-toolchain-006.md) | 工具链命令 | stm32-l4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STM32L4/L4+ 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（Nucleo-L476RG · R05-006） |
| [r05-stm32-l4-error-001.md](./r05-stm32-l4-error-001.md) | 错误码 | stm32-l4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | STM32L4/L4+ 错误码速查表：外接 AT 网关：MQTT over TLS 与 8883（STM32L4R5ZI（L4+） · R05-001） |
| [r05-stm32-l4-error-002.md](./r05-stm32-l4-error-002.md) | 错误码 | stm32-l4 | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | STM32L4/L4+ 错误码速查表：外接模组加密能力与主控硬件加密（按型号）（STM32L476RGT6 · R05-002） |
| [r05-stm32-l4-error-003.md](./r05-stm32-l4-error-003.md) | 错误码 | stm32-l4 | TCP/UDP/IP/网络调试：外接 AT 网关：网络抓包 tcpdump/Wireshark | STM32L4/L4+ 错误码速查表：外接 AT 网关：网络抓包 tcpdump/Wireshark（STM32L476VGT6 · R05-003） |
| [r05-stm32-l4-error-004.md](./r05-stm32-l4-error-004.md) | 错误码 | stm32-l4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | STM32L4/L4+ 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32L431RCT6 · R05-004） |
| [r05-stm32-l4-error-005.md](./r05-stm32-l4-error-005.md) | 错误码 | stm32-l4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组固件升级（按型号） | STM32L4/L4+ 错误码速查表：外接 BLE 模组（UART AT）：模组固件升级（按型号）（Nucleo-L476RG · R05-005） |
| [r05-stm32-l4-error-006.md](./r05-stm32-l4-error-006.md) | 错误码 | stm32-l4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | STM32L4/L4+ 错误码速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（STM32L4R5ZI（L4+） · R05-006） |
| [r05-stm32-l4-api-001.md](./r05-stm32-l4-api-001.md) | API 对照 | stm32-l4 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | STM32L4/L4+ API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32L476RGT6 · R05-001） |
| [r05-stm32-l4-api-002.md](./r05-stm32-l4-api-002.md) | API 对照 | stm32-l4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | STM32L4/L4+ API 对照速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（STM32L476VGT6 · R05-002） |
| [r05-stm32-l4-api-003.md](./r05-stm32-l4-api-003.md) | API 对照 | stm32-l4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | STM32L4/L4+ API 对照速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（STM32L431RCT6 · R05-003） |
| [r05-stm32-l4-api-004.md](./r05-stm32-l4-api-004.md) | API 对照 | stm32-l4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | STM32L4/L4+ API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（Nucleo-L476RG · R05-004） |
| [r05-stm32-l4-api-005.md](./r05-stm32-l4-api-005.md) | API 对照 | stm32-l4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STM32L4/L4+ API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STM32L4R5ZI（L4+） · R05-005） |
| [r05-stm32-l4-api-006.md](./r05-stm32-l4-api-006.md) | API 对照 | stm32-l4 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | STM32L4/L4+ API 对照速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（STM32L476RGT6 · R05-006） |
| [r05-stm32-l4-porting-001.md](./r05-stm32-l4-porting-001.md) | 移植/验证 | stm32-l4 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32G4 → STM32L4/L4+ · R05-001） |
| [r05-stm32-l4-porting-002.md](./r05-stm32-l4-porting-002.md) | 移植/验证 | stm32-l4 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | STM32L4/L4+ 移植/验证速查表：从 STM32F2 迁到 STM32L4/L4+——外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STM32F2 → STM32L4/L4+ · R05-002） |
| [r05-stm32-l4-porting-003.md](./r05-stm32-l4-porting-003.md) | 移植/验证 | stm32-l4 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32L4/L4+ 移植/验证速查表：从 STM32MP1 迁到 STM32L4/L4+——外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32MP1 → STM32L4/L4+ · R05-003） |
| [r05-stm32-l4-porting-004.md](./r05-stm32-l4-porting-004.md) | 移植/验证 | stm32-l4 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32L4/L4+ 移植/验证速查表：从 STM32F4 迁到 STM32L4/L4+——外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32F4 → STM32L4/L4+ · R05-004） |
| [r05-stm32-l5-pinout-001.md](./r05-stm32-l5-pinout-001.md) | 引脚映射 | stm32-l5 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STM32L5 引脚映射速查表：外接 AT 网关：路由与默认网关（STM32L552ZET6 · R05-001） |
| [r05-stm32-l5-pinout-002.md](./r05-stm32-l5-pinout-002.md) | 引脚映射 | stm32-l5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STM32L5 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STM32L562QEI6 · R05-002） |
| [r05-stm32-l5-pinout-003.md](./r05-stm32-l5-pinout-003.md) | 引脚映射 | stm32-l5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | STM32L5 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（STM32L552CET6 · R05-003） |
| [r05-stm32-l5-pinout-004.md](./r05-stm32-l5-pinout-004.md) | 引脚映射 | stm32-l5 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | STM32L5 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（Nucleo-L552ZE-Q · R05-004） |
| [r05-stm32-l5-pinout-005.md](./r05-stm32-l5-pinout-005.md) | 引脚映射 | stm32-l5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | STM32L5 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（STM32L562RET6 · R05-005） |
| [r05-stm32-l5-pinout-006.md](./r05-stm32-l5-pinout-006.md) | 引脚映射 | stm32-l5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | STM32L5 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（STM32L552ZET6 · R05-006） |
| [r05-stm32-l5-periph-001.md](./r05-stm32-l5-periph-001.md) | 外设/寄存器 | stm32-l5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | STM32L5 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STM32L562QEI6 · R05-001） |
| [r05-stm32-l5-periph-002.md](./r05-stm32-l5-periph-002.md) | 外设/寄存器 | stm32-l5 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符 | STM32L5 外设/寄存器速查表：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符（STM32L552CET6 · R05-002） |
| [r05-stm32-l5-periph-003.md](./r05-stm32-l5-periph-003.md) | 外设/寄存器 | stm32-l5 | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | STM32L5 外设/寄存器速查表：外接模组 SNI 与主机名校验（Nucleo-L552ZE-Q · R05-003） |
| [r05-stm32-l5-periph-004.md](./r05-stm32-l5-periph-004.md) | 外设/寄存器 | stm32-l5 | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | STM32L5 外设/寄存器速查表：外接 AT 网关：ICMP ping 与连通性（STM32L562RET6 · R05-004） |
| [r05-stm32-l5-periph-005.md](./r05-stm32-l5-periph-005.md) | 外设/寄存器 | stm32-l5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | STM32L5 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（STM32L552ZET6 · R05-005） |
| [r05-stm32-l5-periph-006.md](./r05-stm32-l5-periph-006.md) | 外设/寄存器 | stm32-l5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | STM32L5 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（STM32L562QEI6 · R05-006） |
| [r05-stm32-l5-wiring-001.md](./r05-stm32-l5-wiring-001.md) | 模块接线 | stm32-l5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STM32L5 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（STM32L552CET6 · R05-001） |
| [r05-stm32-l5-wiring-002.md](./r05-stm32-l5-wiring-002.md) | 模块接线 | stm32-l5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | STM32L5 模块接线速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（Nucleo-L552ZE-Q · R05-002） |
| [r05-stm32-l5-wiring-003.md](./r05-stm32-l5-wiring-003.md) | 模块接线 | stm32-l5 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | STM32L5 模块接线速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（STM32L562RET6 · R05-003） |
| [r05-stm32-l5-toolchain-001.md](./r05-stm32-l5-toolchain-001.md) | 工具链命令 | stm32-l5 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | STM32L5 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（Nucleo-L552ZE-Q · R05-001） |
| [r05-stm32-l5-toolchain-002.md](./r05-stm32-l5-toolchain-002.md) | 工具链命令 | stm32-l5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | STM32L5 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STM32L562RET6 · R05-002） |
| [r05-stm32-l5-toolchain-003.md](./r05-stm32-l5-toolchain-003.md) | 工具链命令 | stm32-l5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | STM32L5 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（STM32L552ZET6 · R05-003） |
| [r05-stm32-l5-toolchain-004.md](./r05-stm32-l5-toolchain-004.md) | 工具链命令 | stm32-l5 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | STM32L5 工具链命令速查表：外接 AT 网关：MQTT 断线重连与退避（STM32L562QEI6 · R05-004） |
| [r05-stm32-l5-error-001.md](./r05-stm32-l5-error-001.md) | 错误码 | stm32-l5 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | STM32L5 错误码速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（STM32L562RET6 · R05-001） |
| [r05-stm32-l5-error-002.md](./r05-stm32-l5-error-002.md) | 错误码 | stm32-l5 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | STM32L5 错误码速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（STM32L552ZET6 · R05-002） |
| [r05-stm32-l5-error-003.md](./r05-stm32-l5-error-003.md) | 错误码 | stm32-l5 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | STM32L5 错误码速查表：外接 AT 网关：DHCP 客户端与租约（STM32L562QEI6 · R05-003） |
| [r05-stm32-l5-error-004.md](./r05-stm32-l5-error-004.md) | 错误码 | stm32-l5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | STM32L5 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（STM32L552CET6 · R05-004） |
| [r05-stm32-l5-api-001.md](./r05-stm32-l5-api-001.md) | API 对照 | stm32-l5 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | STM32L5 API 对照速查表：外接 AT 网关：MQTT over TLS 与 8883（STM32L552ZET6 · R05-001） |
| [r05-stm32-l5-api-002.md](./r05-stm32-l5-api-002.md) | API 对照 | stm32-l5 | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | STM32L5 API 对照速查表：外接模组加密能力与主控硬件加密（按型号）（STM32L562QEI6 · R05-002） |
| [r05-stm32-l5-api-003.md](./r05-stm32-l5-api-003.md) | API 对照 | stm32-l5 | TCP/UDP/IP/网络调试：外接 AT 网关：网络抓包 tcpdump/Wireshark | STM32L5 API 对照速查表：外接 AT 网关：网络抓包 tcpdump/Wireshark（STM32L552CET6 · R05-003） |
| [r05-stm32-l5-api-004.md](./r05-stm32-l5-api-004.md) | API 对照 | stm32-l5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | STM32L5 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（Nucleo-L552ZE-Q · R05-004） |
| [r05-stm32-l5-porting-001.md](./r05-stm32-l5-porting-001.md) | 移植/验证 | stm32-l5 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STM32L5 移植/验证速查表：从 STM32F2 迁到 STM32L5——外接 AT 网关：MQTT 客户端 ID 冲突（STM32F2 → STM32L5 · R05-001） |
| [r05-stm32-l5-porting-002.md](./r05-stm32-l5-porting-002.md) | 移植/验证 | stm32-l5 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32L5 移植/验证速查表：从 STM32F7 迁到 STM32L5——AT 模组 SSL 配置（AT+CIPSSL）（STM32F7 → STM32L5 · R05-002） |
| [r05-stm32-l5-porting-003.md](./r05-stm32-l5-porting-003.md) | 移植/验证 | stm32-l5 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STM32L5 移植/验证速查表：从 STM32G4 迁到 STM32L5——外接 AT 网关：路由与默认网关（STM32G4 → STM32L5 · R05-003） |
| [r05-stm32-mp1-pinout-001.md](./r05-stm32-mp1-pinout-001.md) | 引脚映射 | stm32-mp1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | STM32MP1 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32MP157A-DK1 · R05-001） |
| [r05-stm32-mp1-pinout-002.md](./r05-stm32-mp1-pinout-002.md) | 引脚映射 | stm32-mp1 | 以太网/LwIP：PHY 复位与地址（MDIO） | STM32MP1 引脚映射速查表：PHY 复位与地址（MDIO）（STM32MP157C-DK2 · R05-002） |
| [r05-stm32-mp1-pinout-003.md](./r05-stm32-mp1-pinout-003.md) | 引脚映射 | stm32-mp1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STM32MP1 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32MP157F-DK2 · R05-003） |
| [r05-stm32-mp1-pinout-004.md](./r05-stm32-mp1-pinout-004.md) | 引脚映射 | stm32-mp1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | STM32MP1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STM32MP135F-DK · R05-004） |
| [r05-stm32-mp1-pinout-005.md](./r05-stm32-mp1-pinout-005.md) | 引脚映射 | stm32-mp1 | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | STM32MP1 引脚映射速查表：MQTT Keep Alive 与 PINGREQ（STM32MP157AAC · R05-005） |
| [r05-stm32-mp1-periph-001.md](./r05-stm32-mp1-periph-001.md) | 外设/寄存器 | stm32-mp1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STM32MP1 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STM32MP157C-DK2 · R05-001） |
| [r05-stm32-mp1-periph-002.md](./r05-stm32-mp1-periph-002.md) | 外设/寄存器 | stm32-mp1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STM32MP1 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（STM32MP157F-DK2 · R05-002） |
| [r05-stm32-mp1-periph-003.md](./r05-stm32-mp1-periph-003.md) | 外设/寄存器 | stm32-mp1 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | STM32MP1 外设/寄存器速查表：WebSocket 与即时消息（STM32MP135F-DK · R05-003） |
| [r05-stm32-mp1-periph-004.md](./r05-stm32-mp1-periph-004.md) | 外设/寄存器 | stm32-mp1 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | STM32MP1 外设/寄存器速查表：HTTPS OTA 签名与防回滚（STM32MP157AAC · R05-004） |
| [r05-stm32-mp1-periph-005.md](./r05-stm32-mp1-periph-005.md) | 外设/寄存器 | stm32-mp1 | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | STM32MP1 外设/寄存器速查表：iperf3 吞吐与丢包（STM32MP157A-DK1 · R05-005） |
| [r05-stm32-mp1-wiring-001.md](./r05-stm32-mp1-wiring-001.md) | 模块接线 | stm32-mp1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | STM32MP1 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（STM32MP157F-DK2 · R05-001） |
| [r05-stm32-mp1-wiring-002.md](./r05-stm32-mp1-wiring-002.md) | 模块接线 | stm32-mp1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | STM32MP1 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（STM32MP135F-DK · R05-002） |
| [r05-stm32-mp1-wiring-003.md](./r05-stm32-mp1-wiring-003.md) | 模块接线 | stm32-mp1 | 以太网/LwIP：SPI 以太网 W5500 接线 | STM32MP1 模块接线速查表：SPI 以太网 W5500 接线（STM32MP157AAC · R05-003） |
| [r05-stm32-mp1-toolchain-001.md](./r05-stm32-mp1-toolchain-001.md) | 工具链命令 | stm32-mp1 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32MP1 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32MP135F-DK · R05-001） |
| [r05-stm32-mp1-toolchain-002.md](./r05-stm32-mp1-toolchain-002.md) | 工具链命令 | stm32-mp1 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32MP1 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32MP157AAC · R05-002） |
| [r05-stm32-mp1-toolchain-003.md](./r05-stm32-mp1-toolchain-003.md) | 工具链命令 | stm32-mp1 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | STM32MP1 工具链命令速查表：CoAP 请求/响应与 Observe（STM32MP157A-DK1 · R05-003） |
| [r05-stm32-mp1-toolchain-004.md](./r05-stm32-mp1-toolchain-004.md) | 工具链命令 | stm32-mp1 | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | STM32MP1 工具链命令速查表：MQTT over TLS 端口 8883（STM32MP157C-DK2 · R05-004） |
| [r05-stm32-mp1-error-001.md](./r05-stm32-mp1-error-001.md) | 错误码 | stm32-mp1 | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | STM32MP1 错误码速查表：PSA Crypto/硬件加密加速（按型号）（STM32MP157AAC · R05-001） |
| [r05-stm32-mp1-error-002.md](./r05-stm32-mp1-error-002.md) | 错误码 | stm32-mp1 | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | STM32MP1 错误码速查表：网络抓包 tcpdump/Wireshark（STM32MP157A-DK1 · R05-002） |
| [r05-stm32-mp1-error-003.md](./r05-stm32-mp1-error-003.md) | 错误码 | stm32-mp1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | STM32MP1 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32MP157C-DK2 · R05-003） |
| [r05-stm32-mp1-api-001.md](./r05-stm32-mp1-api-001.md) | API 对照 | stm32-mp1 | TLS/DTLS/安全连接：TLS 会话恢复与内存 | STM32MP1 API 对照速查表：TLS 会话恢复与内存（STM32MP157A-DK1 · R05-001） |
| [r05-stm32-mp1-api-002.md](./r05-stm32-mp1-api-002.md) | API 对照 | stm32-mp1 | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | STM32MP1 API 对照速查表：TCP Keepalive 与重连（STM32MP157C-DK2 · R05-002） |
| [r05-stm32-mp1-api-003.md](./r05-stm32-mp1-api-003.md) | API 对照 | stm32-mp1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | STM32MP1 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STM32MP157F-DK2 · R05-003） |
| [r05-stm32-mp1-porting-001.md](./r05-stm32-mp1-porting-001.md) | 移植/验证 | stm32-mp1 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32F2 → STM32MP1 · R05-001） |
| [r05-stm32-mp1-porting-002.md](./r05-stm32-mp1-porting-002.md) | 移植/验证 | stm32-mp1 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | STM32MP1 移植/验证速查表：从 STM32F7 迁到 STM32MP1——外接 BLE 模组（UART AT）：模组多连接与串口复用（STM32F7 → STM32MP1 · R05-002） |
| [r05-stm32-u0-u5-pinout-001.md](./r05-stm32-u0-u5-pinout-001.md) | 引脚映射 | stm32-u0-u5 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | STM32U0/U5 引脚映射速查表：外接模组 CA 证书与时间校验（STM32U083RCT6 · R05-001） |
| [r05-stm32-u0-u5-pinout-002.md](./r05-stm32-u0-u5-pinout-002.md) | 引脚映射 | stm32-u0-u5 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | STM32U0/U5 引脚映射速查表：外接 AT 网关：DNS 解析与缓存（STM32U545CET6 · R05-002） |
| [r05-stm32-u0-u5-pinout-003.md](./r05-stm32-u0-u5-pinout-003.md) | 引脚映射 | stm32-u0-u5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32U0/U5 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32U575ZIT6 · R05-003） |
| [r05-stm32-u0-u5-pinout-004.md](./r05-stm32-u0-u5-pinout-004.md) | 引脚映射 | stm32-u0-u5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | STM32U0/U5 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32U599J-DK · R05-004） |
| [r05-stm32-u0-u5-pinout-005.md](./r05-stm32-u0-u5-pinout-005.md) | 引脚映射 | stm32-u0-u5 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | STM32U0/U5 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Nucleo-U575ZI-Q · R05-005） |
| [r05-stm32-u0-u5-pinout-006.md](./r05-stm32-u0-u5-pinout-006.md) | 引脚映射 | stm32-u0-u5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32U0/U5 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32U083RCT6 · R05-006） |
| [r05-stm32-u0-u5-pinout-007.md](./r05-stm32-u0-u5-pinout-007.md) | 引脚映射 | stm32-u0-u5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32U0/U5 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32U545CET6 · R05-007） |
| [r05-stm32-u0-u5-periph-001.md](./r05-stm32-u0-u5-periph-001.md) | 外设/寄存器 | stm32-u0-u5 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | STM32U0/U5 外设/寄存器速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（STM32U545CET6 · R05-001） |
| [r05-stm32-u0-u5-periph-002.md](./r05-stm32-u0-u5-periph-002.md) | 外设/寄存器 | stm32-u0-u5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | STM32U0/U5 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（STM32U575ZIT6 · R05-002） |
| [r05-stm32-u0-u5-periph-003.md](./r05-stm32-u0-u5-periph-003.md) | 外设/寄存器 | stm32-u0-u5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | STM32U0/U5 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32U599J-DK · R05-003） |
| [r05-stm32-u0-u5-periph-004.md](./r05-stm32-u0-u5-periph-004.md) | 外设/寄存器 | stm32-u0-u5 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | STM32U0/U5 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（Nucleo-U575ZI-Q · R05-004） |
| [r05-stm32-u0-u5-periph-005.md](./r05-stm32-u0-u5-periph-005.md) | 外设/寄存器 | stm32-u0-u5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STM32U0/U5 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32U083RCT6 · R05-005） |
| [r05-stm32-u0-u5-periph-006.md](./r05-stm32-u0-u5-periph-006.md) | 外设/寄存器 | stm32-u0-u5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | STM32U0/U5 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STM32U545CET6 · R05-006） |
| [r05-stm32-u0-u5-periph-007.md](./r05-stm32-u0-u5-periph-007.md) | 外设/寄存器 | stm32-u0-u5 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | STM32U0/U5 外设/寄存器速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（STM32U575ZIT6 · R05-007） |
| [r05-stm32-u0-u5-wiring-001.md](./r05-stm32-u0-u5-wiring-001.md) | 模块接线 | stm32-u0-u5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STM32U0/U5 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STM32U575ZIT6 · R05-001） |
| [r05-stm32-u0-u5-wiring-002.md](./r05-stm32-u0-u5-wiring-002.md) | 模块接线 | stm32-u0-u5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STM32U0/U5 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32U599J-DK · R05-002） |
| [r05-stm32-u0-u5-wiring-003.md](./r05-stm32-u0-u5-wiring-003.md) | 模块接线 | stm32-u0-u5 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | STM32U0/U5 模块接线速查表：外接 AT 网关：CoAP 请求/响应与 Observe（Nucleo-U575ZI-Q · R05-003） |
| [r05-stm32-u0-u5-wiring-004.md](./r05-stm32-u0-u5-wiring-004.md) | 模块接线 | stm32-u0-u5 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | STM32U0/U5 模块接线速查表：外接 AT 网关：MQTT over TLS 端口 8883（STM32U083RCT6 · R05-004） |
| [r05-stm32-u0-u5-toolchain-001.md](./r05-stm32-u0-u5-toolchain-001.md) | 工具链命令 | stm32-u0-u5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | STM32U0/U5 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STM32U599J-DK · R05-001） |
| [r05-stm32-u0-u5-toolchain-002.md](./r05-stm32-u0-u5-toolchain-002.md) | 工具链命令 | stm32-u0-u5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | STM32U0/U5 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（Nucleo-U575ZI-Q · R05-002） |
| [r05-stm32-u0-u5-toolchain-003.md](./r05-stm32-u0-u5-toolchain-003.md) | 工具链命令 | stm32-u0-u5 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | STM32U0/U5 工具链命令速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（STM32U083RCT6 · R05-003） |
| [r05-stm32-u0-u5-toolchain-004.md](./r05-stm32-u0-u5-toolchain-004.md) | 工具链命令 | stm32-u0-u5 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | STM32U0/U5 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（STM32U545CET6 · R05-004） |
| [r05-stm32-u0-u5-toolchain-005.md](./r05-stm32-u0-u5-toolchain-005.md) | 工具链命令 | stm32-u0-u5 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | STM32U0/U5 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（STM32U575ZIT6 · R05-005） |
| [r05-stm32-u0-u5-error-001.md](./r05-stm32-u0-u5-error-001.md) | 错误码 | stm32-u0-u5 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | STM32U0/U5 错误码速查表：外接 AT 网关：NAT 与端口转发（Nucleo-U575ZI-Q · R05-001） |
| [r05-stm32-u0-u5-error-002.md](./r05-stm32-u0-u5-error-002.md) | 错误码 | stm32-u0-u5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | STM32U0/U5 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STM32U083RCT6 · R05-002） |
| [r05-stm32-u0-u5-error-003.md](./r05-stm32-u0-u5-error-003.md) | 错误码 | stm32-u0-u5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | STM32U0/U5 错误码速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（STM32U545CET6 · R05-003） |
| [r05-stm32-u0-u5-error-004.md](./r05-stm32-u0-u5-error-004.md) | 错误码 | stm32-u0-u5 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | STM32U0/U5 错误码速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（STM32U575ZIT6 · R05-004） |
| [r05-stm32-u0-u5-api-001.md](./r05-stm32-u0-u5-api-001.md) | API 对照 | stm32-u0-u5 | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | STM32U0/U5 API 对照速查表：外接 AT 网关：DTLS 与 UDP 安全（STM32U083RCT6 · R05-001） |
| [r05-stm32-u0-u5-api-002.md](./r05-stm32-u0-u5-api-002.md) | API 对照 | stm32-u0-u5 | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | STM32U0/U5 API 对照速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（STM32U545CET6 · R05-002） |
| [r05-stm32-u0-u5-api-003.md](./r05-stm32-u0-u5-api-003.md) | API 对照 | stm32-u0-u5 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STM32U0/U5 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（STM32U575ZIT6 · R05-003） |
| [r05-stm32-u0-u5-api-004.md](./r05-stm32-u0-u5-api-004.md) | API 对照 | stm32-u0-u5 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | STM32U0/U5 API 对照速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（STM32U599J-DK · R05-004） |
| [r05-stm32-u0-u5-api-005.md](./r05-stm32-u0-u5-api-005.md) | API 对照 | stm32-u0-u5 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | STM32U0/U5 API 对照速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（Nucleo-U575ZI-Q · R05-005） |
| [r05-stm32-u0-u5-porting-001.md](./r05-stm32-u0-u5-porting-001.md) | 移植/验证 | stm32-u0-u5 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | STM32U0/U5 移植/验证速查表：从 STM32L5 迁到 STM32U0/U5——外接 AT 网关：MQTT 遗嘱消息与 Retain（STM32L5 → STM32U0/U5 · R05-001） |
| [r05-stm32-u0-u5-porting-002.md](./r05-stm32-u0-u5-porting-002.md) | 移植/验证 | stm32-u0-u5 | TLS/DTLS/安全连接：外接模组双向认证 mTLS 证书 | STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5——外接模组双向认证 mTLS 证书（STM32WB/WL → STM32U0/U5 · R05-002） |
| [r05-stm32-u0-u5-porting-003.md](./r05-stm32-u0-u5-porting-003.md) | 移植/验证 | stm32-u0-u5 | TCP/UDP/IP/网络调试：外接 AT 网关：Socket 非阻塞与超时 | STM32U0/U5 移植/验证速查表：从 STM32H7 迁到 STM32U0/U5——外接 AT 网关：Socket 非阻塞与超时（STM32H7 → STM32U0/U5 · R05-003） |
| [r05-stm32-wb-wl-pinout-001.md](./r05-stm32-wb-wl-pinout-001.md) | 引脚映射 | stm32-wb-wl | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | STM32WB/WL 引脚映射速查表：LoRa 干扰与信道扫描（STM32WL55JCI6 · R05-001） |
| [r05-stm32-wb-wl-pinout-002.md](./r05-stm32-wb-wl-pinout-002.md) | 引脚映射 | stm32-wb-wl | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | STM32WB/WL 引脚映射速查表：外接 AT 网关：MQTT 吞吐与内存预算（STM32WB55CGU6 · R05-002） |
| [r05-stm32-wb-wl-pinout-003.md](./r05-stm32-wb-wl-pinout-003.md) | 引脚映射 | stm32-wb-wl | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | STM32WB/WL 引脚映射速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（Nucleo-WB55RG · R05-003） |
| [r05-stm32-wb-wl-pinout-004.md](./r05-stm32-wb-wl-pinout-004.md) | 引脚映射 | stm32-wb-wl | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | STM32WB/WL 引脚映射速查表：外接 AT 网关：UDP 广播与单播（STM32WL55JCI6 · R05-004） |
| [r05-stm32-wb-wl-pinout-005.md](./r05-stm32-wb-wl-pinout-005.md) | 引脚映射 | stm32-wb-wl | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | STM32WB/WL 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（STM32WL55JCI7 · R05-005） |
| [r05-stm32-wb-wl-pinout-006.md](./r05-stm32-wb-wl-pinout-006.md) | 引脚映射 | stm32-wb-wl | BLE/蓝牙低功耗：BLE Notify/Indicate 通知 | STM32WB/WL 引脚映射速查表：BLE Notify/Indicate 通知（Nucleo-WB55RG · R05-006） |
| [r05-stm32-wb-wl-pinout-007.md](./r05-stm32-wb-wl-pinout-007.md) | 引脚映射 | stm32-wb-wl | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | STM32WB/WL 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（STM32WB55CGU6 · R05-007） |
| [r05-stm32-wb-wl-periph-001.md](./r05-stm32-wb-wl-periph-001.md) | 外设/寄存器 | stm32-wb-wl | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STM32WB/WL 外设/寄存器速查表：外接 AT 网关：MQTT 客户端 ID 冲突（STM32WB55CGU6 · R05-001） |
| [r05-stm32-wb-wl-periph-002.md](./r05-stm32-wb-wl-periph-002.md) | 外设/寄存器 | stm32-wb-wl | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STM32WB/WL 外设/寄存器速查表：AT 模组 SSL 配置（AT+CIPSSL）（Nucleo-WB55RG · R05-002） |
| [r05-stm32-wb-wl-periph-003.md](./r05-stm32-wb-wl-periph-003.md) | 外设/寄存器 | stm32-wb-wl | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STM32WB/WL 外设/寄存器速查表：外接 AT 网关：路由与默认网关（STM32WL55JCI6 · R05-003） |
| [r05-stm32-wb-wl-periph-004.md](./r05-stm32-wb-wl-periph-004.md) | 外设/寄存器 | stm32-wb-wl | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STM32WB/WL 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STM32WL55JCI7 · R05-004） |
| [r05-stm32-wb-wl-periph-005.md](./r05-stm32-wb-wl-periph-005.md) | 外设/寄存器 | stm32-wb-wl | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | STM32WB/WL 外设/寄存器速查表：BLE 低功耗连接间隔（Nucleo-WB55RG · R05-005） |
| [r05-stm32-wb-wl-periph-006.md](./r05-stm32-wb-wl-periph-006.md) | 外设/寄存器 | stm32-wb-wl | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | STM32WB/WL 外设/寄存器速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（STM32WB55CGU6 · R05-006） |
| [r05-stm32-wb-wl-periph-007.md](./r05-stm32-wb-wl-periph-007.md) | 外设/寄存器 | stm32-wb-wl | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | STM32WB/WL 外设/寄存器速查表：Thread 抓包（802.15.4 Sniffer）（STM32WB55CGU6 · R05-007） |
| [r05-stm32-wb-wl-wiring-001.md](./r05-stm32-wb-wl-wiring-001.md) | 模块接线 | stm32-wb-wl | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | STM32WB/WL 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（Nucleo-WB55RG · R05-001） |
| [r05-stm32-wb-wl-wiring-002.md](./r05-stm32-wb-wl-wiring-002.md) | 模块接线 | stm32-wb-wl | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STM32WB/WL 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（STM32WL55JCI6 · R05-002） |
| [r05-stm32-wb-wl-wiring-003.md](./r05-stm32-wb-wl-wiring-003.md) | 模块接线 | stm32-wb-wl | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | STM32WB/WL 模块接线速查表：BLE 网关桥接 MQTT（STM32WB55CGU6 · R05-003） |
| [r05-stm32-wb-wl-wiring-004.md](./r05-stm32-wb-wl-wiring-004.md) | 模块接线 | stm32-wb-wl | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | STM32WB/WL 模块接线速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（STM32WB55RGV6 · R05-004） |
| [r05-stm32-wb-wl-toolchain-001.md](./r05-stm32-wb-wl-toolchain-001.md) | 工具链命令 | stm32-wb-wl | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | STM32WB/WL 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（STM32WL55JCI6 · R05-001） |
| [r05-stm32-wb-wl-toolchain-002.md](./r05-stm32-wb-wl-toolchain-002.md) | 工具链命令 | stm32-wb-wl | BLE/蓝牙低功耗：BLE 配对与绑定 | STM32WB/WL 工具链命令速查表：BLE 配对与绑定（STM32WB55CGU6 · R05-002） |
| [r05-stm32-wb-wl-toolchain-003.md](./r05-stm32-wb-wl-toolchain-003.md) | 工具链命令 | stm32-wb-wl | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | STM32WB/WL 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（STM32WB55RGV6 · R05-003） |
| [r05-stm32-wb-wl-toolchain-004.md](./r05-stm32-wb-wl-toolchain-004.md) | 工具链命令 | stm32-wb-wl | Thread/Zigbee/802.15.4：Thread 低功耗睡眠终端（SED） | STM32WB/WL 工具链命令速查表：Thread 低功耗睡眠终端（SED）（STM32WB55RGV6 · R05-004） |
| [r05-stm32-wb-wl-toolchain-005.md](./r05-stm32-wb-wl-toolchain-005.md) | 工具链命令 | stm32-wb-wl | LoRaWAN/Sub-GHz：LoRa 天线匹配与净空 | STM32WB/WL 工具链命令速查表：LoRa 天线匹配与净空（STM32WL55JCI7 · R05-005） |
| [r05-stm32-wb-wl-toolchain-006.md](./r05-stm32-wb-wl-toolchain-006.md) | 工具链命令 | stm32-wb-wl | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | STM32WB/WL 工具链命令速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（STM32WL55JCI6 · R05-006） |
| [r05-stm32-wb-wl-error-001.md](./r05-stm32-wb-wl-error-001.md) | 错误码 | stm32-wb-wl | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | STM32WB/WL 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（STM32WL55JCI7 · R05-001） |
| [r05-stm32-wb-wl-error-002.md](./r05-stm32-wb-wl-error-002.md) | 错误码 | stm32-wb-wl | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | STM32WB/WL 错误码速查表：BLE 广播数据格式（AD Structure）（Nucleo-WB55RG · R05-002） |
| [r05-stm32-wb-wl-error-003.md](./r05-stm32-wb-wl-error-003.md) | 错误码 | stm32-wb-wl | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | STM32WB/WL 错误码速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（STM32WB55CGU6 · R05-003） |
| [r05-stm32-wb-wl-error-004.md](./r05-stm32-wb-wl-error-004.md) | 错误码 | stm32-wb-wl | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | STM32WB/WL 错误码速查表：802.15.4 信道与发射功率（STM32WB55CGU6 · R05-004） |
| [r05-stm32-wb-wl-api-001.md](./r05-stm32-wb-wl-api-001.md) | API 对照 | stm32-wb-wl | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | STM32WB/WL API 对照速查表：802.15.4 信道与发射功率（Nucleo-WB55RG · R05-001） |
| [r05-stm32-wb-wl-api-002.md](./r05-stm32-wb-wl-api-002.md) | API 对照 | stm32-wb-wl | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | STM32WB/WL API 对照速查表：LoRa 点对点/中继（STM32WL55JCI6 · R05-002） |
| [r05-stm32-wb-wl-api-003.md](./r05-stm32-wb-wl-api-003.md) | API 对照 | stm32-wb-wl | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | STM32WB/WL API 对照速查表：AT 模组 MQTT 指令（Nucleo-WB55RG · R05-003） |
| [r05-stm32-wb-wl-api-004.md](./r05-stm32-wb-wl-api-004.md) | API 对照 | stm32-wb-wl | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | STM32WB/WL API 对照速查表：外接 AT 网关 TLS 抓包与日志（STM32WL55JCI6 · R05-004） |
| [r05-stm32-wb-wl-porting-001.md](./r05-stm32-wb-wl-porting-001.md) | 移植/验证 | stm32-wb-wl | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | STM32WB/WL 移植/验证速查表：从 STM32G0 迁到 STM32WB/WL——外接模组 CA 证书与时间校验（STM32G0 → STM32WB/WL · R05-001） |
| [r05-stm32-wb-wl-porting-002.md](./r05-stm32-wb-wl-porting-002.md) | 移植/验证 | stm32-wb-wl | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | STM32WB/WL 移植/验证速查表：从 STM32L1 迁到 STM32WB/WL——外接 AT 网关：DNS 解析与缓存（STM32L1 → STM32WB/WL · R05-002） |
| [r05-stm32-wb-wl-porting-003.md](./r05-stm32-wb-wl-porting-003.md) | 移植/验证 | stm32-wb-wl | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STM32WB/WL 移植/验证速查表：从 STM32MP1 迁到 STM32WB/WL——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32MP1 → STM32WB/WL · R05-003） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 700 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 18 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 135 |
| 中断优先级与响应（`interrupt`） | 145 |
| 时钟树与定时源（`clock`） | 146 |
| 看门狗与复位安全（`watchdog`） | 140 |
| 调度与实时性（`scheduling`） | 134 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| stm32-f0 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f1 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 6、API 对照 7、移植/验证 4 |
| stm32-f2 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-f3 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f4 | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 8、移植/验证 5 |
| stm32-f7 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-g0 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |
| stm32-g4 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 7、API 对照 6、移植/验证 4 |
| stm32-h5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-h7 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 6、工具链命令 8、错误码 7、API 对照 7、移植/验证 5 |
| stm32-l0 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-l1 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-l4 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-l5 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-u0-u5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-wb-wl | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 6、错误码 4、API 对照 4、移植/验证 3 |
| stm32-mp1 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 4、错误码 3、API 对照 3、移植/验证 2 |
| stm32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 4、工具链命令 4、错误码 4、API 对照 4、移植/验证 2 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-stm32-cross-pinout-001.md](./r06-stm32-cross-pinout-001.md) | 引脚映射 | stm32-cross | 看门狗与复位安全：外部看门狗监控芯片 | STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：外部看门狗监控芯片（STM32F1 ↔ STM32F4 · R06-001） |
| [r06-stm32-cross-pinout-002.md](./r06-stm32-cross-pinout-002.md) | 引脚映射 | stm32-cross | 调度与实时性：事件驱动任务拆分 | STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：事件驱动任务拆分（STM32F1 ↔ STM32G4 · R06-002） |
| [r06-stm32-cross-pinout-003.md](./r06-stm32-cross-pinout-003.md) | 引脚映射 | stm32-cross | RTOS 内核与并发：空闲任务与空闲钩子 | STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：空闲任务与空闲钩子（STM32F1 ↔ STM32H7 · R06-003） |
| [r06-stm32-cross-pinout-004.md](./r06-stm32-cross-pinout-004.md) | 引脚映射 | stm32-cross | 中断优先级与响应：软件中断/异常与上下文切换机制 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：软件中断/异常与上下文切换机制（STM32F1 ↔ STM32L4/L4+ · R06-004） |
| [r06-stm32-cross-pinout-005.md](./r06-stm32-cross-pinout-005.md) | 引脚映射 | stm32-cross | 时钟树与定时源：双核时钟域与门控 | STM32 跨系列｜STM32F1 ↔ STM32G0 引脚映射速查表：双核时钟域与门控（STM32F1 ↔ STM32G0 · R06-005） |
| [r06-stm32-cross-pinout-006.md](./r06-stm32-cross-pinout-006.md) | 引脚映射 | stm32-cross | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：看门狗状态查询与复位原因（STM32F4 ↔ STM32G4 · R06-006） |
| [r06-stm32-cross-periph-001.md](./r06-stm32-cross-periph-001.md) | 外设/寄存器 | stm32-cross | RTOS 内核与并发：事件组与多任务同步 | STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：事件组与多任务同步（STM32F1 ↔ STM32H7 · R06-001） |
| [r06-stm32-cross-periph-002.md](./r06-stm32-cross-periph-002.md) | 外设/寄存器 | stm32-cross | 中断优先级与响应：定时器更新与比较中断 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：定时器更新与比较中断（STM32F1 ↔ STM32L4/L4+ · R06-002） |
| [r06-stm32-cross-periph-003.md](./r06-stm32-cross-periph-003.md) | 外设/寄存器 | stm32-cross | 时钟树与定时源：看门狗独立时钟偏差 | STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：看门狗独立时钟偏差（STM32F1 ↔ STM32G0 · R06-003） |
| [r06-stm32-cross-periph-004.md](./r06-stm32-cross-periph-004.md) | 外设/寄存器 | stm32-cross | 看门狗与复位安全：看门狗超时与低频时钟公差 | STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：看门狗超时与低频时钟公差（STM32F4 ↔ STM32G4 · R06-004） |
| [r06-stm32-cross-periph-005.md](./r06-stm32-cross-periph-005.md) | 外设/寄存器 | stm32-cross | 调度与实时性：看门狗与调度健康监控 | STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：看门狗与调度健康监控（STM32F4 ↔ STM32H7 · R06-005） |
| [r06-stm32-cross-periph-006.md](./r06-stm32-cross-periph-006.md) | 外设/寄存器 | stm32-cross | RTOS 内核与并发：Tickless Idle 低功耗节拍 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：Tickless Idle 低功耗节拍（STM32F4 ↔ STM32L4/L4+ · R06-006） |
| [r06-stm32-cross-wiring-001.md](./r06-stm32-cross-wiring-001.md) | 模块接线 | stm32-cross | 看门狗与复位安全：中断看门狗与关中断检测 | STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：中断看门狗与关中断检测（STM32F1 ↔ STM32G0 · R06-001） |
| [r06-stm32-cross-wiring-002.md](./r06-stm32-cross-wiring-002.md) | 模块接线 | stm32-cross | 调度与实时性：优先级反转与继承 | STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：优先级反转与继承（STM32F4 ↔ STM32G4 · R06-002） |
| [r06-stm32-cross-wiring-003.md](./r06-stm32-cross-wiring-003.md) | 模块接线 | stm32-cross | RTOS 内核与并发：互斥量与优先级继承 | STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：互斥量与优先级继承（STM32F4 ↔ STM32H7 · R06-003） |
| [r06-stm32-cross-wiring-004.md](./r06-stm32-cross-wiring-004.md) | 模块接线 | stm32-cross | 中断优先级与响应：外部中断映射与触发沿 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：外部中断映射与触发沿（STM32F4 ↔ STM32L4/L4+ · R06-004） |
| [r06-stm32-cross-toolchain-001.md](./r06-stm32-cross-toolchain-001.md) | 工具链命令 | stm32-cross | 时钟树与定时源：定时器时钟与 PWM 频率 | STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：定时器时钟与 PWM 频率（STM32F4 ↔ STM32H7 · R06-001） |
| [r06-stm32-cross-toolchain-002.md](./r06-stm32-cross-toolchain-002.md) | 工具链命令 | stm32-cross | 看门狗与复位安全：看门狗配置选项与量产锁定 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：看门狗配置选项与量产锁定（STM32F4 ↔ STM32L4/L4+ · R06-002） |
| [r06-stm32-cross-toolchain-003.md](./r06-stm32-cross-toolchain-003.md) | 工具链命令 | stm32-cross | 调度与实时性：抢占式调度与时间片 | STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：抢占式调度与时间片（STM32F4 ↔ STM32G0 · R06-003） |
| [r06-stm32-cross-toolchain-004.md](./r06-stm32-cross-toolchain-004.md) | 工具链命令 | stm32-cross | RTOS 内核与并发：静态创建任务与内存预算 | STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：静态创建任务与内存预算（STM32G4 ↔ STM32H7 · R06-004） |
| [r06-stm32-cross-error-001.md](./r06-stm32-cross-error-001.md) | 错误码 | stm32-cross | 调度与实时性：SMP 负载均衡与绑核 | STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：SMP 负载均衡与绑核（STM32F4 ↔ STM32G0 · R06-001） |
| [r06-stm32-cross-error-002.md](./r06-stm32-cross-error-002.md) | 错误码 | stm32-cross | RTOS 内核与并发：RTOS 堆方案与内存预算 | STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：RTOS 堆方案与内存预算（STM32G4 ↔ STM32H7 · R06-002） |
| [r06-stm32-cross-error-003.md](./r06-stm32-cross-error-003.md) | 错误码 | stm32-cross | 中断优先级与响应：外部中断控制器与向量表 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：外部中断控制器与向量表（STM32G4 ↔ STM32L4/L4+ · R06-003） |
| [r06-stm32-cross-error-004.md](./r06-stm32-cross-error-004.md) | 错误码 | stm32-cross | 时钟树与定时源：时钟源与硬件定时器对照 | STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：时钟源与硬件定时器对照（STM32G4 ↔ STM32G0 · R06-004） |
| [r06-stm32-cross-api-001.md](./r06-stm32-cross-api-001.md) | API 对照 | stm32-cross | 调度与实时性：栈水位与任务栈规划 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：栈水位与任务栈规划（STM32G4 ↔ STM32L4/L4+ · R06-001） |
| [r06-stm32-cross-api-002.md](./r06-stm32-cross-api-002.md) | API 对照 | stm32-cross | RTOS 内核与并发：RTOS 任务看门狗集成 | STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：RTOS 任务看门狗集成（STM32G4 ↔ STM32G0 · R06-002） |
| [r06-stm32-cross-api-003.md](./r06-stm32-cross-api-003.md) | API 对照 | stm32-cross | 中断优先级与响应：按键中断与任务通知 | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：按键中断与任务通知（STM32H7 ↔ STM32L4/L4+ · R06-003） |
| [r06-stm32-cross-api-004.md](./r06-stm32-cross-api-004.md) | API 对照 | stm32-cross | 时钟树与定时源：时钟故障与复位标志 | STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：时钟故障与复位标志（STM32H7 ↔ STM32G0 · R06-004） |
| [r06-stm32-cross-porting-001.md](./r06-stm32-cross-porting-001.md) | 移植/验证 | stm32-cross | 调度与实时性：看门狗与调度健康监控 | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——看门狗与调度健康监控（R06-001） |
| [r06-stm32-cross-porting-002.md](./r06-stm32-cross-porting-002.md) | 移植/验证 | stm32-cross | RTOS 内核与并发：Tickless Idle 低功耗节拍 | STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——Tickless Idle 低功耗节拍（R06-002） |
| [r06-stm32-f0-pinout-001.md](./r06-stm32-f0-pinout-001.md) | 引脚映射 | stm32-f0 | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | STM32F0 引脚映射速查表：RTOS 启动顺序与调度器启动（STM32F030F4P6 · R06-001） |
| [r06-stm32-f0-pinout-002.md](./r06-stm32-f0-pinout-002.md) | 引脚映射 | stm32-f0 | 中断优先级与响应：串口接收中断与环形缓冲 | STM32F0 引脚映射速查表：串口接收中断与环形缓冲（STM32F030C8T6 · R06-002） |
| [r06-stm32-f0-pinout-003.md](./r06-stm32-f0-pinout-003.md) | 引脚映射 | stm32-f0 | 时钟树与定时源：内部 RC 时钟校准 | STM32F0 引脚映射速查表：内部 RC 时钟校准（STM32F072CBT6 · R06-003） |
| [r06-stm32-f0-pinout-004.md](./r06-stm32-f0-pinout-004.md) | 引脚映射 | stm32-f0 | 看门狗与复位安全：看门狗复位后的状态恢复 | STM32F0 引脚映射速查表：看门狗复位后的状态恢复（Nucleo-F030R8 · R06-004） |
| [r06-stm32-f0-pinout-005.md](./r06-stm32-f0-pinout-005.md) | 引脚映射 | stm32-f0 | 调度与实时性：调度追踪与运行统计 | STM32F0 引脚映射速查表：调度追踪与运行统计（STM32F070F6P6 · R06-005） |
| [r06-stm32-f0-pinout-006.md](./r06-stm32-f0-pinout-006.md) | 引脚映射 | stm32-f0 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | STM32F0 引脚映射速查表：FreeRTOS 任务创建与优先级（STM32F030F4P6 · R06-006） |
| [r06-stm32-f0-pinout-007.md](./r06-stm32-f0-pinout-007.md) | 引脚映射 | stm32-f0 | 中断优先级与响应：抢占优先级与子优先级 | STM32F0 引脚映射速查表：抢占优先级与子优先级（STM32F030C8T6 · R06-007） |
| [r06-stm32-f0-periph-001.md](./r06-stm32-f0-periph-001.md) | 外设/寄存器 | stm32-f0 | 看门狗与复位安全：看门狗设备与喂狗任务 | STM32F0 外设/寄存器速查表：看门狗设备与喂狗任务（STM32F030C8T6 · R06-001） |
| [r06-stm32-f0-periph-002.md](./r06-stm32-f0-periph-002.md) | 外设/寄存器 | stm32-f0 | 调度与实时性：固定优先级抢占与时间片 | STM32F0 外设/寄存器速查表：固定优先级抢占与时间片（STM32F072CBT6 · R06-002） |
| [r06-stm32-f0-periph-003.md](./r06-stm32-f0-periph-003.md) | 外设/寄存器 | stm32-f0 | RTOS 内核与并发：单核任务优先级与抢占配置 | STM32F0 外设/寄存器速查表：单核任务优先级与抢占配置（Nucleo-F030R8 · R06-003） |
| [r06-stm32-f0-periph-004.md](./r06-stm32-f0-periph-004.md) | 外设/寄存器 | stm32-f0 | 中断优先级与响应：GIC 中断分发与亲和 | STM32F0 外设/寄存器速查表：GIC 中断分发与亲和（STM32F070F6P6 · R06-004） |
| [r06-stm32-f0-periph-005.md](./r06-stm32-f0-periph-005.md) | 外设/寄存器 | stm32-f0 | 时钟树与定时源：时钟档位与 Stop/Standby 功耗权衡 | STM32F0 外设/寄存器速查表：时钟档位与 Stop/Standby 功耗权衡（STM32F030F4P6 · R06-005） |
| [r06-stm32-f0-periph-006.md](./r06-stm32-f0-periph-006.md) | 外设/寄存器 | stm32-f0 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | STM32F0 外设/寄存器速查表：8051 WDT_CONTR 喂狗（STM32F030C8T6 · R06-006） |
| [r06-stm32-f0-periph-007.md](./r06-stm32-f0-periph-007.md) | 外设/寄存器 | stm32-f0 | 调度与实时性：中断优先级与负载分配 | STM32F0 外设/寄存器速查表：中断优先级与负载分配（STM32F072CBT6 · R06-007） |
| [r06-stm32-f0-wiring-001.md](./r06-stm32-f0-wiring-001.md) | 模块接线 | stm32-f0 | 看门狗与复位安全：看门狗与调试冻结 | STM32F0 模块接线速查表：看门狗与调试冻结（STM32F072CBT6 · R06-001） |
| [r06-stm32-f0-wiring-002.md](./r06-stm32-f0-wiring-002.md) | 模块接线 | stm32-f0 | 调度与实时性：抖动测量与周期抖动 | STM32F0 模块接线速查表：抖动测量与周期抖动（Nucleo-F030R8 · R06-002） |
| [r06-stm32-f0-wiring-003.md](./r06-stm32-f0-wiring-003.md) | 模块接线 | stm32-f0 | RTOS 内核与并发：流缓冲区与消息缓冲区 | STM32F0 模块接线速查表：流缓冲区与消息缓冲区（STM32F070F6P6 · R06-003） |
| [r06-stm32-f0-wiring-004.md](./r06-stm32-f0-wiring-004.md) | 模块接线 | stm32-f0 | 中断优先级与响应：ISR 最小化与延迟处理 | STM32F0 模块接线速查表：ISR 最小化与延迟处理（STM32F030F4P6 · R06-004） |
| [r06-stm32-f0-toolchain-001.md](./r06-stm32-f0-toolchain-001.md) | 工具链命令 | stm32-f0 | 调度与实时性：最早截止优先 EDF | STM32F0 工具链命令速查表：最早截止优先 EDF（Nucleo-F030R8 · R06-001） |
| [r06-stm32-f0-toolchain-002.md](./r06-stm32-f0-toolchain-002.md) | 工具链命令 | stm32-f0 | RTOS 内核与并发：二值信号量与计数信号量 | STM32F0 工具链命令速查表：二值信号量与计数信号量（STM32F070F6P6 · R06-002） |
| [r06-stm32-f0-toolchain-003.md](./r06-stm32-f0-toolchain-003.md) | 工具链命令 | stm32-f0 | 中断优先级与响应：向量表重定位与 Bootloader | STM32F0 工具链命令速查表：向量表重定位与 Bootloader（STM32F030F4P6 · R06-003） |
| [r06-stm32-f0-toolchain-004.md](./r06-stm32-f0-toolchain-004.md) | 工具链命令 | stm32-f0 | 时钟树与定时源：时钟安全系统 CSS | STM32F0 工具链命令速查表：时钟安全系统 CSS（STM32F030C8T6 · R06-004） |
| [r06-stm32-f0-toolchain-005.md](./r06-stm32-f0-toolchain-005.md) | 工具链命令 | stm32-f0 | 看门狗与复位安全：看门狗与调试冻结 | STM32F0 工具链命令速查表：看门狗与调试冻结（STM32F072CBT6 · R06-005） |
| [r06-stm32-f0-error-001.md](./r06-stm32-f0-error-001.md) | 错误码 | stm32-f0 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | STM32F0 错误码速查表：FreeRTOS 任务创建与优先级（STM32F070F6P6 · R06-001） |
| [r06-stm32-f0-error-002.md](./r06-stm32-f0-error-002.md) | 错误码 | stm32-f0 | 中断优先级与响应：抢占优先级与子优先级 | STM32F0 错误码速查表：抢占优先级与子优先级（STM32F030F4P6 · R06-002） |
| [r06-stm32-f0-error-003.md](./r06-stm32-f0-error-003.md) | 错误码 | stm32-f0 | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | STM32F0 错误码速查表：AHB 与 APB 分频及定时器时钟（STM32F030C8T6 · R06-003） |
| [r06-stm32-f0-error-004.md](./r06-stm32-f0-error-004.md) | 错误码 | stm32-f0 | 看门狗与复位安全：中断看门狗 IWDT | STM32F0 错误码速查表：中断看门狗 IWDT（STM32F072CBT6 · R06-004） |
| [r06-stm32-f0-error-005.md](./r06-stm32-f0-error-005.md) | 错误码 | stm32-f0 | 调度与实时性：优先级反转与继承 | STM32F0 错误码速查表：优先级反转与继承（Nucleo-F030R8 · R06-005） |
| [r06-stm32-f0-api-001.md](./r06-stm32-f0-api-001.md) | API 对照 | stm32-f0 | RTOS 内核与并发：流缓冲区与消息缓冲区 | STM32F0 API 对照速查表：流缓冲区与消息缓冲区（STM32F030F4P6 · R06-001） |
| [r06-stm32-f0-api-002.md](./r06-stm32-f0-api-002.md) | API 对照 | stm32-f0 | 中断优先级与响应：ISR 最小化与延迟处理 | STM32F0 API 对照速查表：ISR 最小化与延迟处理（STM32F030C8T6 · R06-002） |
| [r06-stm32-f0-api-003.md](./r06-stm32-f0-api-003.md) | API 对照 | stm32-f0 | 时钟树与定时源：晶振频偏与负载电容 | STM32F0 API 对照速查表：晶振频偏与负载电容（STM32F072CBT6 · R06-003） |
| [r06-stm32-f0-api-004.md](./r06-stm32-f0-api-004.md) | API 对照 | stm32-f0 | 看门狗与复位安全：看门狗设备与喂狗任务 | STM32F0 API 对照速查表：看门狗设备与喂狗任务（Nucleo-F030R8 · R06-004） |
| [r06-stm32-f0-porting-001.md](./r06-stm32-f0-porting-001.md) | 移植/验证 | stm32-f0 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | STM32F0 移植/验证速查表：从 STM32G0 迁到 STM32F0——RTOS 堆方案 heap_1 至 heap_5（STM32G0 → STM32F0 · R06-001） |
| [r06-stm32-f0-porting-002.md](./r06-stm32-f0-porting-002.md) | 移植/验证 | stm32-f0 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | STM32F0 移植/验证速查表：从 STM32L5 迁到 STM32F0——PLIC 与 CLIC 中断控制器（STM32L5 → STM32F0 · R06-002） |
| [r06-stm32-f0-porting-003.md](./r06-stm32-f0-porting-003.md) | 移植/验证 | stm32-f0 | 时钟树与定时源：SysTick/TIM 时基与 RTC 对照 | STM32F0 移植/验证速查表：从 STM32F1 迁到 STM32F0——SysTick/TIM 时基与 RTC 对照（STM32F1 → STM32F0 · R06-003） |
| [r06-stm32-f1-pinout-001.md](./r06-stm32-f1-pinout-001.md) | 引脚映射 | stm32-f1 | 中断优先级与响应：串口接收中断与环形缓冲 | STM32F1 引脚映射速查表：串口接收中断与环形缓冲（STM32F103C8T6 · R06-001） |
| [r06-stm32-f1-pinout-002.md](./r06-stm32-f1-pinout-002.md) | 引脚映射 | stm32-f1 | 时钟树与定时源：内部 RC 时钟校准 | STM32F1 引脚映射速查表：内部 RC 时钟校准（STM32F103RBT6 · R06-002） |
| [r06-stm32-f1-pinout-003.md](./r06-stm32-f1-pinout-003.md) | 引脚映射 | stm32-f1 | 看门狗与复位安全：看门狗复位后的状态恢复 | STM32F1 引脚映射速查表：看门狗复位后的状态恢复（STM32F103ZET6 · R06-003） |
| [r06-stm32-f1-pinout-004.md](./r06-stm32-f1-pinout-004.md) | 引脚映射 | stm32-f1 | 调度与实时性：调度追踪与运行统计 | STM32F1 引脚映射速查表：调度追踪与运行统计（Blue Pill F103C8T6 · R06-004） |
| [r06-stm32-f1-pinout-005.md](./r06-stm32-f1-pinout-005.md) | 引脚映射 | stm32-f1 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | STM32F1 引脚映射速查表：FreeRTOS 任务创建与优先级（Nucleo-F103RB · R06-005） |
| [r06-stm32-f1-pinout-006.md](./r06-stm32-f1-pinout-006.md) | 引脚映射 | stm32-f1 | 中断优先级与响应：抢占优先级与子优先级 | STM32F1 引脚映射速查表：抢占优先级与子优先级（STM32F103C8T6 · R06-006） |
| [r06-stm32-f1-pinout-007.md](./r06-stm32-f1-pinout-007.md) | 引脚映射 | stm32-f1 | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | STM32F1 引脚映射速查表：AHB 与 APB 分频及定时器时钟（STM32F103RBT6 · R06-007） |
| [r06-stm32-f1-pinout-008.md](./r06-stm32-f1-pinout-008.md) | 引脚映射 | stm32-f1 | 看门狗与复位安全：中断看门狗 IWDT | STM32F1 引脚映射速查表：中断看门狗 IWDT（STM32F103ZET6 · R06-008） |
| [r06-stm32-f1-pinout-009.md](./r06-stm32-f1-pinout-009.md) | 引脚映射 | stm32-f1 | 调度与实时性：优先级反转与继承 | STM32F1 引脚映射速查表：优先级反转与继承（Blue Pill F103C8T6 · R06-009） |
| [r06-stm32-f1-pinout-010.md](./r06-stm32-f1-pinout-010.md) | 引脚映射 | stm32-f1 | RTOS 内核与并发：互斥量与优先级继承 | STM32F1 引脚映射速查表：互斥量与优先级继承（Nucleo-F103RB · R06-010） |
| [r06-stm32-f1-periph-001.md](./r06-stm32-f1-periph-001.md) | 外设/寄存器 | stm32-f1 | RTOS 内核与并发：静态创建任务与内存预算 | STM32F1 外设/寄存器速查表：静态创建任务与内存预算（STM32F103RBT6 · R06-001） |
| [r06-stm32-f1-periph-002.md](./r06-stm32-f1-periph-002.md) | 外设/寄存器 | stm32-f1 | 中断优先级与响应：中断延迟测量与抖动 | STM32F1 外设/寄存器速查表：中断延迟测量与抖动（STM32F103ZET6 · R06-002） |
| [r06-stm32-f1-periph-003.md](./r06-stm32-f1-periph-003.md) | 外设/寄存器 | stm32-f1 | 时钟树与定时源：SysTick 时钟源与重载值 | STM32F1 外设/寄存器速查表：SysTick 时钟源与重载值（Blue Pill F103C8T6 · R06-003） |
| [r06-stm32-f1-periph-004.md](./r06-stm32-f1-periph-004.md) | 外设/寄存器 | stm32-f1 | 看门狗与复位安全：RTC 看门狗与深睡 | STM32F1 外设/寄存器速查表：RTC 看门狗与深睡（Nucleo-F103RB · R06-004） |
| [r06-stm32-f1-periph-005.md](./r06-stm32-f1-periph-005.md) | 外设/寄存器 | stm32-f1 | 调度与实时性：上下文切换时间测量 | STM32F1 外设/寄存器速查表：上下文切换时间测量（STM32F103C8T6 · R06-005） |
| [r06-stm32-f1-periph-006.md](./r06-stm32-f1-periph-006.md) | 外设/寄存器 | stm32-f1 | RTOS 内核与并发：递归互斥量与临界区 | STM32F1 外设/寄存器速查表：递归互斥量与临界区（STM32F103RBT6 · R06-006） |
| [r06-stm32-f1-periph-007.md](./r06-stm32-f1-periph-007.md) | 外设/寄存器 | stm32-f1 | 中断优先级与响应：GPIO 中断去抖与清除 | STM32F1 外设/寄存器速查表：GPIO 中断去抖与清除（STM32F103ZET6 · R06-007） |
| [r06-stm32-f1-periph-008.md](./r06-stm32-f1-periph-008.md) | 外设/寄存器 | stm32-f1 | 时钟树与定时源：LPTIM 低功耗定时器时钟 | STM32F1 外设/寄存器速查表：LPTIM 低功耗定时器时钟（Blue Pill F103C8T6 · R06-008） |
| [r06-stm32-f1-periph-009.md](./r06-stm32-f1-periph-009.md) | 外设/寄存器 | stm32-f1 | 看门狗与复位安全：外部看门狗监控芯片 | STM32F1 外设/寄存器速查表：外部看门狗监控芯片（Nucleo-F103RB · R06-009） |
| [r06-stm32-f1-periph-010.md](./r06-stm32-f1-periph-010.md) | 外设/寄存器 | stm32-f1 | 调度与实时性：事件驱动任务拆分 | STM32F1 外设/寄存器速查表：事件驱动任务拆分（STM32F103C8T6 · R06-010） |
| [r06-stm32-f1-wiring-001.md](./r06-stm32-f1-wiring-001.md) | 模块接线 | stm32-f1 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | STM32F1 模块接线速查表：看门狗在 Tickless 下的处理（STM32F103ZET6 · R06-001） |
| [r06-stm32-f1-wiring-002.md](./r06-stm32-f1-wiring-002.md) | 模块接线 | stm32-f1 | 调度与实时性：单核负载与任务优先级规划 | STM32F1 模块接线速查表：单核负载与任务优先级规划（Blue Pill F103C8T6 · R06-002） |
| [r06-stm32-f1-wiring-003.md](./r06-stm32-f1-wiring-003.md) | 模块接线 | stm32-f1 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | STM32F1 模块接线速查表：RTOS 堆方案 heap_1 至 heap_5（Nucleo-F103RB · R06-003） |
| [r06-stm32-f1-wiring-004.md](./r06-stm32-f1-wiring-004.md) | 模块接线 | stm32-f1 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | STM32F1 模块接线速查表：PLIC 与 CLIC 中断控制器（STM32F103C8T6 · R06-004） |
| [r06-stm32-f1-wiring-005.md](./r06-stm32-f1-wiring-005.md) | 模块接线 | stm32-f1 | 时钟树与定时源：SysTick/TIM 时基与 RTC 对照 | STM32F1 模块接线速查表：SysTick/TIM 时基与 RTC 对照（STM32F103RBT6 · R06-005） |
| [r06-stm32-f1-wiring-006.md](./r06-stm32-f1-wiring-006.md) | 模块接线 | stm32-f1 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | STM32F1 模块接线速查表：MSP430 WDT_A 间隔模式（STM32F103ZET6 · R06-006） |
| [r06-stm32-f1-toolchain-001.md](./r06-stm32-f1-toolchain-001.md) | 工具链命令 | stm32-f1 | 时钟树与定时源：HSE 与 HSI 起振及切换 | STM32F1 工具链命令速查表：HSE 与 HSI 起振及切换（Blue Pill F103C8T6 · R06-001） |
| [r06-stm32-f1-toolchain-002.md](./r06-stm32-f1-toolchain-002.md) | 工具链命令 | stm32-f1 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | STM32F1 工具链命令速查表：窗口看门狗 WWDG 窗口（Nucleo-F103RB · R06-002） |
| [r06-stm32-f1-toolchain-003.md](./r06-stm32-f1-toolchain-003.md) | 工具链命令 | stm32-f1 | 调度与实时性：速率单调调度 RMS | STM32F1 工具链命令速查表：速率单调调度 RMS（STM32F103C8T6 · R06-003） |
| [r06-stm32-f1-toolchain-004.md](./r06-stm32-f1-toolchain-004.md) | 工具链命令 | stm32-f1 | RTOS 内核与并发：队列长度与阻塞超时 | STM32F1 工具链命令速查表：队列长度与阻塞超时（STM32F103RBT6 · R06-004） |
| [r06-stm32-f1-toolchain-005.md](./r06-stm32-f1-toolchain-005.md) | 工具链命令 | stm32-f1 | 中断优先级与响应：PRIMASK 与临界区保护 | STM32F1 工具链命令速查表：PRIMASK 与临界区保护（STM32F103ZET6 · R06-005） |
| [r06-stm32-f1-toolchain-006.md](./r06-stm32-f1-toolchain-006.md) | 工具链命令 | stm32-f1 | 时钟树与定时源：MSI 多速内部时钟 | STM32F1 工具链命令速查表：MSI 多速内部时钟（Blue Pill F103C8T6 · R06-006） |
| [r06-stm32-f1-toolchain-007.md](./r06-stm32-f1-toolchain-007.md) | 工具链命令 | stm32-f1 | 看门狗与复位安全：早期唤醒中断 EWI | STM32F1 工具链命令速查表：早期唤醒中断 EWI（Nucleo-F103RB · R06-007） |
| [r06-stm32-f1-error-001.md](./r06-stm32-f1-error-001.md) | 错误码 | stm32-f1 | 调度与实时性：事件驱动任务拆分 | STM32F1 错误码速查表：事件驱动任务拆分（Nucleo-F103RB · R06-001） |
| [r06-stm32-f1-error-002.md](./r06-stm32-f1-error-002.md) | 错误码 | stm32-f1 | RTOS 内核与并发：空闲任务与空闲钩子 | STM32F1 错误码速查表：空闲任务与空闲钩子（STM32F103C8T6 · R06-002） |
| [r06-stm32-f1-error-003.md](./r06-stm32-f1-error-003.md) | 错误码 | stm32-f1 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32F1 错误码速查表：软件中断与 PendSV/SVC（STM32F103RBT6 · R06-003） |
| [r06-stm32-f1-error-004.md](./r06-stm32-f1-error-004.md) | 错误码 | stm32-f1 | 时钟树与定时源：多时钟域与外设门控（按型号） | STM32F1 错误码速查表：多时钟域与外设门控（按型号）（STM32F103ZET6 · R06-004） |
| [r06-stm32-f1-error-005.md](./r06-stm32-f1-error-005.md) | 错误码 | stm32-f1 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32F1 错误码速查表：看门狗状态查询与复位原因（Blue Pill F103C8T6 · R06-005） |
| [r06-stm32-f1-error-006.md](./r06-stm32-f1-error-006.md) | 错误码 | stm32-f1 | 调度与实时性：任务优先级与中断屏蔽 | STM32F1 错误码速查表：任务优先级与中断屏蔽（Nucleo-F103RB · R06-006） |
| [r06-stm32-f1-api-001.md](./r06-stm32-f1-api-001.md) | API 对照 | stm32-f1 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | STM32F1 API 对照速查表：时钟精度与 RTOS tick 漂移（STM32F103C8T6 · R06-001） |
| [r06-stm32-f1-api-002.md](./r06-stm32-f1-api-002.md) | API 对照 | stm32-f1 | 看门狗与复位安全：nRF WDT 重载与配置 | STM32F1 API 对照速查表：nRF WDT 重载与配置（STM32F103RBT6 · R06-002） |
| [r06-stm32-f1-api-003.md](./r06-stm32-f1-api-003.md) | API 对照 | stm32-f1 | 调度与实时性：FreeRTOS 抢占与 Tickless 配置 | STM32F1 API 对照速查表：FreeRTOS 抢占与 Tickless 配置（STM32F103ZET6 · R06-003） |
| [r06-stm32-f1-api-004.md](./r06-stm32-f1-api-004.md) | API 对照 | stm32-f1 | RTOS 内核与并发：RTOS 钩子与断言配置 | STM32F1 API 对照速查表：RTOS 钩子与断言配置（Blue Pill F103C8T6 · R06-004） |
| [r06-stm32-f1-api-005.md](./r06-stm32-f1-api-005.md) | API 对照 | stm32-f1 | 中断优先级与响应：DMA 完成中断与半传输 | STM32F1 API 对照速查表：DMA 完成中断与半传输（Nucleo-F103RB · R06-005） |
| [r06-stm32-f1-api-006.md](./r06-stm32-f1-api-006.md) | API 对照 | stm32-f1 | 时钟树与定时源：定时器时钟与 PWM 频率 | STM32F1 API 对照速查表：定时器时钟与 PWM 频率（STM32F103C8T6 · R06-006） |
| [r06-stm32-f1-api-007.md](./r06-stm32-f1-api-007.md) | API 对照 | stm32-f1 | 看门狗与复位安全：看门狗熔丝与选项字节 | STM32F1 API 对照速查表：看门狗熔丝与选项字节（STM32F103RBT6 · R06-007） |
| [r06-stm32-f1-porting-001.md](./r06-stm32-f1-porting-001.md) | 移植/验证 | stm32-f1 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32F1 移植/验证速查表：从 STM32F2 迁到 STM32F1——前后台状态机与静态任务模型对照（STM32F2 → STM32F1 · R06-001） |
| [r06-stm32-f1-porting-002.md](./r06-stm32-f1-porting-002.md) | 移植/验证 | stm32-f1 | 中断优先级与响应：共享中断与中断风暴 | STM32F1 移植/验证速查表：从 STM32WB 迁到 STM32F1——共享中断与中断风暴（STM32WB → STM32F1 · R06-002） |
| [r06-stm32-f1-porting-003.md](./r06-stm32-f1-porting-003.md) | 移植/验证 | stm32-f1 | 时钟树与定时源：时钟树初始化顺序与回读 | STM32F1 移植/验证速查表：从 STM32F4 迁到 STM32F1——时钟树初始化顺序与回读（STM32F4 → STM32F1 · R06-003） |
| [r06-stm32-f1-porting-004.md](./r06-stm32-f1-porting-004.md) | 移植/验证 | stm32-f1 | 看门狗与复位安全：看门狗启动与关闭顺序 | STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——看门狗启动与关闭顺序（STM32L5 → STM32F1 · R06-004） |
| [r06-stm32-f2-pinout-001.md](./r06-stm32-f2-pinout-001.md) | 引脚映射 | stm32-f2 | 中断优先级与响应：中断亲和性与多核分发 | STM32F2 引脚映射速查表：中断亲和性与多核分发（STM32F205RGT6 · R06-001） |
| [r06-stm32-f2-pinout-002.md](./r06-stm32-f2-pinout-002.md) | 引脚映射 | stm32-f2 | 时钟树与定时源：时钟门控与外设使能 | STM32F2 引脚映射速查表：时钟门控与外设使能（STM32F207ZGT6 · R06-002） |
| [r06-stm32-f2-pinout-003.md](./r06-stm32-f2-pinout-003.md) | 引脚映射 | stm32-f2 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | STM32F2 引脚映射速查表：AVR WDT 超时与睡眠唤醒（STM32F215RET6 · R06-003） |
| [r06-stm32-f2-pinout-004.md](./r06-stm32-f2-pinout-004.md) | 引脚映射 | stm32-f2 | 调度与实时性：优先级与周期实验方法 | STM32F2 引脚映射速查表：优先级与周期实验方法（STM32F205RBT6 · R06-004） |
| [r06-stm32-f2-pinout-005.md](./r06-stm32-f2-pinout-005.md) | 引脚映射 | stm32-f2 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32F2 引脚映射速查表：前后台状态机与静态任务模型对照（STM32F207VGT6 · R06-005） |
| [r06-stm32-f2-pinout-006.md](./r06-stm32-f2-pinout-006.md) | 引脚映射 | stm32-f2 | 中断优先级与响应：共享中断与中断风暴 | STM32F2 引脚映射速查表：共享中断与中断风暴（STM32F205RGT6 · R06-006） |
| [r06-stm32-f2-periph-001.md](./r06-stm32-f2-periph-001.md) | 外设/寄存器 | stm32-f2 | 时钟树与定时源：时钟安全系统 CSS | STM32F2 外设/寄存器速查表：时钟安全系统 CSS（STM32F207ZGT6 · R06-001） |
| [r06-stm32-f2-periph-002.md](./r06-stm32-f2-periph-002.md) | 外设/寄存器 | stm32-f2 | 看门狗与复位安全：看门狗与调试冻结 | STM32F2 外设/寄存器速查表：看门狗与调试冻结（STM32F215RET6 · R06-002） |
| [r06-stm32-f2-periph-003.md](./r06-stm32-f2-periph-003.md) | 外设/寄存器 | stm32-f2 | 调度与实时性：抖动测量与周期抖动 | STM32F2 外设/寄存器速查表：抖动测量与周期抖动（STM32F205RBT6 · R06-003） |
| [r06-stm32-f2-periph-004.md](./r06-stm32-f2-periph-004.md) | 外设/寄存器 | stm32-f2 | RTOS 内核与并发：流缓冲区与消息缓冲区 | STM32F2 外设/寄存器速查表：流缓冲区与消息缓冲区（STM32F207VGT6 · R06-004） |
| [r06-stm32-f2-periph-005.md](./r06-stm32-f2-periph-005.md) | 外设/寄存器 | stm32-f2 | 中断优先级与响应：ISR 最小化与延迟处理 | STM32F2 外设/寄存器速查表：ISR 最小化与延迟处理（STM32F205RGT6 · R06-005） |
| [r06-stm32-f2-periph-006.md](./r06-stm32-f2-periph-006.md) | 外设/寄存器 | stm32-f2 | 时钟树与定时源：晶振频偏与负载电容 | STM32F2 外设/寄存器速查表：晶振频偏与负载电容（STM32F207ZGT6 · R06-006） |
| [r06-stm32-f2-wiring-001.md](./r06-stm32-f2-wiring-001.md) | 模块接线 | stm32-f2 | 时钟树与定时源：LPTIM 低功耗定时器时钟 | STM32F2 模块接线速查表：LPTIM 低功耗定时器时钟（STM32F215RET6 · R06-001） |
| [r06-stm32-f2-wiring-002.md](./r06-stm32-f2-wiring-002.md) | 模块接线 | stm32-f2 | 看门狗与复位安全：外部看门狗监控芯片 | STM32F2 模块接线速查表：外部看门狗监控芯片（STM32F205RBT6 · R06-002） |
| [r06-stm32-f2-wiring-003.md](./r06-stm32-f2-wiring-003.md) | 模块接线 | stm32-f2 | 调度与实时性：事件驱动任务拆分 | STM32F2 模块接线速查表：事件驱动任务拆分（STM32F207VGT6 · R06-003） |
| [r06-stm32-f2-toolchain-001.md](./r06-stm32-f2-toolchain-001.md) | 工具链命令 | stm32-f2 | 调度与实时性：上下文切换时间测量 | STM32F2 工具链命令速查表：上下文切换时间测量（STM32F205RBT6 · R06-001） |
| [r06-stm32-f2-toolchain-002.md](./r06-stm32-f2-toolchain-002.md) | 工具链命令 | stm32-f2 | RTOS 内核与并发：递归互斥量与临界区 | STM32F2 工具链命令速查表：递归互斥量与临界区（STM32F207VGT6 · R06-002） |
| [r06-stm32-f2-toolchain-003.md](./r06-stm32-f2-toolchain-003.md) | 工具链命令 | stm32-f2 | 中断优先级与响应：GPIO 中断去抖与清除 | STM32F2 工具链命令速查表：GPIO 中断去抖与清除（STM32F205RGT6 · R06-003） |
| [r06-stm32-f2-toolchain-004.md](./r06-stm32-f2-toolchain-004.md) | 工具链命令 | stm32-f2 | 时钟树与定时源：LPTIM 低功耗定时器时钟 | STM32F2 工具链命令速查表：LPTIM 低功耗定时器时钟（STM32F207ZGT6 · R06-004） |
| [r06-stm32-f2-error-001.md](./r06-stm32-f2-error-001.md) | 错误码 | stm32-f2 | 看门狗与复位安全：看门狗设备与喂狗任务 | STM32F2 错误码速查表：看门狗设备与喂狗任务（STM32F207VGT6 · R06-001） |
| [r06-stm32-f2-error-002.md](./r06-stm32-f2-error-002.md) | 错误码 | stm32-f2 | 调度与实时性：固定优先级抢占与时间片 | STM32F2 错误码速查表：固定优先级抢占与时间片（STM32F205RGT6 · R06-002） |
| [r06-stm32-f2-error-003.md](./r06-stm32-f2-error-003.md) | 错误码 | stm32-f2 | RTOS 内核与并发：单核任务优先级与抢占配置 | STM32F2 错误码速查表：单核任务优先级与抢占配置（STM32F207ZGT6 · R06-003） |
| [r06-stm32-f2-error-004.md](./r06-stm32-f2-error-004.md) | 错误码 | stm32-f2 | 中断优先级与响应：GIC 中断分发与亲和 | STM32F2 错误码速查表：GIC 中断分发与亲和（STM32F215RET6 · R06-004） |
| [r06-stm32-f2-api-001.md](./r06-stm32-f2-api-001.md) | API 对照 | stm32-f2 | 调度与实时性：固定优先级抢占与时间片 | STM32F2 API 对照速查表：固定优先级抢占与时间片（STM32F205RGT6 · R06-001） |
| [r06-stm32-f2-api-002.md](./r06-stm32-f2-api-002.md) | API 对照 | stm32-f2 | RTOS 内核与并发：单核任务优先级与抢占配置 | STM32F2 API 对照速查表：单核任务优先级与抢占配置（STM32F207ZGT6 · R06-002） |
| [r06-stm32-f2-api-003.md](./r06-stm32-f2-api-003.md) | API 对照 | stm32-f2 | 中断优先级与响应：GIC 中断分发与亲和 | STM32F2 API 对照速查表：GIC 中断分发与亲和（STM32F215RET6 · R06-003） |
| [r06-stm32-f2-api-004.md](./r06-stm32-f2-api-004.md) | API 对照 | stm32-f2 | 时钟树与定时源：时钟档位与 Stop/Standby 功耗权衡 | STM32F2 API 对照速查表：时钟档位与 Stop/Standby 功耗权衡（STM32F205RBT6 · R06-004） |
| [r06-stm32-f2-porting-001.md](./r06-stm32-f2-porting-001.md) | 移植/验证 | stm32-f2 | 中断优先级与响应：RTOS 中断优先级上限 | STM32F2 移植/验证速查表：从 STM32MP1 迁到 STM32F2——RTOS 中断优先级上限（STM32MP1 → STM32F2 · R06-001） |
| [r06-stm32-f2-porting-002.md](./r06-stm32-f2-porting-002.md) | 移植/验证 | stm32-f2 | 时钟树与定时源：低功耗模式时钟切换 | STM32F2 移植/验证速查表：从 STM32G0 迁到 STM32F2——低功耗模式时钟切换（STM32G0 → STM32F2 · R06-002） |
| [r06-stm32-f2-porting-003.md](./r06-stm32-f2-porting-003.md) | 移植/验证 | stm32-f2 | 看门狗与复位安全：运行时看门狗任务托管 | STM32F2 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F2——运行时看门狗任务托管（STM32L4/L4+ → STM32F2 · R06-003） |
| [r06-stm32-f3-pinout-001.md](./r06-stm32-f3-pinout-001.md) | 引脚映射 | stm32-f3 | 调度与实时性：死锁与锁顺序 | STM32F3 引脚映射速查表：死锁与锁顺序（STM32F303RCT6 · R06-001） |
| [r06-stm32-f3-pinout-002.md](./r06-stm32-f3-pinout-002.md) | 引脚映射 | stm32-f3 | RTOS 内核与并发：RTOS 运行统计与追踪 | STM32F3 引脚映射速查表：RTOS 运行统计与追踪（STM32F303VCT6 · R06-002） |
| [r06-stm32-f3-pinout-003.md](./r06-stm32-f3-pinout-003.md) | 引脚映射 | stm32-f3 | 中断优先级与响应：中断向量命名与启动文件 | STM32F3 引脚映射速查表：中断向量命名与启动文件（STM32F334R8T6 · R06-003） |
| [r06-stm32-f3-pinout-004.md](./r06-stm32-f3-pinout-004.md) | 引脚映射 | stm32-f3 | 时钟树与定时源：HSE 与 HSI 起振及切换 | STM32F3 引脚映射速查表：HSE 与 HSI 起振及切换（Nucleo-F303RE · R06-004） |
| [r06-stm32-f3-pinout-005.md](./r06-stm32-f3-pinout-005.md) | 引脚映射 | stm32-f3 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | STM32F3 引脚映射速查表：窗口看门狗 WWDG 窗口（STM32F302R8T6 · R06-005） |
| [r06-stm32-f3-pinout-006.md](./r06-stm32-f3-pinout-006.md) | 引脚映射 | stm32-f3 | 调度与实时性：速率单调调度 RMS | STM32F3 引脚映射速查表：速率单调调度 RMS（STM32F303RCT6 · R06-006） |
| [r06-stm32-f3-pinout-007.md](./r06-stm32-f3-pinout-007.md) | 引脚映射 | stm32-f3 | RTOS 内核与并发：队列长度与阻塞超时 | STM32F3 引脚映射速查表：队列长度与阻塞超时（STM32F303VCT6 · R06-007） |
| [r06-stm32-f3-periph-001.md](./r06-stm32-f3-periph-001.md) | 外设/寄存器 | stm32-f3 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | STM32F3 外设/寄存器速查表：PLIC 与 CLIC 中断控制器（STM32F303VCT6 · R06-001） |
| [r06-stm32-f3-periph-002.md](./r06-stm32-f3-periph-002.md) | 外设/寄存器 | stm32-f3 | 时钟树与定时源：SysTick/TIM 时基与 RTC 对照 | STM32F3 外设/寄存器速查表：SysTick/TIM 时基与 RTC 对照（STM32F334R8T6 · R06-002） |
| [r06-stm32-f3-periph-003.md](./r06-stm32-f3-periph-003.md) | 外设/寄存器 | stm32-f3 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | STM32F3 外设/寄存器速查表：MSP430 WDT_A 间隔模式（Nucleo-F303RE · R06-003） |
| [r06-stm32-f3-periph-004.md](./r06-stm32-f3-periph-004.md) | 外设/寄存器 | stm32-f3 | 调度与实时性：任务周期抖动测量方法 | STM32F3 外设/寄存器速查表：任务周期抖动测量方法（STM32F302R8T6 · R06-004） |
| [r06-stm32-f3-periph-005.md](./r06-stm32-f3-periph-005.md) | 外设/寄存器 | stm32-f3 | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | STM32F3 外设/寄存器速查表：FreeRTOS 消息缓冲与 IPC 对照（STM32F303RCT6 · R06-005） |
| [r06-stm32-f3-periph-006.md](./r06-stm32-f3-periph-006.md) | 外设/寄存器 | stm32-f3 | 中断优先级与响应：HardFault 与故障异常定位 | STM32F3 外设/寄存器速查表：HardFault 与故障异常定位（STM32F303VCT6 · R06-006） |
| [r06-stm32-f3-periph-007.md](./r06-stm32-f3-periph-007.md) | 外设/寄存器 | stm32-f3 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32F3 外设/寄存器速查表：外部 32.768 kHz 晶振（STM32F334R8T6 · R06-007） |
| [r06-stm32-f3-wiring-001.md](./r06-stm32-f3-wiring-001.md) | 模块接线 | stm32-f3 | 中断优先级与响应：按键中断与任务通知 | STM32F3 模块接线速查表：按键中断与任务通知（STM32F334R8T6 · R06-001） |
| [r06-stm32-f3-wiring-002.md](./r06-stm32-f3-wiring-002.md) | 模块接线 | stm32-f3 | 时钟树与定时源：时钟故障与复位标志 | STM32F3 模块接线速查表：时钟故障与复位标志（Nucleo-F303RE · R06-002） |
| [r06-stm32-f3-wiring-003.md](./r06-stm32-f3-wiring-003.md) | 模块接线 | stm32-f3 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STM32F3 模块接线速查表：独立看门狗 IWDG 超时计算（STM32F302R8T6 · R06-003） |
| [r06-stm32-f3-wiring-004.md](./r06-stm32-f3-wiring-004.md) | 模块接线 | stm32-f3 | 调度与实时性：优先级调度与就绪队列 | STM32F3 模块接线速查表：优先级调度与就绪队列（STM32F303RCT6 · R06-004） |
| [r06-stm32-f3-toolchain-001.md](./r06-stm32-f3-toolchain-001.md) | 工具链命令 | stm32-f3 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32F3 工具链命令速查表：RTOS 中断安全 API 规则（Nucleo-F303RE · R06-001） |
| [r06-stm32-f3-toolchain-002.md](./r06-stm32-f3-toolchain-002.md) | 工具链命令 | stm32-f3 | 中断优先级与响应：NVIC 优先级分组与抢占 | STM32F3 工具链命令速查表：NVIC 优先级分组与抢占（STM32F302R8T6 · R06-002） |
| [r06-stm32-f3-toolchain-003.md](./r06-stm32-f3-toolchain-003.md) | 工具链命令 | stm32-f3 | 时钟树与定时源：PLL 倍频与分频配置 | STM32F3 工具链命令速查表：PLL 倍频与分频配置（STM32F303RCT6 · R06-003） |
| [r06-stm32-f3-toolchain-004.md](./r06-stm32-f3-toolchain-004.md) | 工具链命令 | stm32-f3 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | STM32F3 工具链命令速查表：任务看门狗 TWDT 与喂狗（STM32F303VCT6 · R06-004） |
| [r06-stm32-f3-toolchain-005.md](./r06-stm32-f3-toolchain-005.md) | 工具链命令 | stm32-f3 | 调度与实时性：最早截止优先 EDF | STM32F3 工具链命令速查表：最早截止优先 EDF（STM32F334R8T6 · R06-005） |
| [r06-stm32-f3-error-001.md](./r06-stm32-f3-error-001.md) | 错误码 | stm32-f3 | 看门狗与复位安全：早期唤醒中断 EWI | STM32F3 错误码速查表：早期唤醒中断 EWI（STM32F302R8T6 · R06-001） |
| [r06-stm32-f3-error-002.md](./r06-stm32-f3-error-002.md) | 错误码 | stm32-f3 | 调度与实时性：任务周期与截止时间 | STM32F3 错误码速查表：任务周期与截止时间（STM32F303RCT6 · R06-002） |
| [r06-stm32-f3-error-003.md](./r06-stm32-f3-error-003.md) | 错误码 | stm32-f3 | RTOS 内核与并发：任务通知替代队列 | STM32F3 错误码速查表：任务通知替代队列（STM32F303VCT6 · R06-003） |
| [r06-stm32-f3-error-004.md](./r06-stm32-f3-error-004.md) | 错误码 | stm32-f3 | 中断优先级与响应：中断标志清除与重复进入 | STM32F3 错误码速查表：中断标志清除与重复进入（STM32F334R8T6 · R06-004） |
| [r06-stm32-f3-error-005.md](./r06-stm32-f3-error-005.md) | 错误码 | stm32-f3 | 时钟树与定时源：定时器预分频与计数周期 | STM32F3 错误码速查表：定时器预分频与计数周期（Nucleo-F303RE · R06-005） |
| [r06-stm32-f3-api-001.md](./r06-stm32-f3-api-001.md) | API 对照 | stm32-f3 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32F3 API 对照速查表：看门狗状态查询与复位原因（STM32F303RCT6 · R06-001） |
| [r06-stm32-f3-api-002.md](./r06-stm32-f3-api-002.md) | API 对照 | stm32-f3 | 调度与实时性：任务优先级与中断屏蔽 | STM32F3 API 对照速查表：任务优先级与中断屏蔽（STM32F303VCT6 · R06-002） |
| [r06-stm32-f3-api-003.md](./r06-stm32-f3-api-003.md) | API 对照 | stm32-f3 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | STM32F3 API 对照速查表：FreeRTOS 队列与信号量对照（STM32F334R8T6 · R06-003） |
| [r06-stm32-f3-api-004.md](./r06-stm32-f3-api-004.md) | API 对照 | stm32-f3 | 中断优先级与响应：中断优先级反转与屏蔽 | STM32F3 API 对照速查表：中断优先级反转与屏蔽（Nucleo-F303RE · R06-004） |
| [r06-stm32-f3-porting-001.md](./r06-stm32-f3-porting-001.md) | 移植/验证 | stm32-f3 | 调度与实时性：优先级与周期实验方法 | STM32F3 移植/验证速查表：从 STM32F0 迁到 STM32F3——优先级与周期实验方法（STM32F0 → STM32F3 · R06-001） |
| [r06-stm32-f3-porting-002.md](./r06-stm32-f3-porting-002.md) | 移植/验证 | stm32-f3 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32F3 移植/验证速查表：从 STM32G0 迁到 STM32F3——前后台状态机与静态任务模型对照（STM32G0 → STM32F3 · R06-002） |
| [r06-stm32-f3-porting-003.md](./r06-stm32-f3-porting-003.md) | 移植/验证 | stm32-f3 | 中断优先级与响应：共享中断与中断风暴 | STM32F3 移植/验证速查表：从 STM32F0 迁到 STM32F3——共享中断与中断风暴（STM32F0 → STM32F3 · R06-003） |
| [r06-stm32-f4-pinout-001.md](./r06-stm32-f4-pinout-001.md) | 引脚映射 | stm32-f4 | RTOS 内核与并发：空闲任务与空闲钩子 | STM32F4 引脚映射速查表：空闲任务与空闲钩子（STM32F407VGT6 · R06-001） |
| [r06-stm32-f4-pinout-002.md](./r06-stm32-f4-pinout-002.md) | 引脚映射 | stm32-f4 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32F4 引脚映射速查表：软件中断与 PendSV/SVC（STM32F405RGT6 · R06-002） |
| [r06-stm32-f4-pinout-003.md](./r06-stm32-f4-pinout-003.md) | 引脚映射 | stm32-f4 | 时钟树与定时源：多时钟域与外设门控（按型号） | STM32F4 引脚映射速查表：多时钟域与外设门控（按型号）（STM32F411CEU6 · R06-003） |
| [r06-stm32-f4-pinout-004.md](./r06-stm32-f4-pinout-004.md) | 引脚映射 | stm32-f4 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32F4 引脚映射速查表：看门狗状态查询与复位原因（STM32F429IGT6 · R06-004） |
| [r06-stm32-f4-pinout-005.md](./r06-stm32-f4-pinout-005.md) | 引脚映射 | stm32-f4 | 调度与实时性：任务优先级与中断屏蔽 | STM32F4 引脚映射速查表：任务优先级与中断屏蔽（Discovery STM32F407G-DISC1 · R06-005） |
| [r06-stm32-f4-pinout-006.md](./r06-stm32-f4-pinout-006.md) | 引脚映射 | stm32-f4 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | STM32F4 引脚映射速查表：FreeRTOS 队列与信号量对照（STM32F407VGT6 · R06-006） |
| [r06-stm32-f4-pinout-007.md](./r06-stm32-f4-pinout-007.md) | 引脚映射 | stm32-f4 | 中断优先级与响应：中断优先级反转与屏蔽 | STM32F4 引脚映射速查表：中断优先级反转与屏蔽（STM32F405RGT6 · R06-007） |
| [r06-stm32-f4-pinout-008.md](./r06-stm32-f4-pinout-008.md) | 引脚映射 | stm32-f4 | 时钟树与定时源：RTC 日历与闹钟唤醒 | STM32F4 引脚映射速查表：RTC 日历与闹钟唤醒（STM32F411CEU6 · R06-008） |
| [r06-stm32-f4-pinout-009.md](./r06-stm32-f4-pinout-009.md) | 引脚映射 | stm32-f4 | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | STM32F4 引脚映射速查表：RP2040 WATCHDOG 寄存器（STM32F429IGT6 · R06-009） |
| [r06-stm32-f4-pinout-010.md](./r06-stm32-f4-pinout-010.md) | 引脚映射 | stm32-f4 | 调度与实时性：栈水位与任务栈规划 | STM32F4 引脚映射速查表：栈水位与任务栈规划（Discovery STM32F407G-DISC1 · R06-010） |
| [r06-stm32-f4-pinout-011.md](./r06-stm32-f4-pinout-011.md) | 引脚映射 | stm32-f4 | RTOS 内核与并发：RTOS 任务看门狗集成 | STM32F4 引脚映射速查表：RTOS 任务看门狗集成（STM32F407VGT6 · R06-011） |
| [r06-stm32-f4-pinout-012.md](./r06-stm32-f4-pinout-012.md) | 引脚映射 | stm32-f4 | 中断优先级与响应：按键中断与任务通知 | STM32F4 引脚映射速查表：按键中断与任务通知（STM32F405RGT6 · R06-012） |
| [r06-stm32-f4-periph-001.md](./r06-stm32-f4-periph-001.md) | 外设/寄存器 | stm32-f4 | 时钟树与定时源：SysTick 时钟源与重载值 | STM32F4 外设/寄存器速查表：SysTick 时钟源与重载值（STM32F405RGT6 · R06-001） |
| [r06-stm32-f4-periph-002.md](./r06-stm32-f4-periph-002.md) | 外设/寄存器 | stm32-f4 | 看门狗与复位安全：RTC 看门狗与深睡 | STM32F4 外设/寄存器速查表：RTC 看门狗与深睡（STM32F411CEU6 · R06-002） |
| [r06-stm32-f4-periph-003.md](./r06-stm32-f4-periph-003.md) | 外设/寄存器 | stm32-f4 | 调度与实时性：上下文切换时间测量 | STM32F4 外设/寄存器速查表：上下文切换时间测量（STM32F429IGT6 · R06-003） |
| [r06-stm32-f4-periph-004.md](./r06-stm32-f4-periph-004.md) | 外设/寄存器 | stm32-f4 | RTOS 内核与并发：递归互斥量与临界区 | STM32F4 外设/寄存器速查表：递归互斥量与临界区（Discovery STM32F407G-DISC1 · R06-004） |
| [r06-stm32-f4-periph-005.md](./r06-stm32-f4-periph-005.md) | 外设/寄存器 | stm32-f4 | 中断优先级与响应：GPIO 中断去抖与清除 | STM32F4 外设/寄存器速查表：GPIO 中断去抖与清除（STM32F407VGT6 · R06-005） |
| [r06-stm32-f4-periph-006.md](./r06-stm32-f4-periph-006.md) | 外设/寄存器 | stm32-f4 | 时钟树与定时源：LPTIM 低功耗定时器时钟 | STM32F4 外设/寄存器速查表：LPTIM 低功耗定时器时钟（STM32F405RGT6 · R06-006） |
| [r06-stm32-f4-periph-007.md](./r06-stm32-f4-periph-007.md) | 外设/寄存器 | stm32-f4 | 看门狗与复位安全：外部看门狗监控芯片 | STM32F4 外设/寄存器速查表：外部看门狗监控芯片（STM32F411CEU6 · R06-007） |
| [r06-stm32-f4-periph-008.md](./r06-stm32-f4-periph-008.md) | 外设/寄存器 | stm32-f4 | 调度与实时性：事件驱动任务拆分 | STM32F4 外设/寄存器速查表：事件驱动任务拆分（STM32F429IGT6 · R06-008） |
| [r06-stm32-f4-periph-009.md](./r06-stm32-f4-periph-009.md) | 外设/寄存器 | stm32-f4 | RTOS 内核与并发：空闲任务与空闲钩子 | STM32F4 外设/寄存器速查表：空闲任务与空闲钩子（Discovery STM32F407G-DISC1 · R06-009） |
| [r06-stm32-f4-periph-010.md](./r06-stm32-f4-periph-010.md) | 外设/寄存器 | stm32-f4 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32F4 外设/寄存器速查表：软件中断与 PendSV/SVC（STM32F407VGT6 · R06-010） |
| [r06-stm32-f4-periph-011.md](./r06-stm32-f4-periph-011.md) | 外设/寄存器 | stm32-f4 | 时钟树与定时源：多时钟域与外设门控（按型号） | STM32F4 外设/寄存器速查表：多时钟域与外设门控（按型号）（STM32F405RGT6 · R06-011） |
| [r06-stm32-f4-periph-012.md](./r06-stm32-f4-periph-012.md) | 外设/寄存器 | stm32-f4 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32F4 外设/寄存器速查表：看门狗状态查询与复位原因（STM32F411CEU6 · R06-012） |
| [r06-stm32-f4-wiring-001.md](./r06-stm32-f4-wiring-001.md) | 模块接线 | stm32-f4 | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | STM32F4 模块接线速查表：RP2040 WATCHDOG 寄存器（STM32F411CEU6 · R06-001） |
| [r06-stm32-f4-wiring-002.md](./r06-stm32-f4-wiring-002.md) | 模块接线 | stm32-f4 | 调度与实时性：栈水位与任务栈规划 | STM32F4 模块接线速查表：栈水位与任务栈规划（STM32F429IGT6 · R06-002） |
| [r06-stm32-f4-wiring-003.md](./r06-stm32-f4-wiring-003.md) | 模块接线 | stm32-f4 | RTOS 内核与并发：RTOS 任务看门狗集成 | STM32F4 模块接线速查表：RTOS 任务看门狗集成（Discovery STM32F407G-DISC1 · R06-003） |
| [r06-stm32-f4-wiring-004.md](./r06-stm32-f4-wiring-004.md) | 模块接线 | stm32-f4 | 中断优先级与响应：按键中断与任务通知 | STM32F4 模块接线速查表：按键中断与任务通知（STM32F407VGT6 · R06-004） |
| [r06-stm32-f4-wiring-005.md](./r06-stm32-f4-wiring-005.md) | 模块接线 | stm32-f4 | 时钟树与定时源：时钟故障与复位标志 | STM32F4 模块接线速查表：时钟故障与复位标志（STM32F405RGT6 · R06-005） |
| [r06-stm32-f4-wiring-006.md](./r06-stm32-f4-wiring-006.md) | 模块接线 | stm32-f4 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STM32F4 模块接线速查表：独立看门狗 IWDG 超时计算（STM32F411CEU6 · R06-006） |
| [r06-stm32-f4-wiring-007.md](./r06-stm32-f4-wiring-007.md) | 模块接线 | stm32-f4 | 调度与实时性：优先级调度与就绪队列 | STM32F4 模块接线速查表：优先级调度与就绪队列（STM32F429IGT6 · R06-007） |
| [r06-stm32-f4-toolchain-001.md](./r06-stm32-f4-toolchain-001.md) | 工具链命令 | stm32-f4 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | STM32F4 工具链命令速查表：RTC 时钟源 LSE 与 LSI 校准（STM32F429IGT6 · R06-001） |
| [r06-stm32-f4-toolchain-002.md](./r06-stm32-f4-toolchain-002.md) | 工具链命令 | stm32-f4 | 看门狗与复位安全：看门狗复位标志与原因 | STM32F4 工具链命令速查表：看门狗复位标志与原因（Discovery STM32F407G-DISC1 · R06-002） |
| [r06-stm32-f4-toolchain-003.md](./r06-stm32-f4-toolchain-003.md) | 工具链命令 | stm32-f4 | 调度与实时性：CPU 负载与空闲任务统计 | STM32F4 工具链命令速查表：CPU 负载与空闲任务统计（STM32F407VGT6 · R06-003） |
| [r06-stm32-f4-toolchain-004.md](./r06-stm32-f4-toolchain-004.md) | 工具链命令 | stm32-f4 | RTOS 内核与并发：事件组与多任务同步 | STM32F4 工具链命令速查表：事件组与多任务同步（STM32F405RGT6 · R06-004） |
| [r06-stm32-f4-toolchain-005.md](./r06-stm32-f4-toolchain-005.md) | 工具链命令 | stm32-f4 | 中断优先级与响应：定时器更新与比较中断 | STM32F4 工具链命令速查表：定时器更新与比较中断（STM32F411CEU6 · R06-005） |
| [r06-stm32-f4-toolchain-006.md](./r06-stm32-f4-toolchain-006.md) | 工具链命令 | stm32-f4 | 时钟树与定时源：看门狗时钟 LSI 偏差 | STM32F4 工具链命令速查表：看门狗时钟 LSI 偏差（STM32F429IGT6 · R06-006） |
| [r06-stm32-f4-toolchain-007.md](./r06-stm32-f4-toolchain-007.md) | 工具链命令 | stm32-f4 | 看门狗与复位安全：看门狗超时与 LSI 公差 | STM32F4 工具链命令速查表：看门狗超时与 LSI 公差（Discovery STM32F407G-DISC1 · R06-007） |
| [r06-stm32-f4-toolchain-008.md](./r06-stm32-f4-toolchain-008.md) | 工具链命令 | stm32-f4 | 调度与实时性：看门狗与调度健康监控 | STM32F4 工具链命令速查表：看门狗与调度健康监控（STM32F407VGT6 · R06-008） |
| [r06-stm32-f4-toolchain-009.md](./r06-stm32-f4-toolchain-009.md) | 工具链命令 | stm32-f4 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | STM32F4 工具链命令速查表：Tickless Idle 低功耗节拍（STM32F405RGT6 · R06-009） |
| [r06-stm32-f4-error-001.md](./r06-stm32-f4-error-001.md) | 错误码 | stm32-f4 | 中断优先级与响应：EXTI 线映射与触发沿 | STM32F4 错误码速查表：EXTI 线映射与触发沿（Discovery STM32F407G-DISC1 · R06-001） |
| [r06-stm32-f4-error-002.md](./r06-stm32-f4-error-002.md) | 错误码 | stm32-f4 | 时钟树与定时源：MCO 时钟输出与测量 | STM32F4 错误码速查表：MCO 时钟输出与测量（STM32F407VGT6 · R06-002） |
| [r06-stm32-f4-error-003.md](./r06-stm32-f4-error-003.md) | 错误码 | stm32-f4 | 看门狗与复位安全：低优先级任务喂狗风险 | STM32F4 错误码速查表：低优先级任务喂狗风险（STM32F405RGT6 · R06-003） |
| [r06-stm32-f4-error-004.md](./r06-stm32-f4-error-004.md) | 错误码 | stm32-f4 | 调度与实时性：协同式调度与状态机 | STM32F4 错误码速查表：协同式调度与状态机（STM32F411CEU6 · R06-004） |
| [r06-stm32-f4-error-005.md](./r06-stm32-f4-error-005.md) | 错误码 | stm32-f4 | RTOS 内核与并发：软件定时器与定时器服务任务 | STM32F4 错误码速查表：软件定时器与定时器服务任务（STM32F429IGT6 · R06-005） |
| [r06-stm32-f4-error-006.md](./r06-stm32-f4-error-006.md) | 错误码 | stm32-f4 | 中断优先级与响应：RTOS 中断优先级上限 | STM32F4 错误码速查表：RTOS 中断优先级上限（Discovery STM32F407G-DISC1 · R06-006） |
| [r06-stm32-f4-error-007.md](./r06-stm32-f4-error-007.md) | 错误码 | stm32-f4 | 时钟树与定时源：低功耗模式时钟切换 | STM32F4 错误码速查表：低功耗模式时钟切换（STM32F407VGT6 · R06-007） |
| [r06-stm32-f4-api-001.md](./r06-stm32-f4-api-001.md) | API 对照 | stm32-f4 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32F4 API 对照速查表：RTOS 中断安全 API 规则（STM32F407VGT6 · R06-001） |
| [r06-stm32-f4-api-002.md](./r06-stm32-f4-api-002.md) | API 对照 | stm32-f4 | 中断优先级与响应：NVIC 优先级分组与抢占 | STM32F4 API 对照速查表：NVIC 优先级分组与抢占（STM32F405RGT6 · R06-002） |
| [r06-stm32-f4-api-003.md](./r06-stm32-f4-api-003.md) | API 对照 | stm32-f4 | 时钟树与定时源：PLL 倍频与分频配置 | STM32F4 API 对照速查表：PLL 倍频与分频配置（STM32F411CEU6 · R06-003） |
| [r06-stm32-f4-api-004.md](./r06-stm32-f4-api-004.md) | API 对照 | stm32-f4 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | STM32F4 API 对照速查表：任务看门狗 TWDT 与喂狗（STM32F429IGT6 · R06-004） |
| [r06-stm32-f4-api-005.md](./r06-stm32-f4-api-005.md) | API 对照 | stm32-f4 | 调度与实时性：最早截止优先 EDF | STM32F4 API 对照速查表：最早截止优先 EDF（Discovery STM32F407G-DISC1 · R06-005） |
| [r06-stm32-f4-api-006.md](./r06-stm32-f4-api-006.md) | API 对照 | stm32-f4 | RTOS 内核与并发：二值信号量与计数信号量 | STM32F4 API 对照速查表：二值信号量与计数信号量（STM32F407VGT6 · R06-006） |
| [r06-stm32-f4-api-007.md](./r06-stm32-f4-api-007.md) | API 对照 | stm32-f4 | 中断优先级与响应：向量表重定位与 Bootloader | STM32F4 API 对照速查表：向量表重定位与 Bootloader（STM32F405RGT6 · R06-007） |
| [r06-stm32-f4-api-008.md](./r06-stm32-f4-api-008.md) | API 对照 | stm32-f4 | 时钟树与定时源：时钟安全系统 CSS | STM32F4 API 对照速查表：时钟安全系统 CSS（STM32F411CEU6 · R06-008） |
| [r06-stm32-f4-porting-001.md](./r06-stm32-f4-porting-001.md) | 移植/验证 | stm32-f4 | RTOS 内核与并发：队列长度与阻塞超时 | STM32F4 移植/验证速查表：从 STM32F0 迁到 STM32F4——队列长度与阻塞超时（STM32F0 → STM32F4 · R06-001） |
| [r06-stm32-f4-porting-002.md](./r06-stm32-f4-porting-002.md) | 移植/验证 | stm32-f4 | 中断优先级与响应：PRIMASK 与临界区保护 | STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——PRIMASK 与临界区保护（STM32MP1 → STM32F4 · R06-002） |
| [r06-stm32-f4-porting-003.md](./r06-stm32-f4-porting-003.md) | 移植/验证 | stm32-f4 | 时钟树与定时源：MSI 多速内部时钟 | STM32F4 移植/验证速查表：从 STM32F3 迁到 STM32F4——MSI 多速内部时钟（STM32F3 → STM32F4 · R06-003） |
| [r06-stm32-f4-porting-004.md](./r06-stm32-f4-porting-004.md) | 移植/验证 | stm32-f4 | 看门狗与复位安全：早期唤醒中断 EWI | STM32F4 移植/验证速查表：从 STM32L0 迁到 STM32F4——早期唤醒中断 EWI（STM32L0 → STM32F4 · R06-004） |
| [r06-stm32-f4-porting-005.md](./r06-stm32-f4-porting-005.md) | 移植/验证 | stm32-f4 | 调度与实时性：任务周期与截止时间 | STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——任务周期与截止时间（STM32L5 → STM32F4 · R06-005） |
| [r06-stm32-f7-pinout-001.md](./r06-stm32-f7-pinout-001.md) | 引脚映射 | stm32-f7 | 看门狗与复位安全：看门狗启动与关闭顺序 | STM32F7 引脚映射速查表：看门狗启动与关闭顺序（STM32F746ZGT6 · R06-001） |
| [r06-stm32-f7-pinout-002.md](./r06-stm32-f7-pinout-002.md) | 引脚映射 | stm32-f7 | 调度与实时性：死锁与锁顺序 | STM32F7 引脚映射速查表：死锁与锁顺序（STM32F767ZIT6 · R06-002） |
| [r06-stm32-f7-pinout-003.md](./r06-stm32-f7-pinout-003.md) | 引脚映射 | stm32-f7 | RTOS 内核与并发：RTOS 运行统计与追踪 | STM32F7 引脚映射速查表：RTOS 运行统计与追踪（STM32F722RET6 · R06-003） |
| [r06-stm32-f7-pinout-004.md](./r06-stm32-f7-pinout-004.md) | 引脚映射 | stm32-f7 | 中断优先级与响应：中断向量命名与启动文件 | STM32F7 引脚映射速查表：中断向量命名与启动文件（STM32F746G-DISCO · R06-004） |
| [r06-stm32-f7-pinout-005.md](./r06-stm32-f7-pinout-005.md) | 引脚映射 | stm32-f7 | 时钟树与定时源：HSE 与 HSI 起振及切换 | STM32F7 引脚映射速查表：HSE 与 HSI 起振及切换（Nucleo-F767ZI · R06-005） |
| [r06-stm32-f7-pinout-006.md](./r06-stm32-f7-pinout-006.md) | 引脚映射 | stm32-f7 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | STM32F7 引脚映射速查表：窗口看门狗 WWDG 窗口（STM32F746ZGT6 · R06-006） |
| [r06-stm32-f7-pinout-007.md](./r06-stm32-f7-pinout-007.md) | 引脚映射 | stm32-f7 | 调度与实时性：速率单调调度 RMS | STM32F7 引脚映射速查表：速率单调调度 RMS（STM32F767ZIT6 · R06-007） |
| [r06-stm32-f7-pinout-008.md](./r06-stm32-f7-pinout-008.md) | 引脚映射 | stm32-f7 | RTOS 内核与并发：队列长度与阻塞超时 | STM32F7 引脚映射速查表：队列长度与阻塞超时（STM32F722RET6 · R06-008） |
| [r06-stm32-f7-pinout-009.md](./r06-stm32-f7-pinout-009.md) | 引脚映射 | stm32-f7 | 中断优先级与响应：PRIMASK 与临界区保护 | STM32F7 引脚映射速查表：PRIMASK 与临界区保护（STM32F746G-DISCO · R06-009） |
| [r06-stm32-f7-periph-001.md](./r06-stm32-f7-periph-001.md) | 外设/寄存器 | stm32-f7 | 调度与实时性：事件驱动任务拆分 | STM32F7 外设/寄存器速查表：事件驱动任务拆分（STM32F767ZIT6 · R06-001） |
| [r06-stm32-f7-periph-002.md](./r06-stm32-f7-periph-002.md) | 外设/寄存器 | stm32-f7 | RTOS 内核与并发：空闲任务与空闲钩子 | STM32F7 外设/寄存器速查表：空闲任务与空闲钩子（STM32F722RET6 · R06-002） |
| [r06-stm32-f7-periph-003.md](./r06-stm32-f7-periph-003.md) | 外设/寄存器 | stm32-f7 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32F7 外设/寄存器速查表：软件中断与 PendSV/SVC（STM32F746G-DISCO · R06-003） |
| [r06-stm32-f7-periph-004.md](./r06-stm32-f7-periph-004.md) | 外设/寄存器 | stm32-f7 | 时钟树与定时源：多时钟域与外设门控（按型号） | STM32F7 外设/寄存器速查表：多时钟域与外设门控（按型号）（Nucleo-F767ZI · R06-004） |
| [r06-stm32-f7-periph-005.md](./r06-stm32-f7-periph-005.md) | 外设/寄存器 | stm32-f7 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32F7 外设/寄存器速查表：看门狗状态查询与复位原因（STM32F746ZGT6 · R06-005） |
| [r06-stm32-f7-periph-006.md](./r06-stm32-f7-periph-006.md) | 外设/寄存器 | stm32-f7 | 调度与实时性：任务优先级与中断屏蔽 | STM32F7 外设/寄存器速查表：任务优先级与中断屏蔽（STM32F767ZIT6 · R06-006） |
| [r06-stm32-f7-periph-007.md](./r06-stm32-f7-periph-007.md) | 外设/寄存器 | stm32-f7 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | STM32F7 外设/寄存器速查表：FreeRTOS 队列与信号量对照（STM32F722RET6 · R06-007） |
| [r06-stm32-f7-periph-008.md](./r06-stm32-f7-periph-008.md) | 外设/寄存器 | stm32-f7 | 中断优先级与响应：中断优先级反转与屏蔽 | STM32F7 外设/寄存器速查表：中断优先级反转与屏蔽（STM32F746G-DISCO · R06-008） |
| [r06-stm32-f7-periph-009.md](./r06-stm32-f7-periph-009.md) | 外设/寄存器 | stm32-f7 | 时钟树与定时源：RTC 日历与闹钟唤醒 | STM32F7 外设/寄存器速查表：RTC 日历与闹钟唤醒（Nucleo-F767ZI · R06-009） |
| [r06-stm32-f7-wiring-001.md](./r06-stm32-f7-wiring-001.md) | 模块接线 | stm32-f7 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | STM32F7 模块接线速查表：MSP430 WDT_A 间隔模式（STM32F722RET6 · R06-001） |
| [r06-stm32-f7-wiring-002.md](./r06-stm32-f7-wiring-002.md) | 模块接线 | stm32-f7 | 调度与实时性：任务周期抖动测量方法 | STM32F7 模块接线速查表：任务周期抖动测量方法（STM32F746G-DISCO · R06-002） |
| [r06-stm32-f7-wiring-003.md](./r06-stm32-f7-wiring-003.md) | 模块接线 | stm32-f7 | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | STM32F7 模块接线速查表：FreeRTOS 消息缓冲与 IPC 对照（Nucleo-F767ZI · R06-003） |
| [r06-stm32-f7-wiring-004.md](./r06-stm32-f7-wiring-004.md) | 模块接线 | stm32-f7 | 中断优先级与响应：HardFault 与故障异常定位 | STM32F7 模块接线速查表：HardFault 与故障异常定位（STM32F746ZGT6 · R06-004） |
| [r06-stm32-f7-wiring-005.md](./r06-stm32-f7-wiring-005.md) | 模块接线 | stm32-f7 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32F7 模块接线速查表：外部 32.768 kHz 晶振（STM32F767ZIT6 · R06-005） |
| [r06-stm32-f7-toolchain-001.md](./r06-stm32-f7-toolchain-001.md) | 工具链命令 | stm32-f7 | 看门狗与复位安全：运行时看门狗任务托管 | STM32F7 工具链命令速查表：运行时看门狗任务托管（STM32F746G-DISCO · R06-001） |
| [r06-stm32-f7-toolchain-002.md](./r06-stm32-f7-toolchain-002.md) | 工具链命令 | stm32-f7 | 调度与实时性：截止时间调度与可调度性分析 | STM32F7 工具链命令速查表：截止时间调度与可调度性分析（Nucleo-F767ZI · R06-002） |
| [r06-stm32-f7-toolchain-003.md](./r06-stm32-f7-toolchain-003.md) | 工具链命令 | stm32-f7 | RTOS 内核与并发：ISR 到任务的延迟处理 | STM32F7 工具链命令速查表：ISR 到任务的延迟处理（STM32F746ZGT6 · R06-003） |
| [r06-stm32-f7-toolchain-004.md](./r06-stm32-f7-toolchain-004.md) | 工具链命令 | stm32-f7 | 中断优先级与响应：看门狗与唤醒中断 | STM32F7 工具链命令速查表：看门狗与唤醒中断（STM32F767ZIT6 · R06-004） |
| [r06-stm32-f7-toolchain-005.md](./r06-stm32-f7-toolchain-005.md) | 工具链命令 | stm32-f7 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | STM32F7 工具链命令速查表：时钟精度与 RTOS tick 漂移（STM32F722RET6 · R06-005） |
| [r06-stm32-f7-toolchain-006.md](./r06-stm32-f7-toolchain-006.md) | 工具链命令 | stm32-f7 | 看门狗与复位安全：nRF WDT 重载与配置 | STM32F7 工具链命令速查表：nRF WDT 重载与配置（STM32F746G-DISCO · R06-006） |
| [r06-stm32-f7-error-001.md](./r06-stm32-f7-error-001.md) | 错误码 | stm32-f7 | 调度与实时性：任务优先级与中断屏蔽 | STM32F7 错误码速查表：任务优先级与中断屏蔽（Nucleo-F767ZI · R06-001） |
| [r06-stm32-f7-error-002.md](./r06-stm32-f7-error-002.md) | 错误码 | stm32-f7 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | STM32F7 错误码速查表：FreeRTOS 队列与信号量对照（STM32F746ZGT6 · R06-002） |
| [r06-stm32-f7-error-003.md](./r06-stm32-f7-error-003.md) | 错误码 | stm32-f7 | 中断优先级与响应：中断优先级反转与屏蔽 | STM32F7 错误码速查表：中断优先级反转与屏蔽（STM32F767ZIT6 · R06-003） |
| [r06-stm32-f7-error-004.md](./r06-stm32-f7-error-004.md) | 错误码 | stm32-f7 | 时钟树与定时源：RTC 日历与闹钟唤醒 | STM32F7 错误码速查表：RTC 日历与闹钟唤醒（STM32F722RET6 · R06-004） |
| [r06-stm32-f7-error-005.md](./r06-stm32-f7-error-005.md) | 错误码 | stm32-f7 | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | STM32F7 错误码速查表：RP2040 WATCHDOG 寄存器（STM32F746G-DISCO · R06-005） |
| [r06-stm32-f7-error-006.md](./r06-stm32-f7-error-006.md) | 错误码 | stm32-f7 | 调度与实时性：栈水位与任务栈规划 | STM32F7 错误码速查表：栈水位与任务栈规划（Nucleo-F767ZI · R06-006） |
| [r06-stm32-f7-api-001.md](./r06-stm32-f7-api-001.md) | API 对照 | stm32-f7 | 中断优先级与响应：中断向量命名与启动文件 | STM32F7 API 对照速查表：中断向量命名与启动文件（STM32F746ZGT6 · R06-001） |
| [r06-stm32-f7-api-002.md](./r06-stm32-f7-api-002.md) | API 对照 | stm32-f7 | 时钟树与定时源：HSE 与 HSI 起振及切换 | STM32F7 API 对照速查表：HSE 与 HSI 起振及切换（STM32F767ZIT6 · R06-002） |
| [r06-stm32-f7-api-003.md](./r06-stm32-f7-api-003.md) | API 对照 | stm32-f7 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | STM32F7 API 对照速查表：窗口看门狗 WWDG 窗口（STM32F722RET6 · R06-003） |
| [r06-stm32-f7-api-004.md](./r06-stm32-f7-api-004.md) | API 对照 | stm32-f7 | 调度与实时性：速率单调调度 RMS | STM32F7 API 对照速查表：速率单调调度 RMS（STM32F746G-DISCO · R06-004） |
| [r06-stm32-f7-api-005.md](./r06-stm32-f7-api-005.md) | API 对照 | stm32-f7 | RTOS 内核与并发：队列长度与阻塞超时 | STM32F7 API 对照速查表：队列长度与阻塞超时（Nucleo-F767ZI · R06-005） |
| [r06-stm32-f7-api-006.md](./r06-stm32-f7-api-006.md) | API 对照 | stm32-f7 | 中断优先级与响应：PRIMASK 与临界区保护 | STM32F7 API 对照速查表：PRIMASK 与临界区保护（STM32F746ZGT6 · R06-006） |
| [r06-stm32-f7-porting-001.md](./r06-stm32-f7-porting-001.md) | 移植/验证 | stm32-f7 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | STM32F7 移植/验证速查表：从 STM32G4 迁到 STM32F7——看门狗在 Tickless 下的处理（STM32G4 → STM32F7 · R06-001） |
| [r06-stm32-f7-porting-002.md](./r06-stm32-f7-porting-002.md) | 移植/验证 | stm32-f7 | 调度与实时性：单核负载与任务优先级规划 | STM32F7 移植/验证速查表：从 STM32MP1 迁到 STM32F7——单核负载与任务优先级规划（STM32MP1 → STM32F7 · R06-002） |
| [r06-stm32-f7-porting-003.md](./r06-stm32-f7-porting-003.md) | 移植/验证 | stm32-f7 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——RTOS 堆方案 heap_1 至 heap_5（STM32L4/L4+ → STM32F7 · R06-003） |
| [r06-stm32-f7-porting-004.md](./r06-stm32-f7-porting-004.md) | 移植/验证 | stm32-f7 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——PLIC 与 CLIC 中断控制器（STM32L4/L4+ → STM32F7 · R06-004） |
| [r06-stm32-g0-pinout-001.md](./r06-stm32-g0-pinout-001.md) | 引脚映射 | stm32-g0 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32G0 引脚映射速查表：外部 32.768 kHz 晶振（STM32G030F6P6 · R06-001） |
| [r06-stm32-g0-pinout-002.md](./r06-stm32-g0-pinout-002.md) | 引脚映射 | stm32-g0 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32G0 引脚映射速查表：看门狗与 Bootloader 交接（STM32G071RBT6 · R06-002） |
| [r06-stm32-g0-pinout-003.md](./r06-stm32-g0-pinout-003.md) | 引脚映射 | stm32-g0 | 调度与实时性：优先级天花板协议 | STM32G0 引脚映射速查表：优先级天花板协议（STM32G0B1RET6 · R06-003） |
| [r06-stm32-g0-pinout-004.md](./r06-stm32-g0-pinout-004.md) | 引脚映射 | stm32-g0 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32G0 引脚映射速查表：RTOS 中断安全 API 规则（Nucleo-G071RB · R06-004） |
| [r06-stm32-g0-pinout-005.md](./r06-stm32-g0-pinout-005.md) | 引脚映射 | stm32-g0 | 中断优先级与响应：NVIC 2 bit 优先级与抢占 | STM32G0 引脚映射速查表：NVIC 2 bit 优先级与抢占（STM32G031K8T6 · R06-005） |
| [r06-stm32-g0-pinout-006.md](./r06-stm32-g0-pinout-006.md) | 引脚映射 | stm32-g0 | 时钟树与定时源：PLL 倍频与分频配置 | STM32G0 引脚映射速查表：PLL 倍频与分频配置（STM32G030F6P6 · R06-006） |
| [r06-stm32-g0-pinout-007.md](./r06-stm32-g0-pinout-007.md) | 引脚映射 | stm32-g0 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | STM32G0 引脚映射速查表：任务看门狗 TWDT 与喂狗（STM32G071RBT6 · R06-007） |
| [r06-stm32-g0-pinout-008.md](./r06-stm32-g0-pinout-008.md) | 引脚映射 | stm32-g0 | 调度与实时性：最早截止优先 EDF | STM32G0 引脚映射速查表：最早截止优先 EDF（STM32G0B1RET6 · R06-008） |
| [r06-stm32-g0-periph-001.md](./r06-stm32-g0-periph-001.md) | 外设/寄存器 | stm32-g0 | RTOS 内核与并发：空闲任务与空闲钩子 | STM32G0 外设/寄存器速查表：空闲任务与空闲钩子（STM32G071RBT6 · R06-001） |
| [r06-stm32-g0-periph-002.md](./r06-stm32-g0-periph-002.md) | 外设/寄存器 | stm32-g0 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32G0 外设/寄存器速查表：软件中断与 PendSV/SVC（STM32G0B1RET6 · R06-002） |
| [r06-stm32-g0-periph-003.md](./r06-stm32-g0-periph-003.md) | 外设/寄存器 | stm32-g0 | 时钟树与定时源：多时钟域与外设门控（按型号） | STM32G0 外设/寄存器速查表：多时钟域与外设门控（按型号）（Nucleo-G071RB · R06-003） |
| [r06-stm32-g0-periph-004.md](./r06-stm32-g0-periph-004.md) | 外设/寄存器 | stm32-g0 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32G0 外设/寄存器速查表：看门狗状态查询与复位原因（STM32G031K8T6 · R06-004） |
| [r06-stm32-g0-periph-005.md](./r06-stm32-g0-periph-005.md) | 外设/寄存器 | stm32-g0 | 调度与实时性：任务优先级与中断屏蔽 | STM32G0 外设/寄存器速查表：任务优先级与中断屏蔽（STM32G030F6P6 · R06-005） |
| [r06-stm32-g0-periph-006.md](./r06-stm32-g0-periph-006.md) | 外设/寄存器 | stm32-g0 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | STM32G0 外设/寄存器速查表：FreeRTOS 队列与信号量对照（STM32G071RBT6 · R06-006） |
| [r06-stm32-g0-periph-007.md](./r06-stm32-g0-periph-007.md) | 外设/寄存器 | stm32-g0 | 中断优先级与响应：中断优先级反转与屏蔽 | STM32G0 外设/寄存器速查表：中断优先级反转与屏蔽（STM32G0B1RET6 · R06-007） |
| [r06-stm32-g0-periph-008.md](./r06-stm32-g0-periph-008.md) | 外设/寄存器 | stm32-g0 | 时钟树与定时源：RTC 日历与闹钟唤醒 | STM32G0 外设/寄存器速查表：RTC 日历与闹钟唤醒（Nucleo-G071RB · R06-008） |
| [r06-stm32-g0-wiring-001.md](./r06-stm32-g0-wiring-001.md) | 模块接线 | stm32-g0 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32G0 模块接线速查表：外部 32.768 kHz 晶振（STM32G0B1RET6 · R06-001） |
| [r06-stm32-g0-wiring-002.md](./r06-stm32-g0-wiring-002.md) | 模块接线 | stm32-g0 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32G0 模块接线速查表：看门狗与 Bootloader 交接（Nucleo-G071RB · R06-002） |
| [r06-stm32-g0-wiring-003.md](./r06-stm32-g0-wiring-003.md) | 模块接线 | stm32-g0 | 调度与实时性：优先级天花板协议 | STM32G0 模块接线速查表：优先级天花板协议（STM32G031K8T6 · R06-003） |
| [r06-stm32-g0-wiring-004.md](./r06-stm32-g0-wiring-004.md) | 模块接线 | stm32-g0 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32G0 模块接线速查表：RTOS 中断安全 API 规则（STM32G030F6P6 · R06-004） |
| [r06-stm32-g0-wiring-005.md](./r06-stm32-g0-wiring-005.md) | 模块接线 | stm32-g0 | 中断优先级与响应：NVIC 2 bit 优先级与抢占 | STM32G0 模块接线速查表：NVIC 2 bit 优先级与抢占（STM32G071RBT6 · R06-005） |
| [r06-stm32-g0-toolchain-001.md](./r06-stm32-g0-toolchain-001.md) | 工具链命令 | stm32-g0 | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | STM32G0 工具链命令速查表：FreeRTOS 消息缓冲与 IPC 对照（Nucleo-G071RB · R06-001） |
| [r06-stm32-g0-toolchain-002.md](./r06-stm32-g0-toolchain-002.md) | 工具链命令 | stm32-g0 | 中断优先级与响应：HardFault 与故障异常定位 | STM32G0 工具链命令速查表：HardFault 与故障异常定位（STM32G031K8T6 · R06-002） |
| [r06-stm32-g0-toolchain-003.md](./r06-stm32-g0-toolchain-003.md) | 工具链命令 | stm32-g0 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32G0 工具链命令速查表：外部 32.768 kHz 晶振（STM32G030F6P6 · R06-003） |
| [r06-stm32-g0-toolchain-004.md](./r06-stm32-g0-toolchain-004.md) | 工具链命令 | stm32-g0 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32G0 工具链命令速查表：看门狗与 Bootloader 交接（STM32G071RBT6 · R06-004） |
| [r06-stm32-g0-toolchain-005.md](./r06-stm32-g0-toolchain-005.md) | 工具链命令 | stm32-g0 | 调度与实时性：优先级天花板协议 | STM32G0 工具链命令速查表：优先级天花板协议（STM32G0B1RET6 · R06-005） |
| [r06-stm32-g0-toolchain-006.md](./r06-stm32-g0-toolchain-006.md) | 工具链命令 | stm32-g0 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32G0 工具链命令速查表：RTOS 中断安全 API 规则（Nucleo-G071RB · R06-006） |
| [r06-stm32-g0-error-001.md](./r06-stm32-g0-error-001.md) | 错误码 | stm32-g0 | RTOS 内核与并发：单核任务优先级与抢占配置 | STM32G0 错误码速查表：单核任务优先级与抢占配置（STM32G031K8T6 · R06-001） |
| [r06-stm32-g0-error-002.md](./r06-stm32-g0-error-002.md) | 错误码 | stm32-g0 | 中断优先级与响应：GIC 中断分发与亲和 | STM32G0 错误码速查表：GIC 中断分发与亲和（STM32G030F6P6 · R06-002） |
| [r06-stm32-g0-error-003.md](./r06-stm32-g0-error-003.md) | 错误码 | stm32-g0 | 时钟树与定时源：时钟档位与 Stop/Standby 功耗权衡 | STM32G0 错误码速查表：时钟档位与 Stop/Standby 功耗权衡（STM32G071RBT6 · R06-003） |
| [r06-stm32-g0-error-004.md](./r06-stm32-g0-error-004.md) | 错误码 | stm32-g0 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | STM32G0 错误码速查表：8051 WDT_CONTR 喂狗（STM32G0B1RET6 · R06-004） |
| [r06-stm32-g0-error-005.md](./r06-stm32-g0-error-005.md) | 错误码 | stm32-g0 | 调度与实时性：中断优先级与负载分配 | STM32G0 错误码速查表：中断优先级与负载分配（Nucleo-G071RB · R06-005） |
| [r06-stm32-g0-api-001.md](./r06-stm32-g0-api-001.md) | API 对照 | stm32-g0 | 时钟树与定时源：内部 RC 时钟校准 | STM32G0 API 对照速查表：内部 RC 时钟校准（STM32G030F6P6 · R06-001） |
| [r06-stm32-g0-api-002.md](./r06-stm32-g0-api-002.md) | API 对照 | stm32-g0 | 看门狗与复位安全：看门狗复位后的状态恢复 | STM32G0 API 对照速查表：看门狗复位后的状态恢复（STM32G071RBT6 · R06-002） |
| [r06-stm32-g0-api-003.md](./r06-stm32-g0-api-003.md) | API 对照 | stm32-g0 | 调度与实时性：调度追踪与运行统计 | STM32G0 API 对照速查表：调度追踪与运行统计（STM32G0B1RET6 · R06-003） |
| [r06-stm32-g0-api-004.md](./r06-stm32-g0-api-004.md) | API 对照 | stm32-g0 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | STM32G0 API 对照速查表：FreeRTOS 任务创建与优先级（Nucleo-G071RB · R06-004） |
| [r06-stm32-g0-api-005.md](./r06-stm32-g0-api-005.md) | API 对照 | stm32-g0 | 中断优先级与响应：抢占优先级与子优先级 | STM32G0 API 对照速查表：抢占优先级与子优先级（STM32G031K8T6 · R06-005） |
| [r06-stm32-g0-porting-001.md](./r06-stm32-g0-porting-001.md) | 移植/验证 | stm32-g0 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STM32G0 移植/验证速查表：从 STM32L1 迁到 STM32G0——独立看门狗 IWDG 超时计算（STM32L1 → STM32G0 · R06-001） |
| [r06-stm32-g0-porting-002.md](./r06-stm32-g0-porting-002.md) | 移植/验证 | stm32-g0 | 调度与实时性：优先级调度与就绪队列 | STM32G0 移植/验证速查表：从 STM32F1 迁到 STM32G0——优先级调度与就绪队列（STM32F1 → STM32G0 · R06-002） |
| [r06-stm32-g0-porting-003.md](./r06-stm32-g0-porting-003.md) | 移植/验证 | stm32-g0 | RTOS 内核与并发：任务栈大小与高水位线 | STM32G0 移植/验证速查表：从 STM32F3 迁到 STM32G0——任务栈大小与高水位线（STM32F3 → STM32G0 · R06-003） |
| [r06-stm32-g4-pinout-001.md](./r06-stm32-g4-pinout-001.md) | 引脚映射 | stm32-g4 | 看门狗与复位安全：运行时看门狗任务托管 | STM32G4 引脚映射速查表：运行时看门狗任务托管（STM32G431CBU6 · R06-001） |
| [r06-stm32-g4-pinout-002.md](./r06-stm32-g4-pinout-002.md) | 引脚映射 | stm32-g4 | 调度与实时性：截止时间调度与可调度性分析 | STM32G4 引脚映射速查表：截止时间调度与可调度性分析（STM32G474RET6 · R06-002） |
| [r06-stm32-g4-pinout-003.md](./r06-stm32-g4-pinout-003.md) | 引脚映射 | stm32-g4 | RTOS 内核与并发：ISR 到任务的延迟处理 | STM32G4 引脚映射速查表：ISR 到任务的延迟处理（STM32G474QET6 · R06-003） |
| [r06-stm32-g4-pinout-004.md](./r06-stm32-g4-pinout-004.md) | 引脚映射 | stm32-g4 | 中断优先级与响应：看门狗与唤醒中断 | STM32G4 引脚映射速查表：看门狗与唤醒中断（Nucleo-G474RE · R06-004） |
| [r06-stm32-g4-pinout-005.md](./r06-stm32-g4-pinout-005.md) | 引脚映射 | stm32-g4 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | STM32G4 引脚映射速查表：时钟精度与 RTOS tick 漂移（STM32G431RBT6 · R06-005） |
| [r06-stm32-g4-pinout-006.md](./r06-stm32-g4-pinout-006.md) | 引脚映射 | stm32-g4 | 看门狗与复位安全：nRF WDT 重载与配置 | STM32G4 引脚映射速查表：nRF WDT 重载与配置（STM32G431CBU6 · R06-006） |
| [r06-stm32-g4-pinout-007.md](./r06-stm32-g4-pinout-007.md) | 引脚映射 | stm32-g4 | 调度与实时性：FreeRTOS 抢占与 Tickless 配置 | STM32G4 引脚映射速查表：FreeRTOS 抢占与 Tickless 配置（STM32G474RET6 · R06-007） |
| [r06-stm32-g4-pinout-008.md](./r06-stm32-g4-pinout-008.md) | 引脚映射 | stm32-g4 | RTOS 内核与并发：RTOS 钩子与断言配置 | STM32G4 引脚映射速查表：RTOS 钩子与断言配置（STM32G474QET6 · R06-008） |
| [r06-stm32-g4-pinout-009.md](./r06-stm32-g4-pinout-009.md) | 引脚映射 | stm32-g4 | 中断优先级与响应：DMA 完成中断与半传输 | STM32G4 引脚映射速查表：DMA 完成中断与半传输（Nucleo-G474RE · R06-009） |
| [r06-stm32-g4-pinout-010.md](./r06-stm32-g4-pinout-010.md) | 引脚映射 | stm32-g4 | 时钟树与定时源：定时器时钟与 PWM 频率 | STM32G4 引脚映射速查表：定时器时钟与 PWM 频率（STM32G431RBT6 · R06-010） |
| [r06-stm32-g4-periph-001.md](./r06-stm32-g4-periph-001.md) | 外设/寄存器 | stm32-g4 | 中断优先级与响应：定时器更新与比较中断 | STM32G4 外设/寄存器速查表：定时器更新与比较中断（STM32G474RET6 · R06-001） |
| [r06-stm32-g4-periph-002.md](./r06-stm32-g4-periph-002.md) | 外设/寄存器 | stm32-g4 | 时钟树与定时源：看门狗时钟 LSI 偏差 | STM32G4 外设/寄存器速查表：看门狗时钟 LSI 偏差（STM32G474QET6 · R06-002） |
| [r06-stm32-g4-periph-003.md](./r06-stm32-g4-periph-003.md) | 外设/寄存器 | stm32-g4 | 看门狗与复位安全：看门狗超时与 LSI 公差 | STM32G4 外设/寄存器速查表：看门狗超时与 LSI 公差（Nucleo-G474RE · R06-003） |
| [r06-stm32-g4-periph-004.md](./r06-stm32-g4-periph-004.md) | 外设/寄存器 | stm32-g4 | 调度与实时性：看门狗与调度健康监控 | STM32G4 外设/寄存器速查表：看门狗与调度健康监控（STM32G431RBT6 · R06-004） |
| [r06-stm32-g4-periph-005.md](./r06-stm32-g4-periph-005.md) | 外设/寄存器 | stm32-g4 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | STM32G4 外设/寄存器速查表：Tickless Idle 低功耗节拍（STM32G431CBU6 · R06-005） |
| [r06-stm32-g4-periph-006.md](./r06-stm32-g4-periph-006.md) | 外设/寄存器 | stm32-g4 | 中断优先级与响应：中断亲和性与多核分发 | STM32G4 外设/寄存器速查表：中断亲和性与多核分发（STM32G474RET6 · R06-006） |
| [r06-stm32-g4-periph-007.md](./r06-stm32-g4-periph-007.md) | 外设/寄存器 | stm32-g4 | 时钟树与定时源：时钟门控与外设使能 | STM32G4 外设/寄存器速查表：时钟门控与外设使能（STM32G474QET6 · R06-007） |
| [r06-stm32-g4-periph-008.md](./r06-stm32-g4-periph-008.md) | 外设/寄存器 | stm32-g4 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | STM32G4 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（Nucleo-G474RE · R06-008） |
| [r06-stm32-g4-periph-009.md](./r06-stm32-g4-periph-009.md) | 外设/寄存器 | stm32-g4 | 调度与实时性：优先级与周期实验方法 | STM32G4 外设/寄存器速查表：优先级与周期实验方法（STM32G431RBT6 · R06-009） |
| [r06-stm32-g4-periph-010.md](./r06-stm32-g4-periph-010.md) | 外设/寄存器 | stm32-g4 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32G4 外设/寄存器速查表：前后台状态机与静态任务模型对照（STM32G431CBU6 · R06-010） |
| [r06-stm32-g4-wiring-001.md](./r06-stm32-g4-wiring-001.md) | 模块接线 | stm32-g4 | 中断优先级与响应：RTOS 中断优先级上限 | STM32G4 模块接线速查表：RTOS 中断优先级上限（STM32G474QET6 · R06-001） |
| [r06-stm32-g4-wiring-002.md](./r06-stm32-g4-wiring-002.md) | 模块接线 | stm32-g4 | 时钟树与定时源：低功耗模式时钟切换 | STM32G4 模块接线速查表：低功耗模式时钟切换（Nucleo-G474RE · R06-002） |
| [r06-stm32-g4-wiring-003.md](./r06-stm32-g4-wiring-003.md) | 模块接线 | stm32-g4 | 看门狗与复位安全：运行时看门狗任务托管 | STM32G4 模块接线速查表：运行时看门狗任务托管（STM32G431RBT6 · R06-003） |
| [r06-stm32-g4-wiring-004.md](./r06-stm32-g4-wiring-004.md) | 模块接线 | stm32-g4 | 调度与实时性：截止时间调度与可调度性分析 | STM32G4 模块接线速查表：截止时间调度与可调度性分析（STM32G431CBU6 · R06-004） |
| [r06-stm32-g4-wiring-005.md](./r06-stm32-g4-wiring-005.md) | 模块接线 | stm32-g4 | RTOS 内核与并发：ISR 到任务的延迟处理 | STM32G4 模块接线速查表：ISR 到任务的延迟处理（STM32G474RET6 · R06-005） |
| [r06-stm32-g4-wiring-006.md](./r06-stm32-g4-wiring-006.md) | 模块接线 | stm32-g4 | 中断优先级与响应：看门狗与唤醒中断 | STM32G4 模块接线速查表：看门狗与唤醒中断（STM32G474QET6 · R06-006） |
| [r06-stm32-g4-toolchain-001.md](./r06-stm32-g4-toolchain-001.md) | 工具链命令 | stm32-g4 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | STM32G4 工具链命令速查表：窗口看门狗 WWDG 窗口（Nucleo-G474RE · R06-001） |
| [r06-stm32-g4-toolchain-002.md](./r06-stm32-g4-toolchain-002.md) | 工具链命令 | stm32-g4 | 调度与实时性：速率单调调度 RMS | STM32G4 工具链命令速查表：速率单调调度 RMS（STM32G431RBT6 · R06-002） |
| [r06-stm32-g4-toolchain-003.md](./r06-stm32-g4-toolchain-003.md) | 工具链命令 | stm32-g4 | RTOS 内核与并发：队列长度与阻塞超时 | STM32G4 工具链命令速查表：队列长度与阻塞超时（STM32G431CBU6 · R06-003） |
| [r06-stm32-g4-toolchain-004.md](./r06-stm32-g4-toolchain-004.md) | 工具链命令 | stm32-g4 | 中断优先级与响应：PRIMASK 与临界区保护 | STM32G4 工具链命令速查表：PRIMASK 与临界区保护（STM32G474RET6 · R06-004） |
| [r06-stm32-g4-toolchain-005.md](./r06-stm32-g4-toolchain-005.md) | 工具链命令 | stm32-g4 | 时钟树与定时源：MSI 多速内部时钟 | STM32G4 工具链命令速查表：MSI 多速内部时钟（STM32G474QET6 · R06-005） |
| [r06-stm32-g4-toolchain-006.md](./r06-stm32-g4-toolchain-006.md) | 工具链命令 | stm32-g4 | 看门狗与复位安全：早期唤醒中断 EWI | STM32G4 工具链命令速查表：早期唤醒中断 EWI（Nucleo-G474RE · R06-006） |
| [r06-stm32-g4-toolchain-007.md](./r06-stm32-g4-toolchain-007.md) | 工具链命令 | stm32-g4 | 调度与实时性：任务周期与截止时间 | STM32G4 工具链命令速查表：任务周期与截止时间（STM32G431RBT6 · R06-007） |
| [r06-stm32-g4-error-001.md](./r06-stm32-g4-error-001.md) | 错误码 | stm32-g4 | 中断优先级与响应：按键中断与任务通知 | STM32G4 错误码速查表：按键中断与任务通知（STM32G431RBT6 · R06-001） |
| [r06-stm32-g4-error-002.md](./r06-stm32-g4-error-002.md) | 错误码 | stm32-g4 | 时钟树与定时源：时钟故障与复位标志 | STM32G4 错误码速查表：时钟故障与复位标志（STM32G431CBU6 · R06-002） |
| [r06-stm32-g4-error-003.md](./r06-stm32-g4-error-003.md) | 错误码 | stm32-g4 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STM32G4 错误码速查表：独立看门狗 IWDG 超时计算（STM32G474RET6 · R06-003） |
| [r06-stm32-g4-error-004.md](./r06-stm32-g4-error-004.md) | 错误码 | stm32-g4 | 调度与实时性：优先级调度与就绪队列 | STM32G4 错误码速查表：优先级调度与就绪队列（STM32G474QET6 · R06-004） |
| [r06-stm32-g4-error-005.md](./r06-stm32-g4-error-005.md) | 错误码 | stm32-g4 | RTOS 内核与并发：任务栈大小与高水位线 | STM32G4 错误码速查表：任务栈大小与高水位线（Nucleo-G474RE · R06-005） |
| [r06-stm32-g4-error-006.md](./r06-stm32-g4-error-006.md) | 错误码 | stm32-g4 | 中断优先级与响应：中断嵌套与 BASEPRI 屏蔽 | STM32G4 错误码速查表：中断嵌套与 BASEPRI 屏蔽（STM32G431RBT6 · R06-006） |
| [r06-stm32-g4-error-007.md](./r06-stm32-g4-error-007.md) | 错误码 | stm32-g4 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | STM32G4 错误码速查表：RTC 时钟源 LSE 与 LSI 校准（STM32G431CBU6 · R06-007） |
| [r06-stm32-g4-api-001.md](./r06-stm32-g4-api-001.md) | API 对照 | stm32-g4 | 看门狗与复位安全：看门狗复位标志与原因 | STM32G4 API 对照速查表：看门狗复位标志与原因（STM32G431CBU6 · R06-001） |
| [r06-stm32-g4-api-002.md](./r06-stm32-g4-api-002.md) | API 对照 | stm32-g4 | 调度与实时性：CPU 负载与空闲任务统计 | STM32G4 API 对照速查表：CPU 负载与空闲任务统计（STM32G474RET6 · R06-002） |
| [r06-stm32-g4-api-003.md](./r06-stm32-g4-api-003.md) | API 对照 | stm32-g4 | RTOS 内核与并发：事件组与多任务同步 | STM32G4 API 对照速查表：事件组与多任务同步（STM32G474QET6 · R06-003） |
| [r06-stm32-g4-api-004.md](./r06-stm32-g4-api-004.md) | API 对照 | stm32-g4 | 中断优先级与响应：定时器更新与比较中断 | STM32G4 API 对照速查表：定时器更新与比较中断（Nucleo-G474RE · R06-004） |
| [r06-stm32-g4-api-005.md](./r06-stm32-g4-api-005.md) | API 对照 | stm32-g4 | 时钟树与定时源：看门狗时钟 LSI 偏差 | STM32G4 API 对照速查表：看门狗时钟 LSI 偏差（STM32G431RBT6 · R06-005） |
| [r06-stm32-g4-api-006.md](./r06-stm32-g4-api-006.md) | API 对照 | stm32-g4 | 看门狗与复位安全：看门狗超时与 LSI 公差 | STM32G4 API 对照速查表：看门狗超时与 LSI 公差（STM32G431CBU6 · R06-006） |
| [r06-stm32-g4-porting-001.md](./r06-stm32-g4-porting-001.md) | 移植/验证 | stm32-g4 | 时钟树与定时源：SysTick 时钟源与重载值 | STM32G4 移植/验证速查表：从 STM32H5 迁到 STM32G4——SysTick 时钟源与重载值（STM32H5 → STM32G4 · R06-001） |
| [r06-stm32-g4-porting-002.md](./r06-stm32-g4-porting-002.md) | 移植/验证 | stm32-g4 | 看门狗与复位安全：RTC 看门狗与深睡 | STM32G4 移植/验证速查表：从 STM32F4 迁到 STM32G4——RTC 看门狗与深睡（STM32F4 → STM32G4 · R06-002） |
| [r06-stm32-g4-porting-003.md](./r06-stm32-g4-porting-003.md) | 移植/验证 | stm32-g4 | 调度与实时性：上下文切换时间测量 | STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——上下文切换时间测量（STM32MP1 → STM32G4 · R06-003） |
| [r06-stm32-g4-porting-004.md](./r06-stm32-g4-porting-004.md) | 移植/验证 | stm32-g4 | RTOS 内核与并发：递归互斥量与临界区 | STM32G4 移植/验证速查表：从 STM32F1 迁到 STM32G4——递归互斥量与临界区（STM32F1 → STM32G4 · R06-004） |
| [r06-stm32-h5-pinout-001.md](./r06-stm32-h5-pinout-001.md) | 引脚映射 | stm32-h5 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | STM32H5 引脚映射速查表：FreeRTOS 任务创建与优先级（STM32H563ZIT6 · R06-001） |
| [r06-stm32-h5-pinout-002.md](./r06-stm32-h5-pinout-002.md) | 引脚映射 | stm32-h5 | 中断优先级与响应：抢占优先级与子优先级 | STM32H5 引脚映射速查表：抢占优先级与子优先级（STM32H503CBT6 · R06-002） |
| [r06-stm32-h5-pinout-003.md](./r06-stm32-h5-pinout-003.md) | 引脚映射 | stm32-h5 | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | STM32H5 引脚映射速查表：AHB 与 APB 分频及定时器时钟（STM32H562RGT6 · R06-003） |
| [r06-stm32-h5-pinout-004.md](./r06-stm32-h5-pinout-004.md) | 引脚映射 | stm32-h5 | 看门狗与复位安全：中断看门狗 IWDT | STM32H5 引脚映射速查表：中断看门狗 IWDT（Nucleo-H563ZI · R06-004） |
| [r06-stm32-h5-pinout-005.md](./r06-stm32-h5-pinout-005.md) | 引脚映射 | stm32-h5 | 调度与实时性：优先级反转与继承 | STM32H5 引脚映射速查表：优先级反转与继承（STM32H533RET6 · R06-005） |
| [r06-stm32-h5-pinout-006.md](./r06-stm32-h5-pinout-006.md) | 引脚映射 | stm32-h5 | RTOS 内核与并发：互斥量与优先级继承 | STM32H5 引脚映射速查表：互斥量与优先级继承（STM32H563ZIT6 · R06-006） |
| [r06-stm32-h5-pinout-007.md](./r06-stm32-h5-pinout-007.md) | 引脚映射 | stm32-h5 | 中断优先级与响应：EXTI 线映射与触发沿 | STM32H5 引脚映射速查表：EXTI 线映射与触发沿（STM32H503CBT6 · R06-007） |
| [r06-stm32-h5-periph-001.md](./r06-stm32-h5-periph-001.md) | 外设/寄存器 | stm32-h5 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32H5 外设/寄存器速查表：外部 32.768 kHz 晶振（STM32H503CBT6 · R06-001） |
| [r06-stm32-h5-periph-002.md](./r06-stm32-h5-periph-002.md) | 外设/寄存器 | stm32-h5 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32H5 外设/寄存器速查表：看门狗与 Bootloader 交接（STM32H562RGT6 · R06-002） |
| [r06-stm32-h5-periph-003.md](./r06-stm32-h5-periph-003.md) | 外设/寄存器 | stm32-h5 | 调度与实时性：优先级天花板协议 | STM32H5 外设/寄存器速查表：优先级天花板协议（Nucleo-H563ZI · R06-003） |
| [r06-stm32-h5-periph-004.md](./r06-stm32-h5-periph-004.md) | 外设/寄存器 | stm32-h5 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32H5 外设/寄存器速查表：RTOS 中断安全 API 规则（STM32H533RET6 · R06-004） |
| [r06-stm32-h5-periph-005.md](./r06-stm32-h5-periph-005.md) | 外设/寄存器 | stm32-h5 | 中断优先级与响应：NVIC 优先级分组与抢占 | STM32H5 外设/寄存器速查表：NVIC 优先级分组与抢占（STM32H563ZIT6 · R06-005） |
| [r06-stm32-h5-periph-006.md](./r06-stm32-h5-periph-006.md) | 外设/寄存器 | stm32-h5 | 时钟树与定时源：PLL 倍频与分频配置 | STM32H5 外设/寄存器速查表：PLL 倍频与分频配置（STM32H503CBT6 · R06-006） |
| [r06-stm32-h5-periph-007.md](./r06-stm32-h5-periph-007.md) | 外设/寄存器 | stm32-h5 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | STM32H5 外设/寄存器速查表：任务看门狗 TWDT 与喂狗（STM32H562RGT6 · R06-007） |
| [r06-stm32-h5-wiring-001.md](./r06-stm32-h5-wiring-001.md) | 模块接线 | stm32-h5 | 中断优先级与响应：HardFault 与故障异常定位 | STM32H5 模块接线速查表：HardFault 与故障异常定位（STM32H562RGT6 · R06-001） |
| [r06-stm32-h5-wiring-002.md](./r06-stm32-h5-wiring-002.md) | 模块接线 | stm32-h5 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32H5 模块接线速查表：外部 32.768 kHz 晶振（Nucleo-H563ZI · R06-002） |
| [r06-stm32-h5-wiring-003.md](./r06-stm32-h5-wiring-003.md) | 模块接线 | stm32-h5 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32H5 模块接线速查表：看门狗与 Bootloader 交接（STM32H533RET6 · R06-003） |
| [r06-stm32-h5-wiring-004.md](./r06-stm32-h5-wiring-004.md) | 模块接线 | stm32-h5 | 调度与实时性：优先级天花板协议 | STM32H5 模块接线速查表：优先级天花板协议（STM32H563ZIT6 · R06-004） |
| [r06-stm32-h5-toolchain-001.md](./r06-stm32-h5-toolchain-001.md) | 工具链命令 | stm32-h5 | 调度与实时性：事件驱动任务拆分 | STM32H5 工具链命令速查表：事件驱动任务拆分（Nucleo-H563ZI · R06-001） |
| [r06-stm32-h5-toolchain-002.md](./r06-stm32-h5-toolchain-002.md) | 工具链命令 | stm32-h5 | RTOS 内核与并发：空闲任务与空闲钩子 | STM32H5 工具链命令速查表：空闲任务与空闲钩子（STM32H533RET6 · R06-002） |
| [r06-stm32-h5-toolchain-003.md](./r06-stm32-h5-toolchain-003.md) | 工具链命令 | stm32-h5 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32H5 工具链命令速查表：软件中断与 PendSV/SVC（STM32H563ZIT6 · R06-003） |
| [r06-stm32-h5-toolchain-004.md](./r06-stm32-h5-toolchain-004.md) | 工具链命令 | stm32-h5 | 时钟树与定时源：多时钟域与外设门控（按型号） | STM32H5 工具链命令速查表：多时钟域与外设门控（按型号）（STM32H503CBT6 · R06-004） |
| [r06-stm32-h5-toolchain-005.md](./r06-stm32-h5-toolchain-005.md) | 工具链命令 | stm32-h5 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32H5 工具链命令速查表：看门狗状态查询与复位原因（STM32H562RGT6 · R06-005） |
| [r06-stm32-h5-error-001.md](./r06-stm32-h5-error-001.md) | 错误码 | stm32-h5 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | STM32H5 错误码速查表：PLIC 与 CLIC 中断控制器（STM32H533RET6 · R06-001） |
| [r06-stm32-h5-error-002.md](./r06-stm32-h5-error-002.md) | 错误码 | stm32-h5 | 时钟树与定时源：SysTick/TIM 时基与 RTC 对照 | STM32H5 错误码速查表：SysTick/TIM 时基与 RTC 对照（STM32H563ZIT6 · R06-002） |
| [r06-stm32-h5-error-003.md](./r06-stm32-h5-error-003.md) | 错误码 | stm32-h5 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | STM32H5 错误码速查表：MSP430 WDT_A 间隔模式（STM32H503CBT6 · R06-003） |
| [r06-stm32-h5-error-004.md](./r06-stm32-h5-error-004.md) | 错误码 | stm32-h5 | 调度与实时性：任务周期抖动测量方法 | STM32H5 错误码速查表：任务周期抖动测量方法（STM32H562RGT6 · R06-004） |
| [r06-stm32-h5-api-001.md](./r06-stm32-h5-api-001.md) | API 对照 | stm32-h5 | RTOS 内核与并发：事件组与多任务同步 | STM32H5 API 对照速查表：事件组与多任务同步（STM32H563ZIT6 · R06-001） |
| [r06-stm32-h5-api-002.md](./r06-stm32-h5-api-002.md) | API 对照 | stm32-h5 | 中断优先级与响应：定时器更新与比较中断 | STM32H5 API 对照速查表：定时器更新与比较中断（STM32H503CBT6 · R06-002） |
| [r06-stm32-h5-api-003.md](./r06-stm32-h5-api-003.md) | API 对照 | stm32-h5 | 时钟树与定时源：看门狗时钟 LSI 偏差 | STM32H5 API 对照速查表：看门狗时钟 LSI 偏差（STM32H562RGT6 · R06-003） |
| [r06-stm32-h5-api-004.md](./r06-stm32-h5-api-004.md) | API 对照 | stm32-h5 | 看门狗与复位安全：看门狗超时与 LSI 公差 | STM32H5 API 对照速查表：看门狗超时与 LSI 公差（Nucleo-H563ZI · R06-004） |
| [r06-stm32-h5-api-005.md](./r06-stm32-h5-api-005.md) | API 对照 | stm32-h5 | 调度与实时性：看门狗与调度健康监控 | STM32H5 API 对照速查表：看门狗与调度健康监控（STM32H533RET6 · R06-005） |
| [r06-stm32-h5-porting-001.md](./r06-stm32-h5-porting-001.md) | 移植/验证 | stm32-h5 | 调度与实时性：抖动测量与周期抖动 | STM32H5 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32H5——抖动测量与周期抖动（STM32L4/L4+ → STM32H5 · R06-001） |
| [r06-stm32-h5-porting-002.md](./r06-stm32-h5-porting-002.md) | 移植/验证 | stm32-h5 | RTOS 内核与并发：流缓冲区与消息缓冲区 | STM32H5 移植/验证速查表：从 STM32L1 迁到 STM32H5——流缓冲区与消息缓冲区（STM32L1 → STM32H5 · R06-002） |
| [r06-stm32-h5-porting-003.md](./r06-stm32-h5-porting-003.md) | 移植/验证 | stm32-h5 | 中断优先级与响应：ISR 最小化与延迟处理 | STM32H5 移植/验证速查表：从 STM32WB 迁到 STM32H5——ISR 最小化与延迟处理（STM32WB → STM32H5 · R06-003） |
| [r06-stm32-h7-pinout-001.md](./r06-stm32-h7-pinout-001.md) | 引脚映射 | stm32-h7 | 时钟树与定时源：内部 RC 时钟校准 | STM32H7 引脚映射速查表：内部 RC 时钟校准（STM32H743ZIT6 · R06-001） |
| [r06-stm32-h7-pinout-002.md](./r06-stm32-h7-pinout-002.md) | 引脚映射 | stm32-h7 | 看门狗与复位安全：看门狗复位后的状态恢复 | STM32H7 引脚映射速查表：看门狗复位后的状态恢复（STM32H750VBT6 · R06-002） |
| [r06-stm32-h7-pinout-003.md](./r06-stm32-h7-pinout-003.md) | 引脚映射 | stm32-h7 | 调度与实时性：调度追踪与运行统计 | STM32H7 引脚映射速查表：调度追踪与运行统计（STM32H723ZGT6 · R06-003） |
| [r06-stm32-h7-pinout-004.md](./r06-stm32-h7-pinout-004.md) | 引脚映射 | stm32-h7 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | STM32H7 引脚映射速查表：FreeRTOS 任务创建与优先级（Nucleo-H743ZI2 · R06-004） |
| [r06-stm32-h7-pinout-005.md](./r06-stm32-h7-pinout-005.md) | 引脚映射 | stm32-h7 | 中断优先级与响应：抢占优先级与子优先级 | STM32H7 引脚映射速查表：抢占优先级与子优先级（STM32H745ZIT6（双核） · R06-005） |
| [r06-stm32-h7-pinout-006.md](./r06-stm32-h7-pinout-006.md) | 引脚映射 | stm32-h7 | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | STM32H7 引脚映射速查表：AHB 与 APB 分频及定时器时钟（STM32H743ZIT6 · R06-006） |
| [r06-stm32-h7-pinout-007.md](./r06-stm32-h7-pinout-007.md) | 引脚映射 | stm32-h7 | 看门狗与复位安全：中断看门狗 IWDT | STM32H7 引脚映射速查表：中断看门狗 IWDT（STM32H750VBT6 · R06-007） |
| [r06-stm32-h7-pinout-008.md](./r06-stm32-h7-pinout-008.md) | 引脚映射 | stm32-h7 | 调度与实时性：优先级反转与继承 | STM32H7 引脚映射速查表：优先级反转与继承（STM32H723ZGT6 · R06-008） |
| [r06-stm32-h7-pinout-009.md](./r06-stm32-h7-pinout-009.md) | 引脚映射 | stm32-h7 | RTOS 内核与并发：互斥量与优先级继承 | STM32H7 引脚映射速查表：互斥量与优先级继承（Nucleo-H743ZI2 · R06-009） |
| [r06-stm32-h7-pinout-010.md](./r06-stm32-h7-pinout-010.md) | 引脚映射 | stm32-h7 | 中断优先级与响应：EXTI 线映射与触发沿 | STM32H7 引脚映射速查表：EXTI 线映射与触发沿（STM32H745ZIT6（双核） · R06-010） |
| [r06-stm32-h7-pinout-011.md](./r06-stm32-h7-pinout-011.md) | 引脚映射 | stm32-h7 | 时钟树与定时源：MCO 时钟输出与测量 | STM32H7 引脚映射速查表：MCO 时钟输出与测量（STM32H743ZIT6 · R06-011） |
| [r06-stm32-h7-periph-001.md](./r06-stm32-h7-periph-001.md) | 外设/寄存器 | stm32-h7 | RTOS 内核与并发：二值信号量与计数信号量 | STM32H7 外设/寄存器速查表：二值信号量与计数信号量（STM32H750VBT6 · R06-001） |
| [r06-stm32-h7-periph-002.md](./r06-stm32-h7-periph-002.md) | 外设/寄存器 | stm32-h7 | 中断优先级与响应：向量表重定位与 Bootloader | STM32H7 外设/寄存器速查表：向量表重定位与 Bootloader（STM32H723ZGT6 · R06-002） |
| [r06-stm32-h7-periph-003.md](./r06-stm32-h7-periph-003.md) | 外设/寄存器 | stm32-h7 | 时钟树与定时源：时钟安全系统 CSS | STM32H7 外设/寄存器速查表：时钟安全系统 CSS（Nucleo-H743ZI2 · R06-003） |
| [r06-stm32-h7-periph-004.md](./r06-stm32-h7-periph-004.md) | 外设/寄存器 | stm32-h7 | 看门狗与复位安全：看门狗与调试冻结 | STM32H7 外设/寄存器速查表：看门狗与调试冻结（STM32H745ZIT6（双核） · R06-004） |
| [r06-stm32-h7-periph-005.md](./r06-stm32-h7-periph-005.md) | 外设/寄存器 | stm32-h7 | 调度与实时性：抖动测量与周期抖动 | STM32H7 外设/寄存器速查表：抖动测量与周期抖动（STM32H743ZIT6 · R06-005） |
| [r06-stm32-h7-periph-006.md](./r06-stm32-h7-periph-006.md) | 外设/寄存器 | stm32-h7 | RTOS 内核与并发：流缓冲区与消息缓冲区 | STM32H7 外设/寄存器速查表：流缓冲区与消息缓冲区（STM32H750VBT6 · R06-006） |
| [r06-stm32-h7-periph-007.md](./r06-stm32-h7-periph-007.md) | 外设/寄存器 | stm32-h7 | 中断优先级与响应：ISR 最小化与延迟处理 | STM32H7 外设/寄存器速查表：ISR 最小化与延迟处理（STM32H723ZGT6 · R06-007） |
| [r06-stm32-h7-periph-008.md](./r06-stm32-h7-periph-008.md) | 外设/寄存器 | stm32-h7 | 时钟树与定时源：晶振频偏与负载电容 | STM32H7 外设/寄存器速查表：晶振频偏与负载电容（Nucleo-H743ZI2 · R06-008） |
| [r06-stm32-h7-periph-009.md](./r06-stm32-h7-periph-009.md) | 外设/寄存器 | stm32-h7 | 看门狗与复位安全：看门狗设备与喂狗任务 | STM32H7 外设/寄存器速查表：看门狗设备与喂狗任务（STM32H745ZIT6（双核） · R06-009） |
| [r06-stm32-h7-periph-010.md](./r06-stm32-h7-periph-010.md) | 外设/寄存器 | stm32-h7 | 调度与实时性：固定优先级抢占与时间片 | STM32H7 外设/寄存器速查表：固定优先级抢占与时间片（STM32H743ZIT6 · R06-010） |
| [r06-stm32-h7-periph-011.md](./r06-stm32-h7-periph-011.md) | 外设/寄存器 | stm32-h7 | RTOS 内核与并发：单核任务优先级与抢占配置 | STM32H7 外设/寄存器速查表：单核任务优先级与抢占配置（STM32H750VBT6 · R06-011） |
| [r06-stm32-h7-wiring-001.md](./r06-stm32-h7-wiring-001.md) | 模块接线 | stm32-h7 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32H7 模块接线速查表：外部 32.768 kHz 晶振（STM32H723ZGT6 · R06-001） |
| [r06-stm32-h7-wiring-002.md](./r06-stm32-h7-wiring-002.md) | 模块接线 | stm32-h7 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32H7 模块接线速查表：看门狗与 Bootloader 交接（Nucleo-H743ZI2 · R06-002） |
| [r06-stm32-h7-wiring-003.md](./r06-stm32-h7-wiring-003.md) | 模块接线 | stm32-h7 | 调度与实时性：优先级天花板协议 | STM32H7 模块接线速查表：优先级天花板协议（STM32H745ZIT6（双核） · R06-003） |
| [r06-stm32-h7-wiring-004.md](./r06-stm32-h7-wiring-004.md) | 模块接线 | stm32-h7 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32H7 模块接线速查表：RTOS 中断安全 API 规则（STM32H743ZIT6 · R06-004） |
| [r06-stm32-h7-wiring-005.md](./r06-stm32-h7-wiring-005.md) | 模块接线 | stm32-h7 | 中断优先级与响应：NVIC 优先级分组与抢占 | STM32H7 模块接线速查表：NVIC 优先级分组与抢占（STM32H750VBT6 · R06-005） |
| [r06-stm32-h7-wiring-006.md](./r06-stm32-h7-wiring-006.md) | 模块接线 | stm32-h7 | 时钟树与定时源：PLL 倍频与分频配置 | STM32H7 模块接线速查表：PLL 倍频与分频配置（STM32H723ZGT6 · R06-006） |
| [r06-stm32-h7-toolchain-001.md](./r06-stm32-h7-toolchain-001.md) | 工具链命令 | stm32-h7 | 中断优先级与响应：中断亲和性与多核分发 | STM32H7 工具链命令速查表：中断亲和性与多核分发（Nucleo-H743ZI2 · R06-001） |
| [r06-stm32-h7-toolchain-002.md](./r06-stm32-h7-toolchain-002.md) | 工具链命令 | stm32-h7 | 时钟树与定时源：时钟门控与外设使能 | STM32H7 工具链命令速查表：时钟门控与外设使能（STM32H745ZIT6（双核） · R06-002） |
| [r06-stm32-h7-toolchain-003.md](./r06-stm32-h7-toolchain-003.md) | 工具链命令 | stm32-h7 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | STM32H7 工具链命令速查表：AVR WDT 超时与睡眠唤醒（STM32H743ZIT6 · R06-003） |
| [r06-stm32-h7-toolchain-004.md](./r06-stm32-h7-toolchain-004.md) | 工具链命令 | stm32-h7 | 调度与实时性：优先级与周期实验方法 | STM32H7 工具链命令速查表：优先级与周期实验方法（STM32H750VBT6 · R06-004） |
| [r06-stm32-h7-toolchain-005.md](./r06-stm32-h7-toolchain-005.md) | 工具链命令 | stm32-h7 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32H7 工具链命令速查表：前后台状态机与静态任务模型对照（STM32H723ZGT6 · R06-005） |
| [r06-stm32-h7-toolchain-006.md](./r06-stm32-h7-toolchain-006.md) | 工具链命令 | stm32-h7 | 中断优先级与响应：共享中断与中断风暴 | STM32H7 工具链命令速查表：共享中断与中断风暴（Nucleo-H743ZI2 · R06-006） |
| [r06-stm32-h7-toolchain-007.md](./r06-stm32-h7-toolchain-007.md) | 工具链命令 | stm32-h7 | 时钟树与定时源：时钟树初始化顺序与回读 | STM32H7 工具链命令速查表：时钟树初始化顺序与回读（STM32H745ZIT6（双核） · R06-007） |
| [r06-stm32-h7-toolchain-008.md](./r06-stm32-h7-toolchain-008.md) | 工具链命令 | stm32-h7 | 看门狗与复位安全：看门狗启动与关闭顺序 | STM32H7 工具链命令速查表：看门狗启动与关闭顺序（STM32H743ZIT6 · R06-008） |
| [r06-stm32-h7-error-001.md](./r06-stm32-h7-error-001.md) | 错误码 | stm32-h7 | 时钟树与定时源：看门狗时钟 LSI 偏差 | STM32H7 错误码速查表：看门狗时钟 LSI 偏差（STM32H745ZIT6（双核） · R06-001） |
| [r06-stm32-h7-error-002.md](./r06-stm32-h7-error-002.md) | 错误码 | stm32-h7 | 看门狗与复位安全：看门狗超时与 LSI 公差 | STM32H7 错误码速查表：看门狗超时与 LSI 公差（STM32H743ZIT6 · R06-002） |
| [r06-stm32-h7-error-003.md](./r06-stm32-h7-error-003.md) | 错误码 | stm32-h7 | 调度与实时性：看门狗与调度健康监控 | STM32H7 错误码速查表：看门狗与调度健康监控（STM32H750VBT6 · R06-003） |
| [r06-stm32-h7-error-004.md](./r06-stm32-h7-error-004.md) | 错误码 | stm32-h7 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | STM32H7 错误码速查表：Tickless Idle 低功耗节拍（STM32H723ZGT6 · R06-004） |
| [r06-stm32-h7-error-005.md](./r06-stm32-h7-error-005.md) | 错误码 | stm32-h7 | 中断优先级与响应：中断亲和性与多核分发 | STM32H7 错误码速查表：中断亲和性与多核分发（Nucleo-H743ZI2 · R06-005） |
| [r06-stm32-h7-error-006.md](./r06-stm32-h7-error-006.md) | 错误码 | stm32-h7 | 时钟树与定时源：时钟门控与外设使能 | STM32H7 错误码速查表：时钟门控与外设使能（STM32H745ZIT6（双核） · R06-006） |
| [r06-stm32-h7-error-007.md](./r06-stm32-h7-error-007.md) | 错误码 | stm32-h7 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | STM32H7 错误码速查表：AVR WDT 超时与睡眠唤醒（STM32H743ZIT6 · R06-007） |
| [r06-stm32-h7-api-001.md](./r06-stm32-h7-api-001.md) | API 对照 | stm32-h7 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | STM32H7 API 对照速查表：PLIC 与 CLIC 中断控制器（STM32H743ZIT6 · R06-001） |
| [r06-stm32-h7-api-002.md](./r06-stm32-h7-api-002.md) | API 对照 | stm32-h7 | 时钟树与定时源：SysTick/TIM 时基与 RTC 对照 | STM32H7 API 对照速查表：SysTick/TIM 时基与 RTC 对照（STM32H750VBT6 · R06-002） |
| [r06-stm32-h7-api-003.md](./r06-stm32-h7-api-003.md) | API 对照 | stm32-h7 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | STM32H7 API 对照速查表：MSP430 WDT_A 间隔模式（STM32H723ZGT6 · R06-003） |
| [r06-stm32-h7-api-004.md](./r06-stm32-h7-api-004.md) | API 对照 | stm32-h7 | 调度与实时性：任务周期抖动测量方法 | STM32H7 API 对照速查表：任务周期抖动测量方法（Nucleo-H743ZI2 · R06-004） |
| [r06-stm32-h7-api-005.md](./r06-stm32-h7-api-005.md) | API 对照 | stm32-h7 | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | STM32H7 API 对照速查表：FreeRTOS 消息缓冲与 IPC 对照（STM32H745ZIT6（双核） · R06-005） |
| [r06-stm32-h7-api-006.md](./r06-stm32-h7-api-006.md) | API 对照 | stm32-h7 | 中断优先级与响应：HardFault 与故障异常定位 | STM32H7 API 对照速查表：HardFault 与故障异常定位（STM32H743ZIT6 · R06-006） |
| [r06-stm32-h7-api-007.md](./r06-stm32-h7-api-007.md) | API 对照 | stm32-h7 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32H7 API 对照速查表：外部 32.768 kHz 晶振（STM32H750VBT6 · R06-007） |
| [r06-stm32-h7-porting-001.md](./r06-stm32-h7-porting-001.md) | 移植/验证 | stm32-h7 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32H7 移植/验证速查表：从 STM32F3 迁到 STM32H7——看门狗与 Bootloader 交接（STM32F3 → STM32H7 · R06-001） |
| [r06-stm32-h7-porting-002.md](./r06-stm32-h7-porting-002.md) | 移植/验证 | stm32-h7 | 调度与实时性：优先级天花板协议 | STM32H7 移植/验证速查表：从 STM32F7 迁到 STM32H7——优先级天花板协议（STM32F7 → STM32H7 · R06-002） |
| [r06-stm32-h7-porting-003.md](./r06-stm32-h7-porting-003.md) | 移植/验证 | stm32-h7 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——RTOS 中断安全 API 规则（STM32H5 → STM32H7 · R06-003） |
| [r06-stm32-h7-porting-004.md](./r06-stm32-h7-porting-004.md) | 移植/验证 | stm32-h7 | 中断优先级与响应：NVIC 优先级分组与抢占 | STM32H7 移植/验证速查表：从 STM32U0 迁到 STM32H7——NVIC 优先级分组与抢占（STM32U0 → STM32H7 · R06-004） |
| [r06-stm32-h7-porting-005.md](./r06-stm32-h7-porting-005.md) | 移植/验证 | stm32-h7 | 时钟树与定时源：PLL 倍频与分频配置 | STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——PLL 倍频与分频配置（STM32H5 → STM32H7 · R06-005） |
| [r06-stm32-l0-pinout-001.md](./r06-stm32-l0-pinout-001.md) | 引脚映射 | stm32-l0 | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | STM32L0 引脚映射速查表：AHB 与 APB 分频及定时器时钟（STM32L053R8T6 · R06-001） |
| [r06-stm32-l0-pinout-002.md](./r06-stm32-l0-pinout-002.md) | 引脚映射 | stm32-l0 | 看门狗与复位安全：中断看门狗 IWDT | STM32L0 引脚映射速查表：中断看门狗 IWDT（STM32L073RZT6 · R06-002） |
| [r06-stm32-l0-pinout-003.md](./r06-stm32-l0-pinout-003.md) | 引脚映射 | stm32-l0 | 调度与实时性：优先级反转与继承 | STM32L0 引脚映射速查表：优先级反转与继承（STM32L010F4P6 · R06-003） |
| [r06-stm32-l0-pinout-004.md](./r06-stm32-l0-pinout-004.md) | 引脚映射 | stm32-l0 | RTOS 内核与并发：互斥量与优先级继承 | STM32L0 引脚映射速查表：互斥量与优先级继承（Nucleo-L053R8 · R06-004） |
| [r06-stm32-l0-pinout-005.md](./r06-stm32-l0-pinout-005.md) | 引脚映射 | stm32-l0 | 中断优先级与响应：EXTI 线映射与触发沿 | STM32L0 引脚映射速查表：EXTI 线映射与触发沿（STM32L031K6T6 · R06-005） |
| [r06-stm32-l0-pinout-006.md](./r06-stm32-l0-pinout-006.md) | 引脚映射 | stm32-l0 | 时钟树与定时源：MCO 时钟输出与测量 | STM32L0 引脚映射速查表：MCO 时钟输出与测量（STM32L053R8T6 · R06-006） |
| [r06-stm32-l0-periph-001.md](./r06-stm32-l0-periph-001.md) | 外设/寄存器 | stm32-l0 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32L0 外设/寄存器速查表：看门狗状态查询与复位原因（STM32L073RZT6 · R06-001） |
| [r06-stm32-l0-periph-002.md](./r06-stm32-l0-periph-002.md) | 外设/寄存器 | stm32-l0 | 调度与实时性：任务优先级与中断屏蔽 | STM32L0 外设/寄存器速查表：任务优先级与中断屏蔽（STM32L010F4P6 · R06-002） |
| [r06-stm32-l0-periph-003.md](./r06-stm32-l0-periph-003.md) | 外设/寄存器 | stm32-l0 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | STM32L0 外设/寄存器速查表：FreeRTOS 队列与信号量对照（Nucleo-L053R8 · R06-003） |
| [r06-stm32-l0-periph-004.md](./r06-stm32-l0-periph-004.md) | 外设/寄存器 | stm32-l0 | 中断优先级与响应：中断优先级反转与屏蔽 | STM32L0 外设/寄存器速查表：中断优先级反转与屏蔽（STM32L031K6T6 · R06-004） |
| [r06-stm32-l0-periph-005.md](./r06-stm32-l0-periph-005.md) | 外设/寄存器 | stm32-l0 | 时钟树与定时源：RTC 日历与闹钟唤醒 | STM32L0 外设/寄存器速查表：RTC 日历与闹钟唤醒（STM32L053R8T6 · R06-005） |
| [r06-stm32-l0-periph-006.md](./r06-stm32-l0-periph-006.md) | 外设/寄存器 | stm32-l0 | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | STM32L0 外设/寄存器速查表：RP2040 WATCHDOG 寄存器（STM32L073RZT6 · R06-006） |
| [r06-stm32-l0-wiring-001.md](./r06-stm32-l0-wiring-001.md) | 模块接线 | stm32-l0 | 时钟树与定时源：低功耗模式时钟切换 | STM32L0 模块接线速查表：低功耗模式时钟切换（STM32L010F4P6 · R06-001） |
| [r06-stm32-l0-wiring-002.md](./r06-stm32-l0-wiring-002.md) | 模块接线 | stm32-l0 | 看门狗与复位安全：运行时看门狗任务托管 | STM32L0 模块接线速查表：运行时看门狗任务托管（Nucleo-L053R8 · R06-002） |
| [r06-stm32-l0-wiring-003.md](./r06-stm32-l0-wiring-003.md) | 模块接线 | stm32-l0 | 调度与实时性：截止时间调度与可调度性分析 | STM32L0 模块接线速查表：截止时间调度与可调度性分析（STM32L031K6T6 · R06-003） |
| [r06-stm32-l0-toolchain-001.md](./r06-stm32-l0-toolchain-001.md) | 工具链命令 | stm32-l0 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32L0 工具链命令速查表：看门狗与 Bootloader 交接（Nucleo-L053R8 · R06-001） |
| [r06-stm32-l0-toolchain-002.md](./r06-stm32-l0-toolchain-002.md) | 工具链命令 | stm32-l0 | 调度与实时性：优先级天花板协议 | STM32L0 工具链命令速查表：优先级天花板协议（STM32L031K6T6 · R06-002） |
| [r06-stm32-l0-toolchain-003.md](./r06-stm32-l0-toolchain-003.md) | 工具链命令 | stm32-l0 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32L0 工具链命令速查表：RTOS 中断安全 API 规则（STM32L053R8T6 · R06-003） |
| [r06-stm32-l0-toolchain-004.md](./r06-stm32-l0-toolchain-004.md) | 工具链命令 | stm32-l0 | 中断优先级与响应：NVIC 2 bit 优先级与抢占 | STM32L0 工具链命令速查表：NVIC 2 bit 优先级与抢占（STM32L073RZT6 · R06-004） |
| [r06-stm32-l0-error-001.md](./r06-stm32-l0-error-001.md) | 错误码 | stm32-l0 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32L0 错误码速查表：软件中断与 PendSV/SVC（STM32L031K6T6 · R06-001） |
| [r06-stm32-l0-error-002.md](./r06-stm32-l0-error-002.md) | 错误码 | stm32-l0 | 时钟树与定时源：多时钟域与外设门控（按型号） | STM32L0 错误码速查表：多时钟域与外设门控（按型号）（STM32L053R8T6 · R06-002） |
| [r06-stm32-l0-error-003.md](./r06-stm32-l0-error-003.md) | 错误码 | stm32-l0 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32L0 错误码速查表：看门狗状态查询与复位原因（STM32L073RZT6 · R06-003） |
| [r06-stm32-l0-error-004.md](./r06-stm32-l0-error-004.md) | 错误码 | stm32-l0 | 调度与实时性：任务优先级与中断屏蔽 | STM32L0 错误码速查表：任务优先级与中断屏蔽（STM32L010F4P6 · R06-004） |
| [r06-stm32-l0-api-001.md](./r06-stm32-l0-api-001.md) | API 对照 | stm32-l0 | 调度与实时性：优先级反转与继承 | STM32L0 API 对照速查表：优先级反转与继承（STM32L053R8T6 · R06-001） |
| [r06-stm32-l0-api-002.md](./r06-stm32-l0-api-002.md) | API 对照 | stm32-l0 | RTOS 内核与并发：互斥量与优先级继承 | STM32L0 API 对照速查表：互斥量与优先级继承（STM32L073RZT6 · R06-002） |
| [r06-stm32-l0-api-003.md](./r06-stm32-l0-api-003.md) | API 对照 | stm32-l0 | 中断优先级与响应：EXTI 线映射与触发沿 | STM32L0 API 对照速查表：EXTI 线映射与触发沿（STM32L010F4P6 · R06-003） |
| [r06-stm32-l0-api-004.md](./r06-stm32-l0-api-004.md) | API 对照 | stm32-l0 | 时钟树与定时源：MCO 时钟输出与测量 | STM32L0 API 对照速查表：MCO 时钟输出与测量（Nucleo-L053R8 · R06-004） |
| [r06-stm32-l0-porting-001.md](./r06-stm32-l0-porting-001.md) | 移植/验证 | stm32-l0 | 调度与实时性：上下文切换时间测量 | STM32L0 移植/验证速查表：从 STM32MP1 迁到 STM32L0——上下文切换时间测量（STM32MP1 → STM32L0 · R06-001） |
| [r06-stm32-l0-porting-002.md](./r06-stm32-l0-porting-002.md) | 移植/验证 | stm32-l0 | RTOS 内核与并发：递归互斥量与临界区 | STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——递归互斥量与临界区（STM32F0 → STM32L0 · R06-002） |
| [r06-stm32-l0-porting-003.md](./r06-stm32-l0-porting-003.md) | 移植/验证 | stm32-l0 | 中断优先级与响应：GPIO 中断去抖与清除 | STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——GPIO 中断去抖与清除（STM32F4 → STM32L0 · R06-003） |
| [r06-stm32-l1-pinout-001.md](./r06-stm32-l1-pinout-001.md) | 引脚映射 | stm32-l1 | 中断优先级与响应：中断亲和性与多核分发 | STM32L1 引脚映射速查表：中断亲和性与多核分发（STM32L151C8T6 · R06-001） |
| [r06-stm32-l1-pinout-002.md](./r06-stm32-l1-pinout-002.md) | 引脚映射 | stm32-l1 | 时钟树与定时源：时钟门控与外设使能 | STM32L1 引脚映射速查表：时钟门控与外设使能（STM32L152RBT6 · R06-002） |
| [r06-stm32-l1-pinout-003.md](./r06-stm32-l1-pinout-003.md) | 引脚映射 | stm32-l1 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | STM32L1 引脚映射速查表：AVR WDT 超时与睡眠唤醒（STM32L152RET6 · R06-003） |
| [r06-stm32-l1-pinout-004.md](./r06-stm32-l1-pinout-004.md) | 引脚映射 | stm32-l1 | 调度与实时性：优先级与周期实验方法 | STM32L1 引脚映射速查表：优先级与周期实验方法（Nucleo-L152RE · R06-004） |
| [r06-stm32-l1-pinout-005.md](./r06-stm32-l1-pinout-005.md) | 引脚映射 | stm32-l1 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32L1 引脚映射速查表：前后台状态机与静态任务模型对照（STM32L151RCT6 · R06-005） |
| [r06-stm32-l1-pinout-006.md](./r06-stm32-l1-pinout-006.md) | 引脚映射 | stm32-l1 | 中断优先级与响应：共享中断与中断风暴 | STM32L1 引脚映射速查表：共享中断与中断风暴（STM32L151C8T6 · R06-006） |
| [r06-stm32-l1-pinout-007.md](./r06-stm32-l1-pinout-007.md) | 引脚映射 | stm32-l1 | 时钟树与定时源：时钟树初始化顺序与回读 | STM32L1 引脚映射速查表：时钟树初始化顺序与回读（STM32L152RBT6 · R06-007） |
| [r06-stm32-l1-periph-001.md](./r06-stm32-l1-periph-001.md) | 外设/寄存器 | stm32-l1 | 时钟树与定时源：时钟档位与 Stop/Standby 功耗权衡 | STM32L1 外设/寄存器速查表：时钟档位与 Stop/Standby 功耗权衡（STM32L152RBT6 · R06-001） |
| [r06-stm32-l1-periph-002.md](./r06-stm32-l1-periph-002.md) | 外设/寄存器 | stm32-l1 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | STM32L1 外设/寄存器速查表：8051 WDT_CONTR 喂狗（STM32L152RET6 · R06-002） |
| [r06-stm32-l1-periph-003.md](./r06-stm32-l1-periph-003.md) | 外设/寄存器 | stm32-l1 | 调度与实时性：中断优先级与负载分配 | STM32L1 外设/寄存器速查表：中断优先级与负载分配（Nucleo-L152RE · R06-003） |
| [r06-stm32-l1-periph-004.md](./r06-stm32-l1-periph-004.md) | 外设/寄存器 | stm32-l1 | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | STM32L1 外设/寄存器速查表：RTOS 启动顺序与调度器启动（STM32L151RCT6 · R06-004） |
| [r06-stm32-l1-periph-005.md](./r06-stm32-l1-periph-005.md) | 外设/寄存器 | stm32-l1 | 中断优先级与响应：串口接收中断与环形缓冲 | STM32L1 外设/寄存器速查表：串口接收中断与环形缓冲（STM32L151C8T6 · R06-005） |
| [r06-stm32-l1-periph-006.md](./r06-stm32-l1-periph-006.md) | 外设/寄存器 | stm32-l1 | 时钟树与定时源：内部 RC 时钟校准 | STM32L1 外设/寄存器速查表：内部 RC 时钟校准（STM32L152RBT6 · R06-006） |
| [r06-stm32-l1-periph-007.md](./r06-stm32-l1-periph-007.md) | 外设/寄存器 | stm32-l1 | 看门狗与复位安全：看门狗复位后的状态恢复 | STM32L1 外设/寄存器速查表：看门狗复位后的状态恢复（STM32L152RET6 · R06-007） |
| [r06-stm32-l1-wiring-001.md](./r06-stm32-l1-wiring-001.md) | 模块接线 | stm32-l1 | 中断优先级与响应：中断延迟测量与抖动 | STM32L1 模块接线速查表：中断延迟测量与抖动（STM32L152RET6 · R06-001） |
| [r06-stm32-l1-wiring-002.md](./r06-stm32-l1-wiring-002.md) | 模块接线 | stm32-l1 | 时钟树与定时源：SysTick 时钟源与重载值 | STM32L1 模块接线速查表：SysTick 时钟源与重载值（Nucleo-L152RE · R06-002） |
| [r06-stm32-l1-wiring-003.md](./r06-stm32-l1-wiring-003.md) | 模块接线 | stm32-l1 | 看门狗与复位安全：RTC 看门狗与深睡 | STM32L1 模块接线速查表：RTC 看门狗与深睡（STM32L151RCT6 · R06-003） |
| [r06-stm32-l1-wiring-004.md](./r06-stm32-l1-wiring-004.md) | 模块接线 | stm32-l1 | 调度与实时性：上下文切换时间测量 | STM32L1 模块接线速查表：上下文切换时间测量（STM32L151C8T6 · R06-004） |
| [r06-stm32-l1-toolchain-001.md](./r06-stm32-l1-toolchain-001.md) | 工具链命令 | stm32-l1 | RTOS 内核与并发：任务通知替代队列 | STM32L1 工具链命令速查表：任务通知替代队列（Nucleo-L152RE · R06-001） |
| [r06-stm32-l1-toolchain-002.md](./r06-stm32-l1-toolchain-002.md) | 工具链命令 | stm32-l1 | 中断优先级与响应：中断标志清除与重复进入 | STM32L1 工具链命令速查表：中断标志清除与重复进入（STM32L151RCT6 · R06-002） |
| [r06-stm32-l1-toolchain-003.md](./r06-stm32-l1-toolchain-003.md) | 工具链命令 | stm32-l1 | 时钟树与定时源：定时器预分频与计数周期 | STM32L1 工具链命令速查表：定时器预分频与计数周期（STM32L151C8T6 · R06-003） |
| [r06-stm32-l1-toolchain-004.md](./r06-stm32-l1-toolchain-004.md) | 工具链命令 | stm32-l1 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | STM32L1 工具链命令速查表：看门狗在 Tickless 下的处理（STM32L152RBT6 · R06-004） |
| [r06-stm32-l1-toolchain-005.md](./r06-stm32-l1-toolchain-005.md) | 工具链命令 | stm32-l1 | 调度与实时性：单核负载与任务优先级规划 | STM32L1 工具链命令速查表：单核负载与任务优先级规划（STM32L152RET6 · R06-005） |
| [r06-stm32-l1-error-001.md](./r06-stm32-l1-error-001.md) | 错误码 | stm32-l1 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32L1 错误码速查表：前后台状态机与静态任务模型对照（STM32L151RCT6 · R06-001） |
| [r06-stm32-l1-error-002.md](./r06-stm32-l1-error-002.md) | 错误码 | stm32-l1 | 中断优先级与响应：共享中断与中断风暴 | STM32L1 错误码速查表：共享中断与中断风暴（STM32L151C8T6 · R06-002） |
| [r06-stm32-l1-error-003.md](./r06-stm32-l1-error-003.md) | 错误码 | stm32-l1 | 时钟树与定时源：时钟树初始化顺序与回读 | STM32L1 错误码速查表：时钟树初始化顺序与回读（STM32L152RBT6 · R06-003） |
| [r06-stm32-l1-error-004.md](./r06-stm32-l1-error-004.md) | 错误码 | stm32-l1 | 看门狗与复位安全：看门狗启动与关闭顺序 | STM32L1 错误码速查表：看门狗启动与关闭顺序（STM32L152RET6 · R06-004） |
| [r06-stm32-l1-error-005.md](./r06-stm32-l1-error-005.md) | 错误码 | stm32-l1 | 调度与实时性：死锁与锁顺序 | STM32L1 错误码速查表：死锁与锁顺序（Nucleo-L152RE · R06-005） |
| [r06-stm32-l1-api-001.md](./r06-stm32-l1-api-001.md) | API 对照 | stm32-l1 | 调度与实时性：栈水位与任务栈规划 | STM32L1 API 对照速查表：栈水位与任务栈规划（STM32L151C8T6 · R06-001） |
| [r06-stm32-l1-api-002.md](./r06-stm32-l1-api-002.md) | API 对照 | stm32-l1 | RTOS 内核与并发：RTOS 任务看门狗集成 | STM32L1 API 对照速查表：RTOS 任务看门狗集成（STM32L152RBT6 · R06-002） |
| [r06-stm32-l1-api-003.md](./r06-stm32-l1-api-003.md) | API 对照 | stm32-l1 | 中断优先级与响应：按键中断与任务通知 | STM32L1 API 对照速查表：按键中断与任务通知（STM32L152RET6 · R06-003） |
| [r06-stm32-l1-api-004.md](./r06-stm32-l1-api-004.md) | API 对照 | stm32-l1 | 时钟树与定时源：时钟故障与复位标志 | STM32L1 API 对照速查表：时钟故障与复位标志（Nucleo-L152RE · R06-004） |
| [r06-stm32-l1-porting-001.md](./r06-stm32-l1-porting-001.md) | 移植/验证 | stm32-l1 | 中断优先级与响应：共享中断与中断风暴 | STM32L1 移植/验证速查表：从 STM32F4 迁到 STM32L1——共享中断与中断风暴（STM32F4 → STM32L1 · R06-001） |
| [r06-stm32-l1-porting-002.md](./r06-stm32-l1-porting-002.md) | 移植/验证 | stm32-l1 | 时钟树与定时源：时钟树初始化顺序与回读 | STM32L1 移植/验证速查表：从 STM32H7 迁到 STM32L1——时钟树初始化顺序与回读（STM32H7 → STM32L1 · R06-002） |
| [r06-stm32-l1-porting-003.md](./r06-stm32-l1-porting-003.md) | 移植/验证 | stm32-l1 | 看门狗与复位安全：看门狗启动与关闭顺序 | STM32L1 移植/验证速查表：从 STM32U0 迁到 STM32L1——看门狗启动与关闭顺序（STM32U0 → STM32L1 · R06-003） |
| [r06-stm32-l4-pinout-001.md](./r06-stm32-l4-pinout-001.md) | 引脚映射 | stm32-l4 | 看门狗与复位安全：看门狗熔丝与选项字节 | STM32L4/L4+ 引脚映射速查表：看门狗熔丝与选项字节（STM32L476RGT6 · R06-001） |
| [r06-stm32-l4-pinout-002.md](./r06-stm32-l4-pinout-002.md) | 引脚映射 | stm32-l4 | 调度与实时性：抢占式调度与时间片 | STM32L4/L4+ 引脚映射速查表：抢占式调度与时间片（STM32L476VGT6 · R06-002） |
| [r06-stm32-l4-pinout-003.md](./r06-stm32-l4-pinout-003.md) | 引脚映射 | stm32-l4 | RTOS 内核与并发：静态创建任务与内存预算 | STM32L4/L4+ 引脚映射速查表：静态创建任务与内存预算（STM32L431RCT6 · R06-003） |
| [r06-stm32-l4-pinout-004.md](./r06-stm32-l4-pinout-004.md) | 引脚映射 | stm32-l4 | 中断优先级与响应：中断延迟测量与抖动 | STM32L4/L4+ 引脚映射速查表：中断延迟测量与抖动（Nucleo-L476RG · R06-004） |
| [r06-stm32-l4-pinout-005.md](./r06-stm32-l4-pinout-005.md) | 引脚映射 | stm32-l4 | 时钟树与定时源：SysTick 时钟源与重载值 | STM32L4/L4+ 引脚映射速查表：SysTick 时钟源与重载值（STM32L4R5ZI（L4+） · R06-005） |
| [r06-stm32-l4-pinout-006.md](./r06-stm32-l4-pinout-006.md) | 引脚映射 | stm32-l4 | 看门狗与复位安全：RTC 看门狗与深睡 | STM32L4/L4+ 引脚映射速查表：RTC 看门狗与深睡（STM32L476RGT6 · R06-006） |
| [r06-stm32-l4-pinout-007.md](./r06-stm32-l4-pinout-007.md) | 引脚映射 | stm32-l4 | 调度与实时性：上下文切换时间测量 | STM32L4/L4+ 引脚映射速查表：上下文切换时间测量（STM32L476VGT6 · R06-007） |
| [r06-stm32-l4-pinout-008.md](./r06-stm32-l4-pinout-008.md) | 引脚映射 | stm32-l4 | RTOS 内核与并发：递归互斥量与临界区 | STM32L4/L4+ 引脚映射速查表：递归互斥量与临界区（STM32L431RCT6 · R06-008） |
| [r06-stm32-l4-pinout-009.md](./r06-stm32-l4-pinout-009.md) | 引脚映射 | stm32-l4 | 中断优先级与响应：GPIO 中断去抖与清除 | STM32L4/L4+ 引脚映射速查表：GPIO 中断去抖与清除（Nucleo-L476RG · R06-009） |
| [r06-stm32-l4-periph-001.md](./r06-stm32-l4-periph-001.md) | 外设/寄存器 | stm32-l4 | RTOS 内核与并发：RTOS 运行统计与追踪 | STM32L4/L4+ 外设/寄存器速查表：RTOS 运行统计与追踪（STM32L476VGT6 · R06-001） |
| [r06-stm32-l4-periph-002.md](./r06-stm32-l4-periph-002.md) | 外设/寄存器 | stm32-l4 | 中断优先级与响应：中断向量命名与启动文件 | STM32L4/L4+ 外设/寄存器速查表：中断向量命名与启动文件（STM32L431RCT6 · R06-002） |
| [r06-stm32-l4-periph-003.md](./r06-stm32-l4-periph-003.md) | 外设/寄存器 | stm32-l4 | 时钟树与定时源：HSE 与 HSI 起振及切换 | STM32L4/L4+ 外设/寄存器速查表：HSE 与 HSI 起振及切换（Nucleo-L476RG · R06-003） |
| [r06-stm32-l4-periph-004.md](./r06-stm32-l4-periph-004.md) | 外设/寄存器 | stm32-l4 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | STM32L4/L4+ 外设/寄存器速查表：窗口看门狗 WWDG 窗口（STM32L4R5ZI（L4+） · R06-004） |
| [r06-stm32-l4-periph-005.md](./r06-stm32-l4-periph-005.md) | 外设/寄存器 | stm32-l4 | 调度与实时性：速率单调调度 RMS | STM32L4/L4+ 外设/寄存器速查表：速率单调调度 RMS（STM32L476RGT6 · R06-005） |
| [r06-stm32-l4-periph-006.md](./r06-stm32-l4-periph-006.md) | 外设/寄存器 | stm32-l4 | RTOS 内核与并发：队列长度与阻塞超时 | STM32L4/L4+ 外设/寄存器速查表：队列长度与阻塞超时（STM32L476VGT6 · R06-006） |
| [r06-stm32-l4-periph-007.md](./r06-stm32-l4-periph-007.md) | 外设/寄存器 | stm32-l4 | 中断优先级与响应：PRIMASK 与临界区保护 | STM32L4/L4+ 外设/寄存器速查表：PRIMASK 与临界区保护（STM32L431RCT6 · R06-007） |
| [r06-stm32-l4-periph-008.md](./r06-stm32-l4-periph-008.md) | 外设/寄存器 | stm32-l4 | 时钟树与定时源：MSI 多速内部时钟 | STM32L4/L4+ 外设/寄存器速查表：MSI 多速内部时钟（Nucleo-L476RG · R06-008） |
| [r06-stm32-l4-periph-009.md](./r06-stm32-l4-periph-009.md) | 外设/寄存器 | stm32-l4 | 看门狗与复位安全：早期唤醒中断 EWI | STM32L4/L4+ 外设/寄存器速查表：早期唤醒中断 EWI（STM32L4R5ZI（L4+） · R06-009） |
| [r06-stm32-l4-wiring-001.md](./r06-stm32-l4-wiring-001.md) | 模块接线 | stm32-l4 | 时钟树与定时源：时钟树初始化顺序与回读 | STM32L4/L4+ 模块接线速查表：时钟树初始化顺序与回读（STM32L431RCT6 · R06-001） |
| [r06-stm32-l4-wiring-002.md](./r06-stm32-l4-wiring-002.md) | 模块接线 | stm32-l4 | 看门狗与复位安全：看门狗启动与关闭顺序 | STM32L4/L4+ 模块接线速查表：看门狗启动与关闭顺序（Nucleo-L476RG · R06-002） |
| [r06-stm32-l4-wiring-003.md](./r06-stm32-l4-wiring-003.md) | 模块接线 | stm32-l4 | 调度与实时性：死锁与锁顺序 | STM32L4/L4+ 模块接线速查表：死锁与锁顺序（STM32L4R5ZI（L4+） · R06-003） |
| [r06-stm32-l4-wiring-004.md](./r06-stm32-l4-wiring-004.md) | 模块接线 | stm32-l4 | RTOS 内核与并发：RTOS 运行统计与追踪 | STM32L4/L4+ 模块接线速查表：RTOS 运行统计与追踪（STM32L476RGT6 · R06-004） |
| [r06-stm32-l4-wiring-005.md](./r06-stm32-l4-wiring-005.md) | 模块接线 | stm32-l4 | 中断优先级与响应：中断向量命名与启动文件 | STM32L4/L4+ 模块接线速查表：中断向量命名与启动文件（STM32L476VGT6 · R06-005） |
| [r06-stm32-l4-toolchain-001.md](./r06-stm32-l4-toolchain-001.md) | 工具链命令 | stm32-l4 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | STM32L4/L4+ 工具链命令速查表：窗口看门狗 WWDG 窗口（Nucleo-L476RG · R06-001） |
| [r06-stm32-l4-toolchain-002.md](./r06-stm32-l4-toolchain-002.md) | 工具链命令 | stm32-l4 | 调度与实时性：速率单调调度 RMS | STM32L4/L4+ 工具链命令速查表：速率单调调度 RMS（STM32L4R5ZI（L4+） · R06-002） |
| [r06-stm32-l4-toolchain-003.md](./r06-stm32-l4-toolchain-003.md) | 工具链命令 | stm32-l4 | RTOS 内核与并发：队列长度与阻塞超时 | STM32L4/L4+ 工具链命令速查表：队列长度与阻塞超时（STM32L476RGT6 · R06-003） |
| [r06-stm32-l4-toolchain-004.md](./r06-stm32-l4-toolchain-004.md) | 工具链命令 | stm32-l4 | 中断优先级与响应：PRIMASK 与临界区保护 | STM32L4/L4+ 工具链命令速查表：PRIMASK 与临界区保护（STM32L476VGT6 · R06-004） |
| [r06-stm32-l4-toolchain-005.md](./r06-stm32-l4-toolchain-005.md) | 工具链命令 | stm32-l4 | 时钟树与定时源：MSI 多速内部时钟 | STM32L4/L4+ 工具链命令速查表：MSI 多速内部时钟（STM32L431RCT6 · R06-005） |
| [r06-stm32-l4-toolchain-006.md](./r06-stm32-l4-toolchain-006.md) | 工具链命令 | stm32-l4 | 看门狗与复位安全：早期唤醒中断 EWI | STM32L4/L4+ 工具链命令速查表：早期唤醒中断 EWI（Nucleo-L476RG · R06-006） |
| [r06-stm32-l4-error-001.md](./r06-stm32-l4-error-001.md) | 错误码 | stm32-l4 | 中断优先级与响应：中断亲和性与多核分发 | STM32L4/L4+ 错误码速查表：中断亲和性与多核分发（STM32L4R5ZI（L4+） · R06-001） |
| [r06-stm32-l4-error-002.md](./r06-stm32-l4-error-002.md) | 错误码 | stm32-l4 | 时钟树与定时源：时钟门控与外设使能 | STM32L4/L4+ 错误码速查表：时钟门控与外设使能（STM32L476RGT6 · R06-002） |
| [r06-stm32-l4-error-003.md](./r06-stm32-l4-error-003.md) | 错误码 | stm32-l4 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | STM32L4/L4+ 错误码速查表：AVR WDT 超时与睡眠唤醒（STM32L476VGT6 · R06-003） |
| [r06-stm32-l4-error-004.md](./r06-stm32-l4-error-004.md) | 错误码 | stm32-l4 | 调度与实时性：优先级与周期实验方法 | STM32L4/L4+ 错误码速查表：优先级与周期实验方法（STM32L431RCT6 · R06-004） |
| [r06-stm32-l4-error-005.md](./r06-stm32-l4-error-005.md) | 错误码 | stm32-l4 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32L4/L4+ 错误码速查表：前后台状态机与静态任务模型对照（Nucleo-L476RG · R06-005） |
| [r06-stm32-l4-error-006.md](./r06-stm32-l4-error-006.md) | 错误码 | stm32-l4 | 中断优先级与响应：共享中断与中断风暴 | STM32L4/L4+ 错误码速查表：共享中断与中断风暴（STM32L4R5ZI（L4+） · R06-006） |
| [r06-stm32-l4-api-001.md](./r06-stm32-l4-api-001.md) | API 对照 | stm32-l4 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STM32L4/L4+ API 对照速查表：独立看门狗 IWDG 超时计算（STM32L476RGT6 · R06-001） |
| [r06-stm32-l4-api-002.md](./r06-stm32-l4-api-002.md) | API 对照 | stm32-l4 | 调度与实时性：优先级调度与就绪队列 | STM32L4/L4+ API 对照速查表：优先级调度与就绪队列（STM32L476VGT6 · R06-002） |
| [r06-stm32-l4-api-003.md](./r06-stm32-l4-api-003.md) | API 对照 | stm32-l4 | RTOS 内核与并发：任务栈大小与高水位线 | STM32L4/L4+ API 对照速查表：任务栈大小与高水位线（STM32L431RCT6 · R06-003） |
| [r06-stm32-l4-api-004.md](./r06-stm32-l4-api-004.md) | API 对照 | stm32-l4 | 中断优先级与响应：中断嵌套与 BASEPRI 屏蔽 | STM32L4/L4+ API 对照速查表：中断嵌套与 BASEPRI 屏蔽（Nucleo-L476RG · R06-004） |
| [r06-stm32-l4-api-005.md](./r06-stm32-l4-api-005.md) | API 对照 | stm32-l4 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | STM32L4/L4+ API 对照速查表：RTC 时钟源 LSE 与 LSI 校准（STM32L4R5ZI（L4+） · R06-005） |
| [r06-stm32-l4-api-006.md](./r06-stm32-l4-api-006.md) | API 对照 | stm32-l4 | 看门狗与复位安全：看门狗复位标志与原因 | STM32L4/L4+ API 对照速查表：看门狗复位标志与原因（STM32L476RGT6 · R06-006） |
| [r06-stm32-l4-porting-001.md](./r06-stm32-l4-porting-001.md) | 移植/验证 | stm32-l4 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32L4/L4+ 移植/验证速查表：从 STM32F2 迁到 STM32L4/L4+——看门狗与 Bootloader 交接（STM32F2 → STM32L4/L4+ · R06-001） |
| [r06-stm32-l4-porting-002.md](./r06-stm32-l4-porting-002.md) | 移植/验证 | stm32-l4 | 调度与实时性：优先级天花板协议 | STM32L4/L4+ 移植/验证速查表：从 STM32L0 迁到 STM32L4/L4+——优先级天花板协议（STM32L0 → STM32L4/L4+ · R06-002） |
| [r06-stm32-l4-porting-003.md](./r06-stm32-l4-porting-003.md) | 移植/验证 | stm32-l4 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32L4/L4+ 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+——RTOS 中断安全 API 规则（STM32F1 → STM32L4/L4+ · R06-003） |
| [r06-stm32-l4-porting-004.md](./r06-stm32-l4-porting-004.md) | 移植/验证 | stm32-l4 | 中断优先级与响应：NVIC 优先级分组与抢占 | STM32L4/L4+ 移植/验证速查表：从 STM32WB 迁到 STM32L4/L4+——NVIC 优先级分组与抢占（STM32WB → STM32L4/L4+ · R06-004） |
| [r06-stm32-l5-pinout-001.md](./r06-stm32-l5-pinout-001.md) | 引脚映射 | stm32-l5 | 时钟树与定时源：时钟档位与 Stop/Standby 功耗权衡 | STM32L5 引脚映射速查表：时钟档位与 Stop/Standby 功耗权衡（STM32L552ZET6 · R06-001） |
| [r06-stm32-l5-pinout-002.md](./r06-stm32-l5-pinout-002.md) | 引脚映射 | stm32-l5 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | STM32L5 引脚映射速查表：8051 WDT_CONTR 喂狗（STM32L562QEI6 · R06-002） |
| [r06-stm32-l5-pinout-003.md](./r06-stm32-l5-pinout-003.md) | 引脚映射 | stm32-l5 | 调度与实时性：中断优先级与负载分配 | STM32L5 引脚映射速查表：中断优先级与负载分配（STM32L552CET6 · R06-003） |
| [r06-stm32-l5-pinout-004.md](./r06-stm32-l5-pinout-004.md) | 引脚映射 | stm32-l5 | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | STM32L5 引脚映射速查表：RTOS 启动顺序与调度器启动（Nucleo-L552ZE-Q · R06-004） |
| [r06-stm32-l5-pinout-005.md](./r06-stm32-l5-pinout-005.md) | 引脚映射 | stm32-l5 | 中断优先级与响应：串口接收中断与环形缓冲 | STM32L5 引脚映射速查表：串口接收中断与环形缓冲（STM32L562RET6 · R06-005） |
| [r06-stm32-l5-pinout-006.md](./r06-stm32-l5-pinout-006.md) | 引脚映射 | stm32-l5 | 时钟树与定时源：内部 RC 时钟校准 | STM32L5 引脚映射速查表：内部 RC 时钟校准（STM32L552ZET6 · R06-006） |
| [r06-stm32-l5-periph-001.md](./r06-stm32-l5-periph-001.md) | 外设/寄存器 | stm32-l5 | 时钟树与定时源：LPTIM 低功耗定时器时钟 | STM32L5 外设/寄存器速查表：LPTIM 低功耗定时器时钟（STM32L562QEI6 · R06-001） |
| [r06-stm32-l5-periph-002.md](./r06-stm32-l5-periph-002.md) | 外设/寄存器 | stm32-l5 | 看门狗与复位安全：外部看门狗监控芯片 | STM32L5 外设/寄存器速查表：外部看门狗监控芯片（STM32L552CET6 · R06-002） |
| [r06-stm32-l5-periph-003.md](./r06-stm32-l5-periph-003.md) | 外设/寄存器 | stm32-l5 | 调度与实时性：事件驱动任务拆分 | STM32L5 外设/寄存器速查表：事件驱动任务拆分（Nucleo-L552ZE-Q · R06-003） |
| [r06-stm32-l5-periph-004.md](./r06-stm32-l5-periph-004.md) | 外设/寄存器 | stm32-l5 | RTOS 内核与并发：空闲任务与空闲钩子 | STM32L5 外设/寄存器速查表：空闲任务与空闲钩子（STM32L562RET6 · R06-004） |
| [r06-stm32-l5-periph-005.md](./r06-stm32-l5-periph-005.md) | 外设/寄存器 | stm32-l5 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32L5 外设/寄存器速查表：软件中断与 PendSV/SVC（STM32L552ZET6 · R06-005） |
| [r06-stm32-l5-periph-006.md](./r06-stm32-l5-periph-006.md) | 外设/寄存器 | stm32-l5 | 时钟树与定时源：多时钟域与外设门控（按型号） | STM32L5 外设/寄存器速查表：多时钟域与外设门控（按型号）（STM32L562QEI6 · R06-006） |
| [r06-stm32-l5-wiring-001.md](./r06-stm32-l5-wiring-001.md) | 模块接线 | stm32-l5 | 时钟树与定时源：SysTick/TIM 时基与 RTC 对照 | STM32L5 模块接线速查表：SysTick/TIM 时基与 RTC 对照（STM32L552CET6 · R06-001） |
| [r06-stm32-l5-wiring-002.md](./r06-stm32-l5-wiring-002.md) | 模块接线 | stm32-l5 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | STM32L5 模块接线速查表：MSP430 WDT_A 间隔模式（Nucleo-L552ZE-Q · R06-002） |
| [r06-stm32-l5-wiring-003.md](./r06-stm32-l5-wiring-003.md) | 模块接线 | stm32-l5 | 调度与实时性：任务周期抖动测量方法 | STM32L5 模块接线速查表：任务周期抖动测量方法（STM32L562RET6 · R06-003） |
| [r06-stm32-l5-toolchain-001.md](./r06-stm32-l5-toolchain-001.md) | 工具链命令 | stm32-l5 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32L5 工具链命令速查表：前后台状态机与静态任务模型对照（Nucleo-L552ZE-Q · R06-001） |
| [r06-stm32-l5-toolchain-002.md](./r06-stm32-l5-toolchain-002.md) | 工具链命令 | stm32-l5 | 中断优先级与响应：共享中断与中断风暴 | STM32L5 工具链命令速查表：共享中断与中断风暴（STM32L562RET6 · R06-002） |
| [r06-stm32-l5-toolchain-003.md](./r06-stm32-l5-toolchain-003.md) | 工具链命令 | stm32-l5 | 时钟树与定时源：时钟树初始化顺序与回读 | STM32L5 工具链命令速查表：时钟树初始化顺序与回读（STM32L552ZET6 · R06-003） |
| [r06-stm32-l5-toolchain-004.md](./r06-stm32-l5-toolchain-004.md) | 工具链命令 | stm32-l5 | 看门狗与复位安全：看门狗启动与关闭顺序 | STM32L5 工具链命令速查表：看门狗启动与关闭顺序（STM32L562QEI6 · R06-004） |
| [r06-stm32-l5-error-001.md](./r06-stm32-l5-error-001.md) | 错误码 | stm32-l5 | RTOS 内核与并发：RTOS 任务看门狗集成 | STM32L5 错误码速查表：RTOS 任务看门狗集成（STM32L562RET6 · R06-001） |
| [r06-stm32-l5-error-002.md](./r06-stm32-l5-error-002.md) | 错误码 | stm32-l5 | 中断优先级与响应：按键中断与任务通知 | STM32L5 错误码速查表：按键中断与任务通知（STM32L552ZET6 · R06-002） |
| [r06-stm32-l5-error-003.md](./r06-stm32-l5-error-003.md) | 错误码 | stm32-l5 | 时钟树与定时源：时钟故障与复位标志 | STM32L5 错误码速查表：时钟故障与复位标志（STM32L562QEI6 · R06-003） |
| [r06-stm32-l5-error-004.md](./r06-stm32-l5-error-004.md) | 错误码 | stm32-l5 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STM32L5 错误码速查表：独立看门狗 IWDG 超时计算（STM32L552CET6 · R06-004） |
| [r06-stm32-l5-api-001.md](./r06-stm32-l5-api-001.md) | API 对照 | stm32-l5 | 中断优先级与响应：PRIMASK 与临界区保护 | STM32L5 API 对照速查表：PRIMASK 与临界区保护（STM32L552ZET6 · R06-001） |
| [r06-stm32-l5-api-002.md](./r06-stm32-l5-api-002.md) | API 对照 | stm32-l5 | 时钟树与定时源：MSI 多速内部时钟 | STM32L5 API 对照速查表：MSI 多速内部时钟（STM32L562QEI6 · R06-002） |
| [r06-stm32-l5-api-003.md](./r06-stm32-l5-api-003.md) | API 对照 | stm32-l5 | 看门狗与复位安全：早期唤醒中断 EWI | STM32L5 API 对照速查表：早期唤醒中断 EWI（STM32L552CET6 · R06-003） |
| [r06-stm32-l5-api-004.md](./r06-stm32-l5-api-004.md) | API 对照 | stm32-l5 | 调度与实时性：任务周期与截止时间 | STM32L5 API 对照速查表：任务周期与截止时间（Nucleo-L552ZE-Q · R06-004） |
| [r06-stm32-l5-porting-001.md](./r06-stm32-l5-porting-001.md) | 移植/验证 | stm32-l5 | 看门狗与复位安全：看门狗状态查询与复位原因 | STM32L5 移植/验证速查表：从 STM32F3 迁到 STM32L5——看门狗状态查询与复位原因（STM32F3 → STM32L5 · R06-001） |
| [r06-stm32-l5-porting-002.md](./r06-stm32-l5-porting-002.md) | 移植/验证 | stm32-l5 | 调度与实时性：任务优先级与中断屏蔽 | STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——任务优先级与中断屏蔽（STM32H7 → STM32L5 · R06-002） |
| [r06-stm32-l5-porting-003.md](./r06-stm32-l5-porting-003.md) | 移植/验证 | stm32-l5 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | STM32L5 移植/验证速查表：从 STM32U0 迁到 STM32L5——FreeRTOS 队列与信号量对照（STM32U0 → STM32L5 · R06-003） |
| [r06-stm32-mp1-pinout-001.md](./r06-stm32-mp1-pinout-001.md) | 引脚映射 | stm32-mp1 | 中断优先级与响应：ISR 最小化与延迟处理 | STM32MP1 引脚映射速查表：ISR 最小化与延迟处理（STM32MP157A-DK1 · R06-001） |
| [r06-stm32-mp1-pinout-002.md](./r06-stm32-mp1-pinout-002.md) | 引脚映射 | stm32-mp1 | 时钟树与定时源：晶振频偏与负载电容 | STM32MP1 引脚映射速查表：晶振频偏与负载电容（STM32MP157C-DK2 · R06-002） |
| [r06-stm32-mp1-pinout-003.md](./r06-stm32-mp1-pinout-003.md) | 引脚映射 | stm32-mp1 | 看门狗与复位安全：看门狗设备与喂狗任务 | STM32MP1 引脚映射速查表：看门狗设备与喂狗任务（STM32MP157F-DK2 · R06-003） |
| [r06-stm32-mp1-pinout-004.md](./r06-stm32-mp1-pinout-004.md) | 引脚映射 | stm32-mp1 | 调度与实时性：固定优先级抢占与时间片 | STM32MP1 引脚映射速查表：固定优先级抢占与时间片（STM32MP135F-DK · R06-004） |
| [r06-stm32-mp1-pinout-005.md](./r06-stm32-mp1-pinout-005.md) | 引脚映射 | stm32-mp1 | RTOS 内核与并发：A7/M4 异构双核任务划分与 RPMsg | STM32MP1 引脚映射速查表：A7/M4 异构双核任务划分与 RPMsg（STM32MP157AAC · R06-005） |
| [r06-stm32-mp1-periph-001.md](./r06-stm32-mp1-periph-001.md) | 外设/寄存器 | stm32-mp1 | 时钟树与定时源：LPTIM 低功耗定时器时钟 | STM32MP1 外设/寄存器速查表：LPTIM 低功耗定时器时钟（STM32MP157C-DK2 · R06-001） |
| [r06-stm32-mp1-periph-002.md](./r06-stm32-mp1-periph-002.md) | 外设/寄存器 | stm32-mp1 | 看门狗与复位安全：外部看门狗监控芯片 | STM32MP1 外设/寄存器速查表：外部看门狗监控芯片（STM32MP157F-DK2 · R06-002） |
| [r06-stm32-mp1-periph-003.md](./r06-stm32-mp1-periph-003.md) | 外设/寄存器 | stm32-mp1 | 调度与实时性：事件驱动任务拆分 | STM32MP1 外设/寄存器速查表：事件驱动任务拆分（STM32MP135F-DK · R06-003） |
| [r06-stm32-mp1-periph-004.md](./r06-stm32-mp1-periph-004.md) | 外设/寄存器 | stm32-mp1 | RTOS 内核与并发：空闲任务与空闲钩子 | STM32MP1 外设/寄存器速查表：空闲任务与空闲钩子（STM32MP157AAC · R06-004） |
| [r06-stm32-mp1-periph-005.md](./r06-stm32-mp1-periph-005.md) | 外设/寄存器 | stm32-mp1 | 中断优先级与响应：软件中断与 PendSV/SVC | STM32MP1 外设/寄存器速查表：软件中断与 PendSV/SVC（STM32MP157A-DK1 · R06-005） |
| [r06-stm32-mp1-wiring-001.md](./r06-stm32-mp1-wiring-001.md) | 模块接线 | stm32-mp1 | RTOS 内核与并发：RTOS 中断安全 API 规则 | STM32MP1 模块接线速查表：RTOS 中断安全 API 规则（STM32MP157F-DK2 · R06-001） |
| [r06-stm32-mp1-wiring-002.md](./r06-stm32-mp1-wiring-002.md) | 模块接线 | stm32-mp1 | 中断优先级与响应：NVIC 优先级分组与抢占 | STM32MP1 模块接线速查表：NVIC 优先级分组与抢占（STM32MP135F-DK · R06-002） |
| [r06-stm32-mp1-wiring-003.md](./r06-stm32-mp1-wiring-003.md) | 模块接线 | stm32-mp1 | 时钟树与定时源：PLL 倍频与分频配置 | STM32MP1 模块接线速查表：PLL 倍频与分频配置（STM32MP157AAC · R06-003） |
| [r06-stm32-mp1-toolchain-001.md](./r06-stm32-mp1-toolchain-001.md) | 工具链命令 | stm32-mp1 | RTOS 内核与并发：软件定时器与定时器服务任务 | STM32MP1 工具链命令速查表：软件定时器与定时器服务任务（STM32MP135F-DK · R06-001） |
| [r06-stm32-mp1-toolchain-002.md](./r06-stm32-mp1-toolchain-002.md) | 工具链命令 | stm32-mp1 | 中断优先级与响应：RTOS 中断优先级上限 | STM32MP1 工具链命令速查表：RTOS 中断优先级上限（STM32MP157AAC · R06-002） |
| [r06-stm32-mp1-toolchain-003.md](./r06-stm32-mp1-toolchain-003.md) | 工具链命令 | stm32-mp1 | 时钟树与定时源：低功耗模式时钟切换 | STM32MP1 工具链命令速查表：低功耗模式时钟切换（STM32MP157A-DK1 · R06-003） |
| [r06-stm32-mp1-toolchain-004.md](./r06-stm32-mp1-toolchain-004.md) | 工具链命令 | stm32-mp1 | 看门狗与复位安全：运行时看门狗任务托管 | STM32MP1 工具链命令速查表：运行时看门狗任务托管（STM32MP157C-DK2 · R06-004） |
| [r06-stm32-mp1-error-001.md](./r06-stm32-mp1-error-001.md) | 错误码 | stm32-mp1 | 时钟树与定时源：时钟故障与复位标志 | STM32MP1 错误码速查表：时钟故障与复位标志（STM32MP157AAC · R06-001） |
| [r06-stm32-mp1-error-002.md](./r06-stm32-mp1-error-002.md) | 错误码 | stm32-mp1 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STM32MP1 错误码速查表：独立看门狗 IWDG 超时计算（STM32MP157A-DK1 · R06-002） |
| [r06-stm32-mp1-error-003.md](./r06-stm32-mp1-error-003.md) | 错误码 | stm32-mp1 | 调度与实时性：优先级调度与就绪队列 | STM32MP1 错误码速查表：优先级调度与就绪队列（STM32MP157C-DK2 · R06-003） |
| [r06-stm32-mp1-api-001.md](./r06-stm32-mp1-api-001.md) | API 对照 | stm32-mp1 | 时钟树与定时源：外部 32.768 kHz 晶振 | STM32MP1 API 对照速查表：外部 32.768 kHz 晶振（STM32MP157A-DK1 · R06-001） |
| [r06-stm32-mp1-api-002.md](./r06-stm32-mp1-api-002.md) | API 对照 | stm32-mp1 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STM32MP1 API 对照速查表：看门狗与 Bootloader 交接（STM32MP157C-DK2 · R06-002） |
| [r06-stm32-mp1-api-003.md](./r06-stm32-mp1-api-003.md) | API 对照 | stm32-mp1 | 调度与实时性：优先级天花板协议 | STM32MP1 API 对照速查表：优先级天花板协议（STM32MP157F-DK2 · R06-003） |
| [r06-stm32-mp1-porting-001.md](./r06-stm32-mp1-porting-001.md) | 移植/验证 | stm32-mp1 | 中断优先级与响应：GPIO 中断去抖与清除 | STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——GPIO 中断去抖与清除（STM32F2 → STM32MP1 · R06-001） |
| [r06-stm32-mp1-porting-002.md](./r06-stm32-mp1-porting-002.md) | 移植/验证 | stm32-mp1 | 时钟树与定时源：LPTIM 低功耗定时器时钟 | STM32MP1 移植/验证速查表：从 STM32WB 迁到 STM32MP1——LPTIM 低功耗定时器时钟（STM32WB → STM32MP1 · R06-002） |
| [r06-stm32-u0-u5-pinout-001.md](./r06-stm32-u0-u5-pinout-001.md) | 引脚映射 | stm32-u0-u5 | 调度与实时性：优先级调度与就绪队列 | STM32U0 引脚映射速查表：优先级调度与就绪队列（STM32U083RCT6 · R06-001） |
| [r06-stm32-u0-u5-pinout-002.md](./r06-stm32-u0-u5-pinout-002.md) | 引脚映射 | stm32-u0-u5 | RTOS 内核与并发：任务栈大小与高水位线 | STM32U5 引脚映射速查表：任务栈大小与高水位线（STM32U545CET6 · R06-002） |
| [r06-stm32-u0-u5-pinout-003.md](./r06-stm32-u0-u5-pinout-003.md) | 引脚映射 | stm32-u0-u5 | 中断优先级与响应：中断嵌套与 BASEPRI 屏蔽 | STM32U5 引脚映射速查表：中断嵌套与 BASEPRI 屏蔽（STM32U575ZIT6 · R06-003） |
| [r06-stm32-u0-u5-pinout-004.md](./r06-stm32-u0-u5-pinout-004.md) | 引脚映射 | stm32-u0-u5 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | STM32U5 引脚映射速查表：RTC 时钟源 LSE 与 LSI 校准（STM32U599J-DK · R06-004） |
| [r06-stm32-u0-u5-pinout-005.md](./r06-stm32-u0-u5-pinout-005.md) | 引脚映射 | stm32-u0-u5 | 看门狗与复位安全：看门狗复位标志与原因 | STM32U5 引脚映射速查表：看门狗复位标志与原因（Nucleo-U575ZI-Q · R06-005） |
| [r06-stm32-u0-u5-pinout-006.md](./r06-stm32-u0-u5-pinout-006.md) | 引脚映射 | stm32-u0-u5 | 调度与实时性：CPU 负载与空闲任务统计 | STM32U0 引脚映射速查表：CPU 负载与空闲任务统计（STM32U083RCT6 · R06-006） |
| [r06-stm32-u0-u5-pinout-007.md](./r06-stm32-u0-u5-pinout-007.md) | 引脚映射 | stm32-u0-u5 | RTOS 内核与并发：事件组与多任务同步 | STM32U5 引脚映射速查表：事件组与多任务同步（STM32U545CET6 · R06-007） |
| [r06-stm32-u0-u5-periph-001.md](./r06-stm32-u0-u5-periph-001.md) | 外设/寄存器 | stm32-u0-u5 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | STM32U5 外设/寄存器速查表：Tickless Idle 低功耗节拍（STM32U545CET6 · R06-001） |
| [r06-stm32-u0-u5-periph-002.md](./r06-stm32-u0-u5-periph-002.md) | 外设/寄存器 | stm32-u0-u5 | 中断优先级与响应：中断亲和性与多核分发 | STM32U5 外设/寄存器速查表：中断亲和性与多核分发（STM32U575ZIT6 · R06-002） |
| [r06-stm32-u0-u5-periph-003.md](./r06-stm32-u0-u5-periph-003.md) | 外设/寄存器 | stm32-u0-u5 | 时钟树与定时源：时钟门控与外设使能 | STM32U5 外设/寄存器速查表：时钟门控与外设使能（STM32U599J-DK · R06-003） |
| [r06-stm32-u0-u5-periph-004.md](./r06-stm32-u0-u5-periph-004.md) | 外设/寄存器 | stm32-u0-u5 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | STM32U5 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（Nucleo-U575ZI-Q · R06-004） |
| [r06-stm32-u0-u5-periph-005.md](./r06-stm32-u0-u5-periph-005.md) | 外设/寄存器 | stm32-u0-u5 | 调度与实时性：优先级与周期实验方法 | STM32U0 外设/寄存器速查表：优先级与周期实验方法（STM32U083RCT6 · R06-005） |
| [r06-stm32-u0-u5-periph-006.md](./r06-stm32-u0-u5-periph-006.md) | 外设/寄存器 | stm32-u0-u5 | RTOS 内核与并发：前后台状态机与静态任务模型对照 | STM32U5 外设/寄存器速查表：前后台状态机与静态任务模型对照（STM32U545CET6 · R06-006） |
| [r06-stm32-u0-u5-periph-007.md](./r06-stm32-u0-u5-periph-007.md) | 外设/寄存器 | stm32-u0-u5 | 中断优先级与响应：共享中断与中断风暴 | STM32U5 外设/寄存器速查表：共享中断与中断风暴（STM32U575ZIT6 · R06-007） |
| [r06-stm32-u0-u5-wiring-001.md](./r06-stm32-u0-u5-wiring-001.md) | 模块接线 | stm32-u0-u5 | 中断优先级与响应：按键中断与任务通知 | STM32U5 模块接线速查表：按键中断与任务通知（STM32U575ZIT6 · R06-001） |
| [r06-stm32-u0-u5-wiring-002.md](./r06-stm32-u0-u5-wiring-002.md) | 模块接线 | stm32-u0-u5 | 时钟树与定时源：时钟故障与复位标志 | STM32U5 模块接线速查表：时钟故障与复位标志（STM32U599J-DK · R06-002） |
| [r06-stm32-u0-u5-wiring-003.md](./r06-stm32-u0-u5-wiring-003.md) | 模块接线 | stm32-u0-u5 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STM32U5 模块接线速查表：独立看门狗 IWDG 超时计算（Nucleo-U575ZI-Q · R06-003） |
| [r06-stm32-u0-u5-wiring-004.md](./r06-stm32-u0-u5-wiring-004.md) | 模块接线 | stm32-u0-u5 | 调度与实时性：优先级调度与就绪队列 | STM32U0 模块接线速查表：优先级调度与就绪队列（STM32U083RCT6 · R06-004） |
| [r06-stm32-u0-u5-toolchain-001.md](./r06-stm32-u0-u5-toolchain-001.md) | 工具链命令 | stm32-u0-u5 | 看门狗与复位安全：低优先级任务喂狗风险 | STM32U5 工具链命令速查表：低优先级任务喂狗风险（STM32U599J-DK · R06-001） |
| [r06-stm32-u0-u5-toolchain-002.md](./r06-stm32-u0-u5-toolchain-002.md) | 工具链命令 | stm32-u0-u5 | 调度与实时性：协同式调度与状态机 | STM32U5 工具链命令速查表：协同式调度与状态机（Nucleo-U575ZI-Q · R06-002） |
| [r06-stm32-u0-u5-toolchain-003.md](./r06-stm32-u0-u5-toolchain-003.md) | 工具链命令 | stm32-u0-u5 | RTOS 内核与并发：软件定时器与定时器服务任务 | STM32U0 工具链命令速查表：软件定时器与定时器服务任务（STM32U083RCT6 · R06-003） |
| [r06-stm32-u0-u5-toolchain-004.md](./r06-stm32-u0-u5-toolchain-004.md) | 工具链命令 | stm32-u0-u5 | 中断优先级与响应：RTOS 中断优先级上限 | STM32U5 工具链命令速查表：RTOS 中断优先级上限（STM32U545CET6 · R06-004） |
| [r06-stm32-u0-u5-toolchain-005.md](./r06-stm32-u0-u5-toolchain-005.md) | 工具链命令 | stm32-u0-u5 | 时钟树与定时源：低功耗模式时钟切换 | STM32U5 工具链命令速查表：低功耗模式时钟切换（STM32U575ZIT6 · R06-005） |
| [r06-stm32-u0-u5-error-001.md](./r06-stm32-u0-u5-error-001.md) | 错误码 | stm32-u0-u5 | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | STM32U5 错误码速查表：AHB 与 APB 分频及定时器时钟（Nucleo-U575ZI-Q · R06-001） |
| [r06-stm32-u0-u5-error-002.md](./r06-stm32-u0-u5-error-002.md) | 错误码 | stm32-u0-u5 | 看门狗与复位安全：中断看门狗 IWDT | STM32U0 错误码速查表：中断看门狗 IWDT（STM32U083RCT6 · R06-002） |
| [r06-stm32-u0-u5-error-003.md](./r06-stm32-u0-u5-error-003.md) | 错误码 | stm32-u0-u5 | 调度与实时性：优先级反转与继承 | STM32U5 错误码速查表：优先级反转与继承（STM32U545CET6 · R06-003） |
| [r06-stm32-u0-u5-error-004.md](./r06-stm32-u0-u5-error-004.md) | 错误码 | stm32-u0-u5 | RTOS 内核与并发：互斥量与优先级继承 | STM32U5 错误码速查表：互斥量与优先级继承（STM32U575ZIT6 · R06-004） |
| [r06-stm32-u0-u5-api-001.md](./r06-stm32-u0-u5-api-001.md) | API 对照 | stm32-u0-u5 | 中断优先级与响应：DMA 完成中断与半传输 | STM32U0 API 对照速查表：DMA 完成中断与半传输（STM32U083RCT6 · R06-001） |
| [r06-stm32-u0-u5-api-002.md](./r06-stm32-u0-u5-api-002.md) | API 对照 | stm32-u0-u5 | 时钟树与定时源：定时器时钟与 PWM 频率 | STM32U5 API 对照速查表：定时器时钟与 PWM 频率（STM32U545CET6 · R06-002） |
| [r06-stm32-u0-u5-api-003.md](./r06-stm32-u0-u5-api-003.md) | API 对照 | stm32-u0-u5 | 看门狗与复位安全：看门狗熔丝与选项字节 | STM32U5 API 对照速查表：看门狗熔丝与选项字节（STM32U575ZIT6 · R06-003） |
| [r06-stm32-u0-u5-api-004.md](./r06-stm32-u0-u5-api-004.md) | API 对照 | stm32-u0-u5 | 调度与实时性：抢占式调度与时间片 | STM32U5 API 对照速查表：抢占式调度与时间片（STM32U599J-DK · R06-004） |
| [r06-stm32-u0-u5-api-005.md](./r06-stm32-u0-u5-api-005.md) | API 对照 | stm32-u0-u5 | RTOS 内核与并发：静态创建任务与内存预算 | STM32U5 API 对照速查表：静态创建任务与内存预算（Nucleo-U575ZI-Q · R06-005） |
| [r06-stm32-u0-u5-porting-001.md](./r06-stm32-u0-u5-porting-001.md) | 移植/验证 | stm32-u0-u5 | RTOS 内核与并发：单核任务优先级与抢占配置 | STM32U5 移植/验证速查表：从 STM32WB 迁到 STM32U5——单核任务优先级与抢占配置（STM32WB → STM32U5 · R06-001） |
| [r06-stm32-u0-u5-porting-002.md](./r06-stm32-u0-u5-porting-002.md) | 移植/验证 | stm32-u0-u5 | 中断优先级与响应：GIC 中断分发与亲和 | STM32U5 移植/验证速查表：从 STM32F1 迁到 STM32U5——GIC 中断分发与亲和（STM32F1 → STM32U5 · R06-002） |
| [r06-stm32-u0-u5-porting-003.md](./r06-stm32-u0-u5-porting-003.md) | 移植/验证 | stm32-u0-u5 | 时钟树与定时源：时钟档位与 Stop/Standby 功耗权衡 | STM32U5 移植/验证速查表：从 STM32H5 迁到 STM32U5——时钟档位与 Stop/Standby 功耗权衡（STM32H5 → STM32U5 · R06-003） |
| [r06-stm32-wb-wl-pinout-001.md](./r06-stm32-wb-wl-pinout-001.md) | 引脚映射 | stm32-wb-wl | RTOS 内核与并发：互斥量与优先级继承 | STM32WB 引脚映射速查表：互斥量与优先级继承（STM32WB55RGV6 · R06-001） |
| [r06-stm32-wb-wl-pinout-002.md](./r06-stm32-wb-wl-pinout-002.md) | 引脚映射 | stm32-wb-wl | 中断优先级与响应：EXTI 线映射与触发沿 | STM32WB 引脚映射速查表：EXTI 线映射与触发沿（STM32WB55CGU6 · R06-002） |
| [r06-stm32-wb-wl-pinout-003.md](./r06-stm32-wb-wl-pinout-003.md) | 引脚映射 | stm32-wb-wl | 时钟树与定时源：MCO 时钟输出与测量 | STM32WB 引脚映射速查表：MCO 时钟输出与测量（Nucleo-WB55RG · R06-003） |
| [r06-stm32-wb-wl-pinout-004.md](./r06-stm32-wb-wl-pinout-004.md) | 引脚映射 | stm32-wb-wl | 看门狗与复位安全：低优先级任务喂狗风险 | STM32WL 引脚映射速查表：低优先级任务喂狗风险（STM32WL55JCI6 · R06-004） |
| [r06-stm32-wb-wl-pinout-005.md](./r06-stm32-wb-wl-pinout-005.md) | 引脚映射 | stm32-wb-wl | 调度与实时性：协同式调度与状态机 | STM32WL 引脚映射速查表：协同式调度与状态机（STM32WL55JCI7 · R06-005） |
| [r06-stm32-wb-wl-pinout-006.md](./r06-stm32-wb-wl-pinout-006.md) | 引脚映射 | stm32-wb-wl | RTOS 内核与并发：软件定时器与定时器服务任务 | STM32WB 引脚映射速查表：软件定时器与定时器服务任务（STM32WB55RGV6 · R06-006） |
| [r06-stm32-wb-wl-pinout-007.md](./r06-stm32-wb-wl-pinout-007.md) | 引脚映射 | stm32-wb-wl | 中断优先级与响应：RTOS 中断优先级上限 | STM32WB 引脚映射速查表：RTOS 中断优先级上限（STM32WB55CGU6 · R06-007） |
| [r06-stm32-wb-wl-periph-001.md](./r06-stm32-wb-wl-periph-001.md) | 外设/寄存器 | stm32-wb-wl | 中断优先级与响应：GIC 中断分发与亲和 | STM32WB 外设/寄存器速查表：GIC 中断分发与亲和（STM32WB55CGU6 · R06-001） |
| [r06-stm32-wb-wl-periph-002.md](./r06-stm32-wb-wl-periph-002.md) | 外设/寄存器 | stm32-wb-wl | 时钟树与定时源：时钟档位与 Stop/Standby 功耗权衡 | STM32WB 外设/寄存器速查表：时钟档位与 Stop/Standby 功耗权衡（Nucleo-WB55RG · R06-002） |
| [r06-stm32-wb-wl-periph-003.md](./r06-stm32-wb-wl-periph-003.md) | 外设/寄存器 | stm32-wb-wl | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | STM32WL 外设/寄存器速查表：8051 WDT_CONTR 喂狗（STM32WL55JCI6 · R06-003） |
| [r06-stm32-wb-wl-periph-004.md](./r06-stm32-wb-wl-periph-004.md) | 外设/寄存器 | stm32-wb-wl | 调度与实时性：中断优先级与负载分配 | STM32WL 外设/寄存器速查表：中断优先级与负载分配（STM32WL55JCI7 · R06-004） |
| [r06-stm32-wb-wl-periph-005.md](./r06-stm32-wb-wl-periph-005.md) | 外设/寄存器 | stm32-wb-wl | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | STM32WB 外设/寄存器速查表：RTOS 启动顺序与调度器启动（STM32WB55RGV6 · R06-005） |
| [r06-stm32-wb-wl-periph-006.md](./r06-stm32-wb-wl-periph-006.md) | 外设/寄存器 | stm32-wb-wl | 中断优先级与响应：串口接收中断与环形缓冲 | STM32WB 外设/寄存器速查表：串口接收中断与环形缓冲（STM32WB55CGU6 · R06-006） |
| [r06-stm32-wb-wl-periph-007.md](./r06-stm32-wb-wl-periph-007.md) | 外设/寄存器 | stm32-wb-wl | 时钟树与定时源：内部 RC 时钟校准 | STM32WB 外设/寄存器速查表：内部 RC 时钟校准（Nucleo-WB55RG · R06-007） |
| [r06-stm32-wb-wl-wiring-001.md](./r06-stm32-wb-wl-wiring-001.md) | 模块接线 | stm32-wb-wl | 调度与实时性：截止时间调度与可调度性分析 | STM32WB 模块接线速查表：截止时间调度与可调度性分析（Nucleo-WB55RG · R06-001） |
| [r06-stm32-wb-wl-wiring-002.md](./r06-stm32-wb-wl-wiring-002.md) | 模块接线 | stm32-wb-wl | RTOS 内核与并发：ISR 到任务的延迟处理 | STM32WL 模块接线速查表：ISR 到任务的延迟处理（STM32WL55JCI6 · R06-002） |
| [r06-stm32-wb-wl-wiring-003.md](./r06-stm32-wb-wl-wiring-003.md) | 模块接线 | stm32-wb-wl | 中断优先级与响应：看门狗与唤醒中断 | STM32WL 模块接线速查表：看门狗与唤醒中断（STM32WL55JCI7 · R06-003） |
| [r06-stm32-wb-wl-wiring-004.md](./r06-stm32-wb-wl-wiring-004.md) | 模块接线 | stm32-wb-wl | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | STM32WB 模块接线速查表：时钟精度与 RTOS tick 漂移（STM32WB55RGV6 · R06-004） |
| [r06-stm32-wb-wl-toolchain-001.md](./r06-stm32-wb-wl-toolchain-001.md) | 工具链命令 | stm32-wb-wl | 时钟树与定时源：定时器时钟与 PWM 频率 | STM32WL 工具链命令速查表：定时器时钟与 PWM 频率（STM32WL55JCI6 · R06-001） |
| [r06-stm32-wb-wl-toolchain-002.md](./r06-stm32-wb-wl-toolchain-002.md) | 工具链命令 | stm32-wb-wl | 看门狗与复位安全：看门狗熔丝与选项字节 | STM32WL 工具链命令速查表：看门狗熔丝与选项字节（STM32WL55JCI7 · R06-002） |
| [r06-stm32-wb-wl-toolchain-003.md](./r06-stm32-wb-wl-toolchain-003.md) | 工具链命令 | stm32-wb-wl | 调度与实时性：抢占式调度与时间片 | STM32WB 工具链命令速查表：抢占式调度与时间片（STM32WB55RGV6 · R06-003） |
| [r06-stm32-wb-wl-toolchain-004.md](./r06-stm32-wb-wl-toolchain-004.md) | 工具链命令 | stm32-wb-wl | RTOS 内核与并发：静态创建任务与内存预算 | STM32WB 工具链命令速查表：静态创建任务与内存预算（STM32WB55CGU6 · R06-004） |
| [r06-stm32-wb-wl-toolchain-005.md](./r06-stm32-wb-wl-toolchain-005.md) | 工具链命令 | stm32-wb-wl | 中断优先级与响应：中断延迟测量与抖动 | STM32WB 工具链命令速查表：中断延迟测量与抖动（Nucleo-WB55RG · R06-005） |
| [r06-stm32-wb-wl-toolchain-006.md](./r06-stm32-wb-wl-toolchain-006.md) | 工具链命令 | stm32-wb-wl | 时钟树与定时源：SysTick 时钟源与重载值 | STM32WL 工具链命令速查表：SysTick 时钟源与重载值（STM32WL55JCI6 · R06-006） |
| [r06-stm32-wb-wl-error-001.md](./r06-stm32-wb-wl-error-001.md) | 错误码 | stm32-wb-wl | 中断优先级与响应：EXTI 线映射与触发沿 | STM32WL 错误码速查表：EXTI 线映射与触发沿（STM32WL55JCI7 · R06-001） |
| [r06-stm32-wb-wl-error-002.md](./r06-stm32-wb-wl-error-002.md) | 错误码 | stm32-wb-wl | 时钟树与定时源：MCO 时钟输出与测量 | STM32WB 错误码速查表：MCO 时钟输出与测量（STM32WB55RGV6 · R06-002） |
| [r06-stm32-wb-wl-error-003.md](./r06-stm32-wb-wl-error-003.md) | 错误码 | stm32-wb-wl | 看门狗与复位安全：低优先级任务喂狗风险 | STM32WB 错误码速查表：低优先级任务喂狗风险（STM32WB55CGU6 · R06-003） |
| [r06-stm32-wb-wl-error-004.md](./r06-stm32-wb-wl-error-004.md) | 错误码 | stm32-wb-wl | 调度与实时性：协同式调度与状态机 | STM32WB 错误码速查表：协同式调度与状态机（Nucleo-WB55RG · R06-004） |
| [r06-stm32-wb-wl-api-001.md](./r06-stm32-wb-wl-api-001.md) | API 对照 | stm32-wb-wl | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | STM32WB API 对照速查表：任务看门狗 TWDT 与喂狗（STM32WB55RGV6 · R06-001） |
| [r06-stm32-wb-wl-api-002.md](./r06-stm32-wb-wl-api-002.md) | API 对照 | stm32-wb-wl | 调度与实时性：最早截止优先 EDF | STM32WB API 对照速查表：最早截止优先 EDF（STM32WB55CGU6 · R06-002） |
| [r06-stm32-wb-wl-api-003.md](./r06-stm32-wb-wl-api-003.md) | API 对照 | stm32-wb-wl | RTOS 内核与并发：二值信号量与计数信号量 | STM32WB API 对照速查表：二值信号量与计数信号量（Nucleo-WB55RG · R06-003） |
| [r06-stm32-wb-wl-api-004.md](./r06-stm32-wb-wl-api-004.md) | API 对照 | stm32-wb-wl | 中断优先级与响应：向量表重定位与 Bootloader | STM32WL API 对照速查表：向量表重定位与 Bootloader（STM32WL55JCI6 · R06-004） |
| [r06-stm32-wb-wl-porting-001.md](./r06-stm32-wb-wl-porting-001.md) | 移植/验证 | stm32-wb-wl | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | STM32WB 移植/验证速查表：从 STM32H5 迁到 STM32WB——FreeRTOS 队列与信号量对照（STM32H5 → STM32WB · R06-001） |
| [r06-stm32-wb-wl-porting-002.md](./r06-stm32-wb-wl-porting-002.md) | 移植/验证 | stm32-wb-wl | 中断优先级与响应：中断优先级反转与屏蔽 | STM32WB 移植/验证速查表：从 STM32G0 迁到 STM32WB——中断优先级反转与屏蔽（STM32G0 → STM32WB · R06-002） |
| [r06-stm32-wb-wl-porting-003.md](./r06-stm32-wb-wl-porting-003.md) | 移植/验证 | stm32-wb-wl | 时钟树与定时源：RTC 日历与闹钟唤醒 | STM32WL 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32WL——RTC 日历与闹钟唤醒（STM32L4/L4+ → STM32WL · R06-003） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 700 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 18 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 141 |
| EEPROM/NVS 配置存储（`eeprom`） | 138 |
| OTA/DFU/IAP 固件升级（`ota`） | 145 |
| 分区表与启动布局（`partition`） | 142 |
| 文件系统与掉电一致性（`filesystem`） | 134 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| stm32-f0 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f1 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 6、API 对照 7、移植/验证 4 |
| stm32-f2 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-f3 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f4 | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 8、移植/验证 5 |
| stm32-f7 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-g0 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |
| stm32-g4 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 7、API 对照 6、移植/验证 4 |
| stm32-h5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-h7 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 6、工具链命令 8、错误码 7、API 对照 7、移植/验证 5 |
| stm32-l0 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-l1 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-l4 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-l5 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-u0-u5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-wb-wl | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 6、错误码 4、API 对照 4、移植/验证 3 |
| stm32-mp1 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 4、错误码 3、API 对照 3、移植/验证 2 |
| stm32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 4、工具链命令 4、错误码 4、API 对照 4、移植/验证 2 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-stm32-cross-pinout-001.md](./r07-stm32-cross-pinout-001.md) | 引脚映射 | stm32-cross | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F1 ↔ STM32F4 · R07-001） |
| [r07-stm32-cross-pinout-002.md](./r07-stm32-cross-pinout-002.md) | 引脚映射 | stm32-cross | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F1 ↔ STM32G4 · R07-002） |
| [r07-stm32-cross-pinout-003.md](./r07-stm32-cross-pinout-003.md) | 引脚映射 | stm32-cross | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：A/B 双分区 OTA（STM32F1 ↔ STM32H7 · R07-003） |
| [r07-stm32-cross-pinout-004.md](./r07-stm32-cross-pinout-004.md) | 引脚映射 | stm32-cross | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F1 ↔ STM32L4/L4+ · R07-004） |
| [r07-stm32-cross-pinout-005.md](./r07-stm32-cross-pinout-005.md) | 引脚映射 | stm32-cross | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32 跨系列｜STM32F1 ↔ STM32G0 引脚映射速查表：LittleFS 挂载与恢复（STM32F1 ↔ STM32G0 · R07-005） |
| [r07-stm32-cross-pinout-006.md](./r07-stm32-cross-pinout-006.md) | 引脚映射 | stm32-cross | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：QSPI 四线模式与模式位（STM32F4 ↔ STM32G4 · R07-006） |
| [r07-stm32-cross-periph-001.md](./r07-stm32-cross-periph-001.md) | 外设/寄存器 | stm32-cross | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：USB DFU 升级（STM32F1 ↔ STM32H7 · R07-001） |
| [r07-stm32-cross-periph-002.md](./r07-stm32-cross-periph-002.md) | 外设/寄存器 | stm32-cross | 分区表与启动布局：启动标志与 A/B 槽位 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F1 ↔ STM32L4/L4+ · R07-002） |
| [r07-stm32-cross-periph-003.md](./r07-stm32-cross-periph-003.md) | 外设/寄存器 | stm32-cross | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：外置 Flash 只读镜像（STM32F1 ↔ STM32G0 · R07-003） |
| [r07-stm32-cross-periph-004.md](./r07-stm32-cross-periph-004.md) | 外设/寄存器 | stm32-cross | Flash 读写与擦除：写保护与状态寄存器 | STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：写保护与状态寄存器（STM32F4 ↔ STM32G4 · R07-004） |
| [r07-stm32-cross-periph-005.md](./r07-stm32-cross-periph-005.md) | 外设/寄存器 | stm32-cross | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F4 ↔ STM32H7 · R07-005） |
| [r07-stm32-cross-periph-006.md](./r07-stm32-cross-periph-006.md) | 外设/寄存器 | stm32-cross | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：UART IAP 升级（STM32F4 ↔ STM32L4/L4+ · R07-006） |
| [r07-stm32-cross-wiring-001.md](./r07-stm32-cross-wiring-001.md) | 模块接线 | stm32-cross | 文件系统与掉电一致性：临时文件写后替换 | STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：临时文件写后替换（STM32F1 ↔ STM32G0 · R07-001） |
| [r07-stm32-cross-wiring-002.md](./r07-stm32-cross-wiring-002.md) | 模块接线 | stm32-cross | Flash 读写与擦除：双 Bank 交换与回滚 | STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：双 Bank 交换与回滚（STM32F4 ↔ STM32G4 · R07-002） |
| [r07-stm32-cross-wiring-003.md](./r07-stm32-cross-wiring-003.md) | 模块接线 | stm32-cross | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：模拟记录与垃圾回收（STM32F4 ↔ STM32H7 · R07-003） |
| [r07-stm32-cross-wiring-004.md](./r07-stm32-cross-wiring-004.md) | 模块接线 | stm32-cross | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：USB DFU 升级（STM32F4 ↔ STM32L4/L4+ · R07-004） |
| [r07-stm32-cross-toolchain-001.md](./r07-stm32-cross-toolchain-001.md) | 工具链命令 | stm32-cross | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：EEPROM 模拟写入策略（STM32F4 ↔ STM32H7 · R07-001） |
| [r07-stm32-cross-toolchain-002.md](./r07-stm32-cross-toolchain-002.md) | 工具链命令 | stm32-cross | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（STM32F4 ↔ STM32L4/L4+ · R07-002） |
| [r07-stm32-cross-toolchain-003.md](./r07-stm32-cross-toolchain-003.md) | 工具链命令 | stm32-cross | 分区表与启动布局：参数页双备份 | STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：参数页双备份（STM32F4 ↔ STM32G0 · R07-003） |
| [r07-stm32-cross-toolchain-004.md](./r07-stm32-cross-toolchain-004.md) | 工具链命令 | stm32-cross | 文件系统与掉电一致性：初始化失败排查 | STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：初始化失败排查（STM32G4 ↔ STM32H7 · R07-004） |
| [r07-stm32-cross-error-001.md](./r07-stm32-cross-error-001.md) | 错误码 | stm32-cross | 分区表与启动布局：分区标签命名 | STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：分区标签命名（STM32F4 ↔ STM32G0 · R07-001） |
| [r07-stm32-cross-error-002.md](./r07-stm32-cross-error-002.md) | 错误码 | stm32-cross | 文件系统与掉电一致性：磨损均衡与块分配 | STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：磨损均衡与块分配（STM32G4 ↔ STM32H7 · R07-002） |
| [r07-stm32-cross-error-003.md](./r07-stm32-cross-error-003.md) | 错误码 | stm32-cross | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令（STM32G4 ↔ STM32L4/L4+ · R07-003） |
| [r07-stm32-cross-error-004.md](./r07-stm32-cross-error-004.md) | 错误码 | stm32-cross | EEPROM/NVS 配置存储：配置版本迁移 | STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：配置版本迁移（STM32G4 ↔ STM32G0 · R07-004） |
| [r07-stm32-cross-api-001.md](./r07-stm32-cross-api-001.md) | API 对照 | stm32-cross | Flash 读写与擦除：Flash 寿命与数据保持 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：Flash 寿命与数据保持（STM32G4 ↔ STM32L4/L4+ · R07-001） |
| [r07-stm32-cross-api-002.md](./r07-stm32-cross-api-002.md) | API 对照 | stm32-cross | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：配置区对齐与填充（STM32G4 ↔ STM32G0 · R07-002） |
| [r07-stm32-cross-api-003.md](./r07-stm32-cross-api-003.md) | API 对照 | stm32-cross | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：升级日志与上报（STM32H7 ↔ STM32L4/L4+ · R07-003） |
| [r07-stm32-cross-api-004.md](./r07-stm32-cross-api-004.md) | API 对照 | stm32-cross | 分区表与启动布局：FATFS 分区对齐 | STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：FATFS 分区对齐（STM32H7 ↔ STM32G0 · R07-004） |
| [r07-stm32-cross-porting-001.md](./r07-stm32-cross-porting-001.md) | 移植/验证 | stm32-cross | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——密文固件与解密（R07-001） |
| [r07-stm32-cross-porting-002.md](./r07-stm32-cross-porting-002.md) | 移植/验证 | stm32-cross | 分区表与启动布局：分区表与链接脚本 | STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——分区表与链接脚本（R07-002） |
| [r07-stm32-f0-pinout-001.md](./r07-stm32-f0-pinout-001.md) | 引脚映射 | stm32-f0 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32F0 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F030F4P6 · R07-001） |
| [r07-stm32-f0-pinout-002.md](./r07-stm32-f0-pinout-002.md) | 引脚映射 | stm32-f0 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32F0 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F030C8T6 · R07-002） |
| [r07-stm32-f0-pinout-003.md](./r07-stm32-f0-pinout-003.md) | 引脚映射 | stm32-f0 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32F0 引脚映射速查表：A/B 双分区 OTA（STM32F072CBT6 · R07-003） |
| [r07-stm32-f0-pinout-004.md](./r07-stm32-f0-pinout-004.md) | 引脚映射 | stm32-f0 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32F0 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-F030R8 · R07-004） |
| [r07-stm32-f0-pinout-005.md](./r07-stm32-f0-pinout-005.md) | 引脚映射 | stm32-f0 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32F0 引脚映射速查表：LittleFS 挂载与恢复（STM32F070F6P6 · R07-005） |
| [r07-stm32-f0-pinout-006.md](./r07-stm32-f0-pinout-006.md) | 引脚映射 | stm32-f0 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32F0 引脚映射速查表：QSPI 四线模式与模式位（STM32F030F4P6 · R07-006） |
| [r07-stm32-f0-pinout-007.md](./r07-stm32-f0-pinout-007.md) | 引脚映射 | stm32-f0 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32F0 引脚映射速查表：ACK 轮询与超时（STM32F030C8T6 · R07-007） |
| [r07-stm32-f0-periph-001.md](./r07-stm32-f0-periph-001.md) | 外设/寄存器 | stm32-f0 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F0 外设/寄存器速查表：USB DFU 升级（STM32F030C8T6 · R07-001） |
| [r07-stm32-f0-periph-002.md](./r07-stm32-f0-periph-002.md) | 外设/寄存器 | stm32-f0 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32F0 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F072CBT6 · R07-002） |
| [r07-stm32-f0-periph-003.md](./r07-stm32-f0-periph-003.md) | 外设/寄存器 | stm32-f0 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32F0 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-F030R8 · R07-003） |
| [r07-stm32-f0-periph-004.md](./r07-stm32-f0-periph-004.md) | 外设/寄存器 | stm32-f0 | Flash 读写与擦除：写保护与状态寄存器 | STM32F0 外设/寄存器速查表：写保护与状态寄存器（STM32F070F6P6 · R07-004） |
| [r07-stm32-f0-periph-005.md](./r07-stm32-f0-periph-005.md) | 外设/寄存器 | stm32-f0 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32F0 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F030F4P6 · R07-005） |
| [r07-stm32-f0-periph-006.md](./r07-stm32-f0-periph-006.md) | 外设/寄存器 | stm32-f0 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32F0 外设/寄存器速查表：UART IAP 升级（STM32F030C8T6 · R07-006） |
| [r07-stm32-f0-periph-007.md](./r07-stm32-f0-periph-007.md) | 外设/寄存器 | stm32-f0 | 分区表与启动布局：A/B 应用分区 | STM32F0 外设/寄存器速查表：A/B 应用分区（STM32F072CBT6 · R07-007） |
| [r07-stm32-f0-wiring-001.md](./r07-stm32-f0-wiring-001.md) | 模块接线 | stm32-f0 | 文件系统与掉电一致性：临时文件写后替换 | STM32F0 模块接线速查表：临时文件写后替换（STM32F072CBT6 · R07-001） |
| [r07-stm32-f0-wiring-002.md](./r07-stm32-f0-wiring-002.md) | 模块接线 | stm32-f0 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32F0 模块接线速查表：双 Bank 交换与回滚（Nucleo-F030R8 · R07-002） |
| [r07-stm32-f0-wiring-003.md](./r07-stm32-f0-wiring-003.md) | 模块接线 | stm32-f0 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32F0 模块接线速查表：模拟记录与垃圾回收（STM32F070F6P6 · R07-003） |
| [r07-stm32-f0-wiring-004.md](./r07-stm32-f0-wiring-004.md) | 模块接线 | stm32-f0 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F0 模块接线速查表：USB DFU 升级（STM32F030F4P6 · R07-004） |
| [r07-stm32-f0-toolchain-001.md](./r07-stm32-f0-toolchain-001.md) | 工具链命令 | stm32-f0 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32F0 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-F030R8 · R07-001） |
| [r07-stm32-f0-toolchain-002.md](./r07-stm32-f0-toolchain-002.md) | 工具链命令 | stm32-f0 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32F0 工具链命令速查表：Bootloader 自身升级（STM32F070F6P6 · R07-002） |
| [r07-stm32-f0-toolchain-003.md](./r07-stm32-f0-toolchain-003.md) | 工具链命令 | stm32-f0 | 分区表与启动布局：参数页双备份 | STM32F0 工具链命令速查表：参数页双备份（STM32F030F4P6 · R07-003） |
| [r07-stm32-f0-toolchain-004.md](./r07-stm32-f0-toolchain-004.md) | 工具链命令 | stm32-f0 | 文件系统与掉电一致性：初始化失败排查 | STM32F0 工具链命令速查表：初始化失败排查（STM32F030C8T6 · R07-004） |
| [r07-stm32-f0-toolchain-005.md](./r07-stm32-f0-toolchain-005.md) | 工具链命令 | stm32-f0 | Flash 读写与擦除：SPI 时序与上拉 | STM32F0 工具链命令速查表：SPI 时序与上拉（STM32F072CBT6 · R07-005） |
| [r07-stm32-f0-error-001.md](./r07-stm32-f0-error-001.md) | 错误码 | stm32-f0 | 分区表与启动布局：分区标签命名 | STM32F0 错误码速查表：分区标签命名（STM32F070F6P6 · R07-001） |
| [r07-stm32-f0-error-002.md](./r07-stm32-f0-error-002.md) | 错误码 | stm32-f0 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32F0 错误码速查表：磨损均衡与块分配（STM32F030F4P6 · R07-002） |
| [r07-stm32-f0-error-003.md](./r07-stm32-f0-error-003.md) | 错误码 | stm32-f0 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32F0 错误码速查表：容量识别与 0x9F 命令（STM32F030C8T6 · R07-003） |
| [r07-stm32-f0-error-004.md](./r07-stm32-f0-error-004.md) | 错误码 | stm32-f0 | EEPROM/NVS 配置存储：配置版本迁移 | STM32F0 错误码速查表：配置版本迁移（STM32F072CBT6 · R07-004） |
| [r07-stm32-f0-error-005.md](./r07-stm32-f0-error-005.md) | 错误码 | stm32-f0 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32F0 错误码速查表：升级前后配置保留（Nucleo-F030R8 · R07-005） |
| [r07-stm32-f0-api-001.md](./r07-stm32-f0-api-001.md) | API 对照 | stm32-f0 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32F0 API 对照速查表：Flash 寿命与数据保持（STM32F030F4P6 · R07-001） |
| [r07-stm32-f0-api-002.md](./r07-stm32-f0-api-002.md) | API 对照 | stm32-f0 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32F0 API 对照速查表：配置区对齐与填充（STM32F030C8T6 · R07-002） |
| [r07-stm32-f0-api-003.md](./r07-stm32-f0-api-003.md) | API 对照 | stm32-f0 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32F0 API 对照速查表：升级日志与上报（STM32F072CBT6 · R07-003） |
| [r07-stm32-f0-api-004.md](./r07-stm32-f0-api-004.md) | API 对照 | stm32-f0 | 分区表与启动布局：FATFS 分区对齐 | STM32F0 API 对照速查表：FATFS 分区对齐（Nucleo-F030R8 · R07-004） |
| [r07-stm32-f0-porting-001.md](./r07-stm32-f0-porting-001.md) | 移植/验证 | stm32-f0 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32F0 移植/验证速查表：从 STM32L0 迁到 STM32F0——密文固件与解密（STM32L0 → STM32F0 · R07-001） |
| [r07-stm32-f0-porting-002.md](./r07-stm32-f0-porting-002.md) | 移植/验证 | stm32-f0 | 分区表与启动布局：分区表与链接脚本 | STM32F0 移植/验证速查表：从 STM32H7 迁到 STM32F0——分区表与链接脚本（STM32H7 → STM32F0 · R07-002） |
| [r07-stm32-f0-porting-003.md](./r07-stm32-f0-porting-003.md) | 移植/验证 | stm32-f0 | 文件系统与掉电一致性：分区格式化 | STM32F0 移植/验证速查表：从 STM32G4 迁到 STM32F0——分区格式化（STM32G4 → STM32F0 · R07-003） |
| [r07-stm32-f1-pinout-001.md](./r07-stm32-f1-pinout-001.md) | 引脚映射 | stm32-f1 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32F1 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F103C8T6 · R07-001） |
| [r07-stm32-f1-pinout-002.md](./r07-stm32-f1-pinout-002.md) | 引脚映射 | stm32-f1 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32F1 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F103RBT6 · R07-002） |
| [r07-stm32-f1-pinout-003.md](./r07-stm32-f1-pinout-003.md) | 引脚映射 | stm32-f1 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32F1 引脚映射速查表：A/B 双分区 OTA（STM32F103ZET6 · R07-003） |
| [r07-stm32-f1-pinout-004.md](./r07-stm32-f1-pinout-004.md) | 引脚映射 | stm32-f1 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32F1 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Blue Pill F103C8T6 · R07-004） |
| [r07-stm32-f1-pinout-005.md](./r07-stm32-f1-pinout-005.md) | 引脚映射 | stm32-f1 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32F1 引脚映射速查表：LittleFS 挂载与恢复（Nucleo-F103RB · R07-005） |
| [r07-stm32-f1-pinout-006.md](./r07-stm32-f1-pinout-006.md) | 引脚映射 | stm32-f1 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32F1 引脚映射速查表：QSPI 四线模式与模式位（STM32F103C8T6 · R07-006） |
| [r07-stm32-f1-pinout-007.md](./r07-stm32-f1-pinout-007.md) | 引脚映射 | stm32-f1 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32F1 引脚映射速查表：ACK 轮询与超时（STM32F103RBT6 · R07-007） |
| [r07-stm32-f1-pinout-008.md](./r07-stm32-f1-pinout-008.md) | 引脚映射 | stm32-f1 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STM32F1 引脚映射速查表：OTA 回滚与确认标志（STM32F103ZET6 · R07-008） |
| [r07-stm32-f1-pinout-009.md](./r07-stm32-f1-pinout-009.md) | 引脚映射 | stm32-f1 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | STM32F1 引脚映射速查表：参数页/模拟 EEPROM 分区（Blue Pill F103C8T6 · R07-009） |
| [r07-stm32-f1-pinout-010.md](./r07-stm32-f1-pinout-010.md) | 引脚映射 | stm32-f1 | 文件系统与掉电一致性：FatFs 与 LittleFS 选型 | STM32F1 引脚映射速查表：FatFs 与 LittleFS 选型（Nucleo-F103RB · R07-010） |
| [r07-stm32-f1-periph-001.md](./r07-stm32-f1-periph-001.md) | 外设/寄存器 | stm32-f1 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F1 外设/寄存器速查表：USB DFU 升级（STM32F103RBT6 · R07-001） |
| [r07-stm32-f1-periph-002.md](./r07-stm32-f1-periph-002.md) | 外设/寄存器 | stm32-f1 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32F1 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F103ZET6 · R07-002） |
| [r07-stm32-f1-periph-003.md](./r07-stm32-f1-periph-003.md) | 外设/寄存器 | stm32-f1 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32F1 外设/寄存器速查表：外置 Flash 只读镜像（Blue Pill F103C8T6 · R07-003） |
| [r07-stm32-f1-periph-004.md](./r07-stm32-f1-periph-004.md) | 外设/寄存器 | stm32-f1 | Flash 读写与擦除：写保护与状态寄存器 | STM32F1 外设/寄存器速查表：写保护与状态寄存器（Nucleo-F103RB · R07-004） |
| [r07-stm32-f1-periph-005.md](./r07-stm32-f1-periph-005.md) | 外设/寄存器 | stm32-f1 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32F1 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F103C8T6 · R07-005） |
| [r07-stm32-f1-periph-006.md](./r07-stm32-f1-periph-006.md) | 外设/寄存器 | stm32-f1 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32F1 外设/寄存器速查表：UART IAP 升级（STM32F103RBT6 · R07-006） |
| [r07-stm32-f1-periph-007.md](./r07-stm32-f1-periph-007.md) | 外设/寄存器 | stm32-f1 | 分区表与启动布局：A/B 应用分区 | STM32F1 外设/寄存器速查表：A/B 应用分区（STM32F103ZET6 · R07-007） |
| [r07-stm32-f1-periph-008.md](./r07-stm32-f1-periph-008.md) | 外设/寄存器 | stm32-f1 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STM32F1 外设/寄存器速查表：外置 Flash 坏块管理（Blue Pill F103C8T6 · R07-008） |
| [r07-stm32-f1-periph-009.md](./r07-stm32-f1-periph-009.md) | 外设/寄存器 | stm32-f1 | Flash 读写与擦除：XIP 与内存映射 | STM32F1 外设/寄存器速查表：XIP 与内存映射（Nucleo-F103RB · R07-009） |
| [r07-stm32-f1-periph-010.md](./r07-stm32-f1-periph-010.md) | 外设/寄存器 | stm32-f1 | EEPROM/NVS 配置存储：EEPROM 模拟键值与记录头 | STM32F1 外设/寄存器速查表：EEPROM 模拟键值与记录头（STM32F103C8T6 · R07-010） |
| [r07-stm32-f1-wiring-001.md](./r07-stm32-f1-wiring-001.md) | 模块接线 | stm32-f1 | 文件系统与掉电一致性：临时文件写后替换 | STM32F1 模块接线速查表：临时文件写后替换（STM32F103ZET6 · R07-001） |
| [r07-stm32-f1-wiring-002.md](./r07-stm32-f1-wiring-002.md) | 模块接线 | stm32-f1 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32F1 模块接线速查表：双 Bank 交换与回滚（Blue Pill F103C8T6 · R07-002） |
| [r07-stm32-f1-wiring-003.md](./r07-stm32-f1-wiring-003.md) | 模块接线 | stm32-f1 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32F1 模块接线速查表：模拟记录与垃圾回收（Nucleo-F103RB · R07-003） |
| [r07-stm32-f1-wiring-004.md](./r07-stm32-f1-wiring-004.md) | 模块接线 | stm32-f1 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F1 模块接线速查表：USB DFU 升级（STM32F103C8T6 · R07-004） |
| [r07-stm32-f1-wiring-005.md](./r07-stm32-f1-wiring-005.md) | 模块接线 | stm32-f1 | 分区表与启动布局：链接脚本与 Flash 偏移 | STM32F1 模块接线速查表：链接脚本与 Flash 偏移（STM32F103RBT6 · R07-005） |
| [r07-stm32-f1-wiring-006.md](./r07-stm32-f1-wiring-006.md) | 模块接线 | stm32-f1 | 文件系统与掉电一致性：目录项与掉电恢复 | STM32F1 模块接线速查表：目录项与掉电恢复（STM32F103ZET6 · R07-006） |
| [r07-stm32-f1-toolchain-001.md](./r07-stm32-f1-toolchain-001.md) | 工具链命令 | stm32-f1 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32F1 工具链命令速查表：EEPROM 模拟写入策略（Blue Pill F103C8T6 · R07-001） |
| [r07-stm32-f1-toolchain-002.md](./r07-stm32-f1-toolchain-002.md) | 工具链命令 | stm32-f1 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32F1 工具链命令速查表：Bootloader 自身升级（Nucleo-F103RB · R07-002） |
| [r07-stm32-f1-toolchain-003.md](./r07-stm32-f1-toolchain-003.md) | 工具链命令 | stm32-f1 | 分区表与启动布局：参数页双备份 | STM32F1 工具链命令速查表：参数页双备份（STM32F103C8T6 · R07-003） |
| [r07-stm32-f1-toolchain-004.md](./r07-stm32-f1-toolchain-004.md) | 工具链命令 | stm32-f1 | 文件系统与掉电一致性：初始化失败排查 | STM32F1 工具链命令速查表：初始化失败排查（STM32F103RBT6 · R07-004） |
| [r07-stm32-f1-toolchain-005.md](./r07-stm32-f1-toolchain-005.md) | 工具链命令 | stm32-f1 | Flash 读写与擦除：SPI 时序与上拉 | STM32F1 工具链命令速查表：SPI 时序与上拉（STM32F103ZET6 · R07-005） |
| [r07-stm32-f1-toolchain-006.md](./r07-stm32-f1-toolchain-006.md) | 工具链命令 | stm32-f1 | EEPROM/NVS 配置存储：掉电配置原子写 | STM32F1 工具链命令速查表：掉电配置原子写（Blue Pill F103C8T6 · R07-006） |
| [r07-stm32-f1-toolchain-007.md](./r07-stm32-f1-toolchain-007.md) | 工具链命令 | stm32-f1 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | STM32F1 工具链命令速查表：升级状态机与断电恢复（Nucleo-F103RB · R07-007） |
| [r07-stm32-f1-error-001.md](./r07-stm32-f1-error-001.md) | 错误码 | stm32-f1 | 分区表与启动布局：分区标签命名 | STM32F1 错误码速查表：分区标签命名（Nucleo-F103RB · R07-001） |
| [r07-stm32-f1-error-002.md](./r07-stm32-f1-error-002.md) | 错误码 | stm32-f1 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32F1 错误码速查表：磨损均衡与块分配（STM32F103C8T6 · R07-002） |
| [r07-stm32-f1-error-003.md](./r07-stm32-f1-error-003.md) | 错误码 | stm32-f1 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32F1 错误码速查表：容量识别与 0x9F 命令（STM32F103RBT6 · R07-003） |
| [r07-stm32-f1-error-004.md](./r07-stm32-f1-error-004.md) | 错误码 | stm32-f1 | EEPROM/NVS 配置存储：配置版本迁移 | STM32F1 错误码速查表：配置版本迁移（STM32F103ZET6 · R07-004） |
| [r07-stm32-f1-error-005.md](./r07-stm32-f1-error-005.md) | 错误码 | stm32-f1 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32F1 错误码速查表：升级前后配置保留（Blue Pill F103C8T6 · R07-005） |
| [r07-stm32-f1-error-006.md](./r07-stm32-f1-error-006.md) | 错误码 | stm32-f1 | 分区表与启动布局：分区容量计算 | STM32F1 错误码速查表：分区容量计算（Nucleo-F103RB · R07-006） |
| [r07-stm32-f1-api-001.md](./r07-stm32-f1-api-001.md) | API 对照 | stm32-f1 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32F1 API 对照速查表：Flash 寿命与数据保持（STM32F103C8T6 · R07-001） |
| [r07-stm32-f1-api-002.md](./r07-stm32-f1-api-002.md) | API 对照 | stm32-f1 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32F1 API 对照速查表：配置区对齐与填充（STM32F103RBT6 · R07-002） |
| [r07-stm32-f1-api-003.md](./r07-stm32-f1-api-003.md) | API 对照 | stm32-f1 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32F1 API 对照速查表：升级日志与上报（STM32F103ZET6 · R07-003） |
| [r07-stm32-f1-api-004.md](./r07-stm32-f1-api-004.md) | API 对照 | stm32-f1 | 分区表与启动布局：FATFS 分区对齐 | STM32F1 API 对照速查表：FATFS 分区对齐（Blue Pill F103C8T6 · R07-004） |
| [r07-stm32-f1-api-005.md](./r07-stm32-f1-api-005.md) | API 对照 | stm32-f1 | 文件系统与掉电一致性：文件系统日志模式 | STM32F1 API 对照速查表：文件系统日志模式（Nucleo-F103RB · R07-005） |
| [r07-stm32-f1-api-006.md](./r07-stm32-f1-api-006.md) | API 对照 | stm32-f1 | Flash 读写与擦除：外部 Flash 供电与去耦 | STM32F1 API 对照速查表：外部 Flash 供电与去耦（STM32F103C8T6 · R07-006） |
| [r07-stm32-f1-api-007.md](./r07-stm32-f1-api-007.md) | API 对照 | stm32-f1 | EEPROM/NVS 配置存储：选项字节与 OTP 存储 | STM32F1 API 对照速查表：选项字节与 OTP 存储（STM32F103RBT6 · R07-007） |
| [r07-stm32-f1-porting-001.md](./r07-stm32-f1-porting-001.md) | 移植/验证 | stm32-f1 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——密文固件与解密（STM32L0 → STM32F1 · R07-001） |
| [r07-stm32-f1-porting-002.md](./r07-stm32-f1-porting-002.md) | 移植/验证 | stm32-f1 | 分区表与启动布局：分区表与链接脚本 | STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——分区表与链接脚本（STM32MP1 → STM32F1 · R07-002） |
| [r07-stm32-f1-porting-003.md](./r07-stm32-f1-porting-003.md) | 移植/验证 | stm32-f1 | 文件系统与掉电一致性：分区格式化 | STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——分区格式化（STM32MP1 → STM32F1 · R07-003） |
| [r07-stm32-f1-porting-004.md](./r07-stm32-f1-porting-004.md) | 移植/验证 | stm32-f1 | Flash 读写与擦除：量产烧录与校验 | STM32F1 移植/验证速查表：从 STM32H7 迁到 STM32F1——量产烧录与校验（STM32H7 → STM32F1 · R07-004） |
| [r07-stm32-f2-pinout-001.md](./r07-stm32-f2-pinout-001.md) | 引脚映射 | stm32-f2 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32F2 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F205RGT6 · R07-001） |
| [r07-stm32-f2-pinout-002.md](./r07-stm32-f2-pinout-002.md) | 引脚映射 | stm32-f2 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32F2 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F207ZGT6 · R07-002） |
| [r07-stm32-f2-pinout-003.md](./r07-stm32-f2-pinout-003.md) | 引脚映射 | stm32-f2 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32F2 引脚映射速查表：A/B 双分区 OTA（STM32F215RET6 · R07-003） |
| [r07-stm32-f2-pinout-004.md](./r07-stm32-f2-pinout-004.md) | 引脚映射 | stm32-f2 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32F2 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F205RBT6 · R07-004） |
| [r07-stm32-f2-pinout-005.md](./r07-stm32-f2-pinout-005.md) | 引脚映射 | stm32-f2 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32F2 引脚映射速查表：LittleFS 挂载与恢复（STM32F207VGT6 · R07-005） |
| [r07-stm32-f2-pinout-006.md](./r07-stm32-f2-pinout-006.md) | 引脚映射 | stm32-f2 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32F2 引脚映射速查表：QSPI 四线模式与模式位（STM32F205RGT6 · R07-006） |
| [r07-stm32-f2-periph-001.md](./r07-stm32-f2-periph-001.md) | 外设/寄存器 | stm32-f2 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F2 外设/寄存器速查表：USB DFU 升级（STM32F207ZGT6 · R07-001） |
| [r07-stm32-f2-periph-002.md](./r07-stm32-f2-periph-002.md) | 外设/寄存器 | stm32-f2 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32F2 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F215RET6 · R07-002） |
| [r07-stm32-f2-periph-003.md](./r07-stm32-f2-periph-003.md) | 外设/寄存器 | stm32-f2 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32F2 外设/寄存器速查表：外置 Flash 只读镜像（STM32F205RBT6 · R07-003） |
| [r07-stm32-f2-periph-004.md](./r07-stm32-f2-periph-004.md) | 外设/寄存器 | stm32-f2 | Flash 读写与擦除：写保护与状态寄存器 | STM32F2 外设/寄存器速查表：写保护与状态寄存器（STM32F207VGT6 · R07-004） |
| [r07-stm32-f2-periph-005.md](./r07-stm32-f2-periph-005.md) | 外设/寄存器 | stm32-f2 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32F2 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F205RGT6 · R07-005） |
| [r07-stm32-f2-periph-006.md](./r07-stm32-f2-periph-006.md) | 外设/寄存器 | stm32-f2 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32F2 外设/寄存器速查表：UART IAP 升级（STM32F207ZGT6 · R07-006） |
| [r07-stm32-f2-wiring-001.md](./r07-stm32-f2-wiring-001.md) | 模块接线 | stm32-f2 | 文件系统与掉电一致性：临时文件写后替换 | STM32F2 模块接线速查表：临时文件写后替换（STM32F215RET6 · R07-001） |
| [r07-stm32-f2-wiring-002.md](./r07-stm32-f2-wiring-002.md) | 模块接线 | stm32-f2 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32F2 模块接线速查表：双 Bank 交换与回滚（STM32F205RBT6 · R07-002） |
| [r07-stm32-f2-wiring-003.md](./r07-stm32-f2-wiring-003.md) | 模块接线 | stm32-f2 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32F2 模块接线速查表：模拟记录与垃圾回收（STM32F207VGT6 · R07-003） |
| [r07-stm32-f2-toolchain-001.md](./r07-stm32-f2-toolchain-001.md) | 工具链命令 | stm32-f2 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32F2 工具链命令速查表：EEPROM 模拟写入策略（STM32F205RBT6 · R07-001） |
| [r07-stm32-f2-toolchain-002.md](./r07-stm32-f2-toolchain-002.md) | 工具链命令 | stm32-f2 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32F2 工具链命令速查表：Bootloader 自身升级（STM32F207VGT6 · R07-002） |
| [r07-stm32-f2-toolchain-003.md](./r07-stm32-f2-toolchain-003.md) | 工具链命令 | stm32-f2 | 分区表与启动布局：参数页双备份 | STM32F2 工具链命令速查表：参数页双备份（STM32F205RGT6 · R07-003） |
| [r07-stm32-f2-toolchain-004.md](./r07-stm32-f2-toolchain-004.md) | 工具链命令 | stm32-f2 | 文件系统与掉电一致性：初始化失败排查 | STM32F2 工具链命令速查表：初始化失败排查（STM32F207ZGT6 · R07-004） |
| [r07-stm32-f2-error-001.md](./r07-stm32-f2-error-001.md) | 错误码 | stm32-f2 | 分区表与启动布局：分区标签命名 | STM32F2 错误码速查表：分区标签命名（STM32F207VGT6 · R07-001） |
| [r07-stm32-f2-error-002.md](./r07-stm32-f2-error-002.md) | 错误码 | stm32-f2 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32F2 错误码速查表：磨损均衡与块分配（STM32F205RGT6 · R07-002） |
| [r07-stm32-f2-error-003.md](./r07-stm32-f2-error-003.md) | 错误码 | stm32-f2 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32F2 错误码速查表：容量识别与 0x9F 命令（STM32F207ZGT6 · R07-003） |
| [r07-stm32-f2-error-004.md](./r07-stm32-f2-error-004.md) | 错误码 | stm32-f2 | EEPROM/NVS 配置存储：配置版本迁移 | STM32F2 错误码速查表：配置版本迁移（STM32F215RET6 · R07-004） |
| [r07-stm32-f2-api-001.md](./r07-stm32-f2-api-001.md) | API 对照 | stm32-f2 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32F2 API 对照速查表：Flash 寿命与数据保持（STM32F205RGT6 · R07-001） |
| [r07-stm32-f2-api-002.md](./r07-stm32-f2-api-002.md) | API 对照 | stm32-f2 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32F2 API 对照速查表：配置区对齐与填充（STM32F207ZGT6 · R07-002） |
| [r07-stm32-f2-api-003.md](./r07-stm32-f2-api-003.md) | API 对照 | stm32-f2 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32F2 API 对照速查表：升级日志与上报（STM32F215RET6 · R07-003） |
| [r07-stm32-f2-api-004.md](./r07-stm32-f2-api-004.md) | API 对照 | stm32-f2 | 分区表与启动布局：FATFS 分区对齐 | STM32F2 API 对照速查表：FATFS 分区对齐（STM32F205RBT6 · R07-004） |
| [r07-stm32-f2-porting-001.md](./r07-stm32-f2-porting-001.md) | 移植/验证 | stm32-f2 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32F2 移植/验证速查表：从 STM32H5 迁到 STM32F2——密文固件与解密（STM32H5 → STM32F2 · R07-001） |
| [r07-stm32-f2-porting-002.md](./r07-stm32-f2-porting-002.md) | 移植/验证 | stm32-f2 | 分区表与启动布局：分区表与链接脚本 | STM32F2 移植/验证速查表：从 STM32WB 迁到 STM32F2——分区表与链接脚本（STM32WB → STM32F2 · R07-002） |
| [r07-stm32-f2-porting-003.md](./r07-stm32-f2-porting-003.md) | 移植/验证 | stm32-f2 | 文件系统与掉电一致性：分区格式化 | STM32F2 移植/验证速查表：从 STM32H7 迁到 STM32F2——分区格式化（STM32H7 → STM32F2 · R07-003） |
| [r07-stm32-f3-pinout-001.md](./r07-stm32-f3-pinout-001.md) | 引脚映射 | stm32-f3 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32F3 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F303RCT6 · R07-001） |
| [r07-stm32-f3-pinout-002.md](./r07-stm32-f3-pinout-002.md) | 引脚映射 | stm32-f3 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32F3 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F303VCT6 · R07-002） |
| [r07-stm32-f3-pinout-003.md](./r07-stm32-f3-pinout-003.md) | 引脚映射 | stm32-f3 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32F3 引脚映射速查表：A/B 双分区 OTA（STM32F334R8T6 · R07-003） |
| [r07-stm32-f3-pinout-004.md](./r07-stm32-f3-pinout-004.md) | 引脚映射 | stm32-f3 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32F3 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-F303RE · R07-004） |
| [r07-stm32-f3-pinout-005.md](./r07-stm32-f3-pinout-005.md) | 引脚映射 | stm32-f3 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32F3 引脚映射速查表：LittleFS 挂载与恢复（STM32F302R8T6 · R07-005） |
| [r07-stm32-f3-pinout-006.md](./r07-stm32-f3-pinout-006.md) | 引脚映射 | stm32-f3 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32F3 引脚映射速查表：QSPI 四线模式与模式位（STM32F303RCT6 · R07-006） |
| [r07-stm32-f3-pinout-007.md](./r07-stm32-f3-pinout-007.md) | 引脚映射 | stm32-f3 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32F3 引脚映射速查表：ACK 轮询与超时（STM32F303VCT6 · R07-007） |
| [r07-stm32-f3-periph-001.md](./r07-stm32-f3-periph-001.md) | 外设/寄存器 | stm32-f3 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F3 外设/寄存器速查表：USB DFU 升级（STM32F303VCT6 · R07-001） |
| [r07-stm32-f3-periph-002.md](./r07-stm32-f3-periph-002.md) | 外设/寄存器 | stm32-f3 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32F3 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F334R8T6 · R07-002） |
| [r07-stm32-f3-periph-003.md](./r07-stm32-f3-periph-003.md) | 外设/寄存器 | stm32-f3 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32F3 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-F303RE · R07-003） |
| [r07-stm32-f3-periph-004.md](./r07-stm32-f3-periph-004.md) | 外设/寄存器 | stm32-f3 | Flash 读写与擦除：写保护与状态寄存器 | STM32F3 外设/寄存器速查表：写保护与状态寄存器（STM32F302R8T6 · R07-004） |
| [r07-stm32-f3-periph-005.md](./r07-stm32-f3-periph-005.md) | 外设/寄存器 | stm32-f3 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32F3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F303RCT6 · R07-005） |
| [r07-stm32-f3-periph-006.md](./r07-stm32-f3-periph-006.md) | 外设/寄存器 | stm32-f3 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32F3 外设/寄存器速查表：UART IAP 升级（STM32F303VCT6 · R07-006） |
| [r07-stm32-f3-periph-007.md](./r07-stm32-f3-periph-007.md) | 外设/寄存器 | stm32-f3 | 分区表与启动布局：A/B 应用分区 | STM32F3 外设/寄存器速查表：A/B 应用分区（STM32F334R8T6 · R07-007） |
| [r07-stm32-f3-wiring-001.md](./r07-stm32-f3-wiring-001.md) | 模块接线 | stm32-f3 | 文件系统与掉电一致性：临时文件写后替换 | STM32F3 模块接线速查表：临时文件写后替换（STM32F334R8T6 · R07-001） |
| [r07-stm32-f3-wiring-002.md](./r07-stm32-f3-wiring-002.md) | 模块接线 | stm32-f3 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32F3 模块接线速查表：双 Bank 交换与回滚（Nucleo-F303RE · R07-002） |
| [r07-stm32-f3-wiring-003.md](./r07-stm32-f3-wiring-003.md) | 模块接线 | stm32-f3 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32F3 模块接线速查表：模拟记录与垃圾回收（STM32F302R8T6 · R07-003） |
| [r07-stm32-f3-wiring-004.md](./r07-stm32-f3-wiring-004.md) | 模块接线 | stm32-f3 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F3 模块接线速查表：USB DFU 升级（STM32F303RCT6 · R07-004） |
| [r07-stm32-f3-toolchain-001.md](./r07-stm32-f3-toolchain-001.md) | 工具链命令 | stm32-f3 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32F3 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-F303RE · R07-001） |
| [r07-stm32-f3-toolchain-002.md](./r07-stm32-f3-toolchain-002.md) | 工具链命令 | stm32-f3 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32F3 工具链命令速查表：Bootloader 自身升级（STM32F302R8T6 · R07-002） |
| [r07-stm32-f3-toolchain-003.md](./r07-stm32-f3-toolchain-003.md) | 工具链命令 | stm32-f3 | 分区表与启动布局：参数页双备份 | STM32F3 工具链命令速查表：参数页双备份（STM32F303RCT6 · R07-003） |
| [r07-stm32-f3-toolchain-004.md](./r07-stm32-f3-toolchain-004.md) | 工具链命令 | stm32-f3 | 文件系统与掉电一致性：初始化失败排查 | STM32F3 工具链命令速查表：初始化失败排查（STM32F303VCT6 · R07-004） |
| [r07-stm32-f3-toolchain-005.md](./r07-stm32-f3-toolchain-005.md) | 工具链命令 | stm32-f3 | Flash 读写与擦除：SPI 时序与上拉 | STM32F3 工具链命令速查表：SPI 时序与上拉（STM32F334R8T6 · R07-005） |
| [r07-stm32-f3-error-001.md](./r07-stm32-f3-error-001.md) | 错误码 | stm32-f3 | 分区表与启动布局：分区标签命名 | STM32F3 错误码速查表：分区标签命名（STM32F302R8T6 · R07-001） |
| [r07-stm32-f3-error-002.md](./r07-stm32-f3-error-002.md) | 错误码 | stm32-f3 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32F3 错误码速查表：磨损均衡与块分配（STM32F303RCT6 · R07-002） |
| [r07-stm32-f3-error-003.md](./r07-stm32-f3-error-003.md) | 错误码 | stm32-f3 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32F3 错误码速查表：容量识别与 0x9F 命令（STM32F303VCT6 · R07-003） |
| [r07-stm32-f3-error-004.md](./r07-stm32-f3-error-004.md) | 错误码 | stm32-f3 | EEPROM/NVS 配置存储：配置版本迁移 | STM32F3 错误码速查表：配置版本迁移（STM32F334R8T6 · R07-004） |
| [r07-stm32-f3-error-005.md](./r07-stm32-f3-error-005.md) | 错误码 | stm32-f3 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32F3 错误码速查表：升级前后配置保留（Nucleo-F303RE · R07-005） |
| [r07-stm32-f3-api-001.md](./r07-stm32-f3-api-001.md) | API 对照 | stm32-f3 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32F3 API 对照速查表：Flash 寿命与数据保持（STM32F303RCT6 · R07-001） |
| [r07-stm32-f3-api-002.md](./r07-stm32-f3-api-002.md) | API 对照 | stm32-f3 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32F3 API 对照速查表：配置区对齐与填充（STM32F303VCT6 · R07-002） |
| [r07-stm32-f3-api-003.md](./r07-stm32-f3-api-003.md) | API 对照 | stm32-f3 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32F3 API 对照速查表：升级日志与上报（STM32F334R8T6 · R07-003） |
| [r07-stm32-f3-api-004.md](./r07-stm32-f3-api-004.md) | API 对照 | stm32-f3 | 分区表与启动布局：FATFS 分区对齐 | STM32F3 API 对照速查表：FATFS 分区对齐（Nucleo-F303RE · R07-004） |
| [r07-stm32-f3-porting-001.md](./r07-stm32-f3-porting-001.md) | 移植/验证 | stm32-f3 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32F3 移植/验证速查表：从 STM32WB 迁到 STM32F3——密文固件与解密（STM32WB → STM32F3 · R07-001） |
| [r07-stm32-f3-porting-002.md](./r07-stm32-f3-porting-002.md) | 移植/验证 | stm32-f3 | 分区表与启动布局：分区表与链接脚本 | STM32F3 移植/验证速查表：从 STM32F1 迁到 STM32F3——分区表与链接脚本（STM32F1 → STM32F3 · R07-002） |
| [r07-stm32-f3-porting-003.md](./r07-stm32-f3-porting-003.md) | 移植/验证 | stm32-f3 | 文件系统与掉电一致性：分区格式化 | STM32F3 移植/验证速查表：从 STM32L1 迁到 STM32F3——分区格式化（STM32L1 → STM32F3 · R07-003） |
| [r07-stm32-f4-pinout-001.md](./r07-stm32-f4-pinout-001.md) | 引脚映射 | stm32-f4 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32F4 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F407VGT6 · R07-001） |
| [r07-stm32-f4-pinout-002.md](./r07-stm32-f4-pinout-002.md) | 引脚映射 | stm32-f4 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32F4 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F405RGT6 · R07-002） |
| [r07-stm32-f4-pinout-003.md](./r07-stm32-f4-pinout-003.md) | 引脚映射 | stm32-f4 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32F4 引脚映射速查表：A/B 双分区 OTA（STM32F411CEU6 · R07-003） |
| [r07-stm32-f4-pinout-004.md](./r07-stm32-f4-pinout-004.md) | 引脚映射 | stm32-f4 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32F4 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F429IGT6 · R07-004） |
| [r07-stm32-f4-pinout-005.md](./r07-stm32-f4-pinout-005.md) | 引脚映射 | stm32-f4 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32F4 引脚映射速查表：LittleFS 挂载与恢复（Discovery STM32F407G-DISC1 · R07-005） |
| [r07-stm32-f4-pinout-006.md](./r07-stm32-f4-pinout-006.md) | 引脚映射 | stm32-f4 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32F4 引脚映射速查表：QSPI 四线模式与模式位（STM32F407VGT6 · R07-006） |
| [r07-stm32-f4-pinout-007.md](./r07-stm32-f4-pinout-007.md) | 引脚映射 | stm32-f4 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32F4 引脚映射速查表：ACK 轮询与超时（STM32F405RGT6 · R07-007） |
| [r07-stm32-f4-pinout-008.md](./r07-stm32-f4-pinout-008.md) | 引脚映射 | stm32-f4 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STM32F4 引脚映射速查表：OTA 回滚与确认标志（STM32F411CEU6 · R07-008） |
| [r07-stm32-f4-pinout-009.md](./r07-stm32-f4-pinout-009.md) | 引脚映射 | stm32-f4 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | STM32F4 引脚映射速查表：参数页/模拟 EEPROM 分区（STM32F429IGT6 · R07-009） |
| [r07-stm32-f4-pinout-010.md](./r07-stm32-f4-pinout-010.md) | 引脚映射 | stm32-f4 | 文件系统与掉电一致性：FatFs 与 LittleFS 选型 | STM32F4 引脚映射速查表：FatFs 与 LittleFS 选型（Discovery STM32F407G-DISC1 · R07-010） |
| [r07-stm32-f4-pinout-011.md](./r07-stm32-f4-pinout-011.md) | 引脚映射 | stm32-f4 | Flash 读写与擦除：擦除粒度与页编程 | STM32F4 引脚映射速查表：擦除粒度与页编程（STM32F407VGT6 · R07-011） |
| [r07-stm32-f4-pinout-012.md](./r07-stm32-f4-pinout-012.md) | 引脚映射 | stm32-f4 | EEPROM/NVS 配置存储：WP 写保护引脚 | STM32F4 引脚映射速查表：WP 写保护引脚（STM32F405RGT6 · R07-012） |
| [r07-stm32-f4-periph-001.md](./r07-stm32-f4-periph-001.md) | 外设/寄存器 | stm32-f4 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F4 外设/寄存器速查表：USB DFU 升级（STM32F405RGT6 · R07-001） |
| [r07-stm32-f4-periph-002.md](./r07-stm32-f4-periph-002.md) | 外设/寄存器 | stm32-f4 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32F4 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F411CEU6 · R07-002） |
| [r07-stm32-f4-periph-003.md](./r07-stm32-f4-periph-003.md) | 外设/寄存器 | stm32-f4 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32F4 外设/寄存器速查表：外置 Flash 只读镜像（STM32F429IGT6 · R07-003） |
| [r07-stm32-f4-periph-004.md](./r07-stm32-f4-periph-004.md) | 外设/寄存器 | stm32-f4 | Flash 读写与擦除：写保护与状态寄存器 | STM32F4 外设/寄存器速查表：写保护与状态寄存器（Discovery STM32F407G-DISC1 · R07-004） |
| [r07-stm32-f4-periph-005.md](./r07-stm32-f4-periph-005.md) | 外设/寄存器 | stm32-f4 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32F4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F407VGT6 · R07-005） |
| [r07-stm32-f4-periph-006.md](./r07-stm32-f4-periph-006.md) | 外设/寄存器 | stm32-f4 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32F4 外设/寄存器速查表：UART IAP 升级（STM32F405RGT6 · R07-006） |
| [r07-stm32-f4-periph-007.md](./r07-stm32-f4-periph-007.md) | 外设/寄存器 | stm32-f4 | 分区表与启动布局：A/B 应用分区 | STM32F4 外设/寄存器速查表：A/B 应用分区（STM32F411CEU6 · R07-007） |
| [r07-stm32-f4-periph-008.md](./r07-stm32-f4-periph-008.md) | 外设/寄存器 | stm32-f4 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STM32F4 外设/寄存器速查表：外置 Flash 坏块管理（STM32F429IGT6 · R07-008） |
| [r07-stm32-f4-periph-009.md](./r07-stm32-f4-periph-009.md) | 外设/寄存器 | stm32-f4 | Flash 读写与擦除：XIP 与内存映射 | STM32F4 外设/寄存器速查表：XIP 与内存映射（Discovery STM32F407G-DISC1 · R07-009） |
| [r07-stm32-f4-periph-010.md](./r07-stm32-f4-periph-010.md) | 外设/寄存器 | stm32-f4 | EEPROM/NVS 配置存储：EEPROM 模拟键值与记录头 | STM32F4 外设/寄存器速查表：EEPROM 模拟键值与记录头（STM32F407VGT6 · R07-010） |
| [r07-stm32-f4-periph-011.md](./r07-stm32-f4-periph-011.md) | 外设/寄存器 | stm32-f4 | OTA/DFU/IAP 固件升级：双 Bank A/B 槽 | STM32F4 外设/寄存器速查表：双 Bank A/B 槽（STM32F405RGT6 · R07-011） |
| [r07-stm32-f4-periph-012.md](./r07-stm32-f4-periph-012.md) | 外设/寄存器 | stm32-f4 | 分区表与启动布局：存储数据分区 | STM32F4 外设/寄存器速查表：存储数据分区（STM32F411CEU6 · R07-012） |
| [r07-stm32-f4-wiring-001.md](./r07-stm32-f4-wiring-001.md) | 模块接线 | stm32-f4 | 文件系统与掉电一致性：临时文件写后替换 | STM32F4 模块接线速查表：临时文件写后替换（STM32F411CEU6 · R07-001） |
| [r07-stm32-f4-wiring-002.md](./r07-stm32-f4-wiring-002.md) | 模块接线 | stm32-f4 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32F4 模块接线速查表：双 Bank 交换与回滚（STM32F429IGT6 · R07-002） |
| [r07-stm32-f4-wiring-003.md](./r07-stm32-f4-wiring-003.md) | 模块接线 | stm32-f4 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32F4 模块接线速查表：模拟记录与垃圾回收（Discovery STM32F407G-DISC1 · R07-003） |
| [r07-stm32-f4-wiring-004.md](./r07-stm32-f4-wiring-004.md) | 模块接线 | stm32-f4 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F4 模块接线速查表：USB DFU 升级（STM32F407VGT6 · R07-004） |
| [r07-stm32-f4-wiring-005.md](./r07-stm32-f4-wiring-005.md) | 模块接线 | stm32-f4 | 分区表与启动布局：链接脚本与 Flash 偏移 | STM32F4 模块接线速查表：链接脚本与 Flash 偏移（STM32F405RGT6 · R07-005） |
| [r07-stm32-f4-wiring-006.md](./r07-stm32-f4-wiring-006.md) | 模块接线 | stm32-f4 | 文件系统与掉电一致性：目录项与掉电恢复 | STM32F4 模块接线速查表：目录项与掉电恢复（STM32F411CEU6 · R07-006） |
| [r07-stm32-f4-wiring-007.md](./r07-stm32-f4-wiring-007.md) | 模块接线 | stm32-f4 | Flash 读写与擦除：坏块与寿命管理 | STM32F4 模块接线速查表：坏块与寿命管理（STM32F429IGT6 · R07-007） |
| [r07-stm32-f4-toolchain-001.md](./r07-stm32-f4-toolchain-001.md) | 工具链命令 | stm32-f4 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32F4 工具链命令速查表：EEPROM 模拟写入策略（STM32F429IGT6 · R07-001） |
| [r07-stm32-f4-toolchain-002.md](./r07-stm32-f4-toolchain-002.md) | 工具链命令 | stm32-f4 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32F4 工具链命令速查表：Bootloader 自身升级（Discovery STM32F407G-DISC1 · R07-002） |
| [r07-stm32-f4-toolchain-003.md](./r07-stm32-f4-toolchain-003.md) | 工具链命令 | stm32-f4 | 分区表与启动布局：参数页双备份 | STM32F4 工具链命令速查表：参数页双备份（STM32F407VGT6 · R07-003） |
| [r07-stm32-f4-toolchain-004.md](./r07-stm32-f4-toolchain-004.md) | 工具链命令 | stm32-f4 | 文件系统与掉电一致性：初始化失败排查 | STM32F4 工具链命令速查表：初始化失败排查（STM32F405RGT6 · R07-004） |
| [r07-stm32-f4-toolchain-005.md](./r07-stm32-f4-toolchain-005.md) | 工具链命令 | stm32-f4 | Flash 读写与擦除：SPI 时序与上拉 | STM32F4 工具链命令速查表：SPI 时序与上拉（STM32F411CEU6 · R07-005） |
| [r07-stm32-f4-toolchain-006.md](./r07-stm32-f4-toolchain-006.md) | 工具链命令 | stm32-f4 | EEPROM/NVS 配置存储：掉电配置原子写 | STM32F4 工具链命令速查表：掉电配置原子写（STM32F429IGT6 · R07-006） |
| [r07-stm32-f4-toolchain-007.md](./r07-stm32-f4-toolchain-007.md) | 工具链命令 | stm32-f4 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | STM32F4 工具链命令速查表：升级状态机与断电恢复（Discovery STM32F407G-DISC1 · R07-007） |
| [r07-stm32-f4-toolchain-008.md](./r07-stm32-f4-toolchain-008.md) | 工具链命令 | stm32-f4 | 分区表与启动布局：扇区与分区边界对齐 | STM32F4 工具链命令速查表：扇区与分区边界对齐（STM32F407VGT6 · R07-008） |
| [r07-stm32-f4-toolchain-009.md](./r07-stm32-f4-toolchain-009.md) | 工具链命令 | stm32-f4 | 文件系统与掉电一致性：空间不足与扩容 | STM32F4 工具链命令速查表：空间不足与扩容（STM32F405RGT6 · R07-009） |
| [r07-stm32-f4-error-001.md](./r07-stm32-f4-error-001.md) | 错误码 | stm32-f4 | 分区表与启动布局：分区标签命名 | STM32F4 错误码速查表：分区标签命名（Discovery STM32F407G-DISC1 · R07-001） |
| [r07-stm32-f4-error-002.md](./r07-stm32-f4-error-002.md) | 错误码 | stm32-f4 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32F4 错误码速查表：磨损均衡与块分配（STM32F407VGT6 · R07-002） |
| [r07-stm32-f4-error-003.md](./r07-stm32-f4-error-003.md) | 错误码 | stm32-f4 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32F4 错误码速查表：容量识别与 0x9F 命令（STM32F405RGT6 · R07-003） |
| [r07-stm32-f4-error-004.md](./r07-stm32-f4-error-004.md) | 错误码 | stm32-f4 | EEPROM/NVS 配置存储：配置版本迁移 | STM32F4 错误码速查表：配置版本迁移（STM32F411CEU6 · R07-004） |
| [r07-stm32-f4-error-005.md](./r07-stm32-f4-error-005.md) | 错误码 | stm32-f4 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32F4 错误码速查表：升级前后配置保留（STM32F429IGT6 · R07-005） |
| [r07-stm32-f4-error-006.md](./r07-stm32-f4-error-006.md) | 错误码 | stm32-f4 | 分区表与启动布局：分区容量计算 | STM32F4 错误码速查表：分区容量计算（Discovery STM32F407G-DISC1 · R07-006） |
| [r07-stm32-f4-error-007.md](./r07-stm32-f4-error-007.md) | 错误码 | stm32-f4 | 文件系统与掉电一致性：文件系统块大小 | STM32F4 错误码速查表：文件系统块大小（STM32F407VGT6 · R07-007） |
| [r07-stm32-f4-api-001.md](./r07-stm32-f4-api-001.md) | API 对照 | stm32-f4 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32F4 API 对照速查表：Flash 寿命与数据保持（STM32F407VGT6 · R07-001） |
| [r07-stm32-f4-api-002.md](./r07-stm32-f4-api-002.md) | API 对照 | stm32-f4 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32F4 API 对照速查表：配置区对齐与填充（STM32F405RGT6 · R07-002） |
| [r07-stm32-f4-api-003.md](./r07-stm32-f4-api-003.md) | API 对照 | stm32-f4 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32F4 API 对照速查表：升级日志与上报（STM32F411CEU6 · R07-003） |
| [r07-stm32-f4-api-004.md](./r07-stm32-f4-api-004.md) | API 对照 | stm32-f4 | 分区表与启动布局：FATFS 分区对齐 | STM32F4 API 对照速查表：FATFS 分区对齐（STM32F429IGT6 · R07-004） |
| [r07-stm32-f4-api-005.md](./r07-stm32-f4-api-005.md) | API 对照 | stm32-f4 | 文件系统与掉电一致性：文件系统日志模式 | STM32F4 API 对照速查表：文件系统日志模式（Discovery STM32F407G-DISC1 · R07-005） |
| [r07-stm32-f4-api-006.md](./r07-stm32-f4-api-006.md) | API 对照 | stm32-f4 | Flash 读写与擦除：外部 Flash 供电与去耦 | STM32F4 API 对照速查表：外部 Flash 供电与去耦（STM32F407VGT6 · R07-006） |
| [r07-stm32-f4-api-007.md](./r07-stm32-f4-api-007.md) | API 对照 | stm32-f4 | EEPROM/NVS 配置存储：选项字节与 OTP 存储 | STM32F4 API 对照速查表：选项字节与 OTP 存储（STM32F405RGT6 · R07-007） |
| [r07-stm32-f4-api-008.md](./r07-stm32-f4-api-008.md) | API 对照 | stm32-f4 | OTA/DFU/IAP 固件升级：分区表匹配校验 | STM32F4 API 对照速查表：分区表匹配校验（STM32F411CEU6 · R07-008） |
| [r07-stm32-f4-porting-001.md](./r07-stm32-f4-porting-001.md) | 移植/验证 | stm32-f4 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32F4 移植/验证速查表：从 STM32F1 迁到 STM32F4——密文固件与解密（STM32F1 → STM32F4 · R07-001） |
| [r07-stm32-f4-porting-002.md](./r07-stm32-f4-porting-002.md) | 移植/验证 | stm32-f4 | 分区表与启动布局：分区表与链接脚本 | STM32F4 移植/验证速查表：从 STM32H7 迁到 STM32F4——分区表与链接脚本（STM32H7 → STM32F4 · R07-002） |
| [r07-stm32-f4-porting-003.md](./r07-stm32-f4-porting-003.md) | 移植/验证 | stm32-f4 | 文件系统与掉电一致性：分区格式化 | STM32F4 移植/验证速查表：从 STM32F7 迁到 STM32F4——分区格式化（STM32F7 → STM32F4 · R07-003） |
| [r07-stm32-f4-porting-004.md](./r07-stm32-f4-porting-004.md) | 移植/验证 | stm32-f4 | Flash 读写与擦除：量产烧录与校验 | STM32F4 移植/验证速查表：从 STM32F2 迁到 STM32F4——量产烧录与校验（STM32F2 → STM32F4 · R07-004） |
| [r07-stm32-f4-porting-005.md](./r07-stm32-f4-porting-005.md) | 移植/验证 | stm32-f4 | EEPROM/NVS 配置存储：配置回滚与默认值 | STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——配置回滚与默认值（STM32MP1 → STM32F4 · R07-005） |
| [r07-stm32-f7-pinout-001.md](./r07-stm32-f7-pinout-001.md) | 引脚映射 | stm32-f7 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32F7 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F746ZGT6 · R07-001） |
| [r07-stm32-f7-pinout-002.md](./r07-stm32-f7-pinout-002.md) | 引脚映射 | stm32-f7 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32F7 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F767ZIT6 · R07-002） |
| [r07-stm32-f7-pinout-003.md](./r07-stm32-f7-pinout-003.md) | 引脚映射 | stm32-f7 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32F7 引脚映射速查表：A/B 双分区 OTA（STM32F722RET6 · R07-003） |
| [r07-stm32-f7-pinout-004.md](./r07-stm32-f7-pinout-004.md) | 引脚映射 | stm32-f7 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32F7 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F746G-DISCO · R07-004） |
| [r07-stm32-f7-pinout-005.md](./r07-stm32-f7-pinout-005.md) | 引脚映射 | stm32-f7 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32F7 引脚映射速查表：LittleFS 挂载与恢复（Nucleo-F767ZI · R07-005） |
| [r07-stm32-f7-pinout-006.md](./r07-stm32-f7-pinout-006.md) | 引脚映射 | stm32-f7 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32F7 引脚映射速查表：QSPI 四线模式与模式位（STM32F746ZGT6 · R07-006） |
| [r07-stm32-f7-pinout-007.md](./r07-stm32-f7-pinout-007.md) | 引脚映射 | stm32-f7 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32F7 引脚映射速查表：ACK 轮询与超时（STM32F767ZIT6 · R07-007） |
| [r07-stm32-f7-pinout-008.md](./r07-stm32-f7-pinout-008.md) | 引脚映射 | stm32-f7 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STM32F7 引脚映射速查表：OTA 回滚与确认标志（STM32F722RET6 · R07-008） |
| [r07-stm32-f7-pinout-009.md](./r07-stm32-f7-pinout-009.md) | 引脚映射 | stm32-f7 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | STM32F7 引脚映射速查表：参数页/模拟 EEPROM 分区（STM32F746G-DISCO · R07-009） |
| [r07-stm32-f7-periph-001.md](./r07-stm32-f7-periph-001.md) | 外设/寄存器 | stm32-f7 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F7 外设/寄存器速查表：USB DFU 升级（STM32F767ZIT6 · R07-001） |
| [r07-stm32-f7-periph-002.md](./r07-stm32-f7-periph-002.md) | 外设/寄存器 | stm32-f7 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32F7 外设/寄存器速查表：启动标志与 A/B 槽位（STM32F722RET6 · R07-002） |
| [r07-stm32-f7-periph-003.md](./r07-stm32-f7-periph-003.md) | 外设/寄存器 | stm32-f7 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32F7 外设/寄存器速查表：外置 Flash 只读镜像（STM32F746G-DISCO · R07-003） |
| [r07-stm32-f7-periph-004.md](./r07-stm32-f7-periph-004.md) | 外设/寄存器 | stm32-f7 | Flash 读写与擦除：写保护与状态寄存器 | STM32F7 外设/寄存器速查表：写保护与状态寄存器（Nucleo-F767ZI · R07-004） |
| [r07-stm32-f7-periph-005.md](./r07-stm32-f7-periph-005.md) | 外设/寄存器 | stm32-f7 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32F7 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F746ZGT6 · R07-005） |
| [r07-stm32-f7-periph-006.md](./r07-stm32-f7-periph-006.md) | 外设/寄存器 | stm32-f7 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32F7 外设/寄存器速查表：UART IAP 升级（STM32F767ZIT6 · R07-006） |
| [r07-stm32-f7-periph-007.md](./r07-stm32-f7-periph-007.md) | 外设/寄存器 | stm32-f7 | 分区表与启动布局：A/B 应用分区 | STM32F7 外设/寄存器速查表：A/B 应用分区（STM32F722RET6 · R07-007） |
| [r07-stm32-f7-periph-008.md](./r07-stm32-f7-periph-008.md) | 外设/寄存器 | stm32-f7 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STM32F7 外设/寄存器速查表：外置 Flash 坏块管理（STM32F746G-DISCO · R07-008） |
| [r07-stm32-f7-periph-009.md](./r07-stm32-f7-periph-009.md) | 外设/寄存器 | stm32-f7 | Flash 读写与擦除：XIP 与内存映射 | STM32F7 外设/寄存器速查表：XIP 与内存映射（Nucleo-F767ZI · R07-009） |
| [r07-stm32-f7-wiring-001.md](./r07-stm32-f7-wiring-001.md) | 模块接线 | stm32-f7 | 文件系统与掉电一致性：临时文件写后替换 | STM32F7 模块接线速查表：临时文件写后替换（STM32F722RET6 · R07-001） |
| [r07-stm32-f7-wiring-002.md](./r07-stm32-f7-wiring-002.md) | 模块接线 | stm32-f7 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32F7 模块接线速查表：双 Bank 交换与回滚（STM32F746G-DISCO · R07-002） |
| [r07-stm32-f7-wiring-003.md](./r07-stm32-f7-wiring-003.md) | 模块接线 | stm32-f7 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32F7 模块接线速查表：模拟记录与垃圾回收（Nucleo-F767ZI · R07-003） |
| [r07-stm32-f7-wiring-004.md](./r07-stm32-f7-wiring-004.md) | 模块接线 | stm32-f7 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32F7 模块接线速查表：USB DFU 升级（STM32F746ZGT6 · R07-004） |
| [r07-stm32-f7-wiring-005.md](./r07-stm32-f7-wiring-005.md) | 模块接线 | stm32-f7 | 分区表与启动布局：链接脚本与 Flash 偏移 | STM32F7 模块接线速查表：链接脚本与 Flash 偏移（STM32F767ZIT6 · R07-005） |
| [r07-stm32-f7-toolchain-001.md](./r07-stm32-f7-toolchain-001.md) | 工具链命令 | stm32-f7 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32F7 工具链命令速查表：EEPROM 模拟写入策略（STM32F746G-DISCO · R07-001） |
| [r07-stm32-f7-toolchain-002.md](./r07-stm32-f7-toolchain-002.md) | 工具链命令 | stm32-f7 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32F7 工具链命令速查表：Bootloader 自身升级（Nucleo-F767ZI · R07-002） |
| [r07-stm32-f7-toolchain-003.md](./r07-stm32-f7-toolchain-003.md) | 工具链命令 | stm32-f7 | 分区表与启动布局：参数页双备份 | STM32F7 工具链命令速查表：参数页双备份（STM32F746ZGT6 · R07-003） |
| [r07-stm32-f7-toolchain-004.md](./r07-stm32-f7-toolchain-004.md) | 工具链命令 | stm32-f7 | 文件系统与掉电一致性：初始化失败排查 | STM32F7 工具链命令速查表：初始化失败排查（STM32F767ZIT6 · R07-004） |
| [r07-stm32-f7-toolchain-005.md](./r07-stm32-f7-toolchain-005.md) | 工具链命令 | stm32-f7 | Flash 读写与擦除：SPI 时序与上拉 | STM32F7 工具链命令速查表：SPI 时序与上拉（STM32F722RET6 · R07-005） |
| [r07-stm32-f7-toolchain-006.md](./r07-stm32-f7-toolchain-006.md) | 工具链命令 | stm32-f7 | EEPROM/NVS 配置存储：掉电配置原子写 | STM32F7 工具链命令速查表：掉电配置原子写（STM32F746G-DISCO · R07-006） |
| [r07-stm32-f7-error-001.md](./r07-stm32-f7-error-001.md) | 错误码 | stm32-f7 | 分区表与启动布局：分区标签命名 | STM32F7 错误码速查表：分区标签命名（Nucleo-F767ZI · R07-001） |
| [r07-stm32-f7-error-002.md](./r07-stm32-f7-error-002.md) | 错误码 | stm32-f7 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32F7 错误码速查表：磨损均衡与块分配（STM32F746ZGT6 · R07-002） |
| [r07-stm32-f7-error-003.md](./r07-stm32-f7-error-003.md) | 错误码 | stm32-f7 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32F7 错误码速查表：容量识别与 0x9F 命令（STM32F767ZIT6 · R07-003） |
| [r07-stm32-f7-error-004.md](./r07-stm32-f7-error-004.md) | 错误码 | stm32-f7 | EEPROM/NVS 配置存储：配置版本迁移 | STM32F7 错误码速查表：配置版本迁移（STM32F722RET6 · R07-004） |
| [r07-stm32-f7-error-005.md](./r07-stm32-f7-error-005.md) | 错误码 | stm32-f7 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32F7 错误码速查表：升级前后配置保留（STM32F746G-DISCO · R07-005） |
| [r07-stm32-f7-error-006.md](./r07-stm32-f7-error-006.md) | 错误码 | stm32-f7 | 分区表与启动布局：分区容量计算 | STM32F7 错误码速查表：分区容量计算（Nucleo-F767ZI · R07-006） |
| [r07-stm32-f7-api-001.md](./r07-stm32-f7-api-001.md) | API 对照 | stm32-f7 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32F7 API 对照速查表：Flash 寿命与数据保持（STM32F746ZGT6 · R07-001） |
| [r07-stm32-f7-api-002.md](./r07-stm32-f7-api-002.md) | API 对照 | stm32-f7 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32F7 API 对照速查表：配置区对齐与填充（STM32F767ZIT6 · R07-002） |
| [r07-stm32-f7-api-003.md](./r07-stm32-f7-api-003.md) | API 对照 | stm32-f7 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32F7 API 对照速查表：升级日志与上报（STM32F722RET6 · R07-003） |
| [r07-stm32-f7-api-004.md](./r07-stm32-f7-api-004.md) | API 对照 | stm32-f7 | 分区表与启动布局：FATFS 分区对齐 | STM32F7 API 对照速查表：FATFS 分区对齐（STM32F746G-DISCO · R07-004） |
| [r07-stm32-f7-api-005.md](./r07-stm32-f7-api-005.md) | API 对照 | stm32-f7 | 文件系统与掉电一致性：文件系统日志模式 | STM32F7 API 对照速查表：文件系统日志模式（Nucleo-F767ZI · R07-005） |
| [r07-stm32-f7-api-006.md](./r07-stm32-f7-api-006.md) | API 对照 | stm32-f7 | Flash 读写与擦除：外部 Flash 供电与去耦 | STM32F7 API 对照速查表：外部 Flash 供电与去耦（STM32F746ZGT6 · R07-006） |
| [r07-stm32-f7-porting-001.md](./r07-stm32-f7-porting-001.md) | 移植/验证 | stm32-f7 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——密文固件与解密（STM32L4/L4+ → STM32F7 · R07-001） |
| [r07-stm32-f7-porting-002.md](./r07-stm32-f7-porting-002.md) | 移植/验证 | stm32-f7 | 分区表与启动布局：分区表与链接脚本 | STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——分区表与链接脚本（STM32F2 → STM32F7 · R07-002） |
| [r07-stm32-f7-porting-003.md](./r07-stm32-f7-porting-003.md) | 移植/验证 | stm32-f7 | 文件系统与掉电一致性：分区格式化 | STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——分区格式化（STM32F4 → STM32F7 · R07-003） |
| [r07-stm32-f7-porting-004.md](./r07-stm32-f7-porting-004.md) | 移植/验证 | stm32-f7 | Flash 读写与擦除：量产烧录与校验 | STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——量产烧录与校验（STM32F4 → STM32F7 · R07-004） |
| [r07-stm32-g0-pinout-001.md](./r07-stm32-g0-pinout-001.md) | 引脚映射 | stm32-g0 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32G0 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32G030F6P6 · R07-001） |
| [r07-stm32-g0-pinout-002.md](./r07-stm32-g0-pinout-002.md) | 引脚映射 | stm32-g0 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32G0 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32G071RBT6 · R07-002） |
| [r07-stm32-g0-pinout-003.md](./r07-stm32-g0-pinout-003.md) | 引脚映射 | stm32-g0 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32G0 引脚映射速查表：A/B 双分区 OTA（STM32G0B1RET6 · R07-003） |
| [r07-stm32-g0-pinout-004.md](./r07-stm32-g0-pinout-004.md) | 引脚映射 | stm32-g0 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32G0 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-G071RB · R07-004） |
| [r07-stm32-g0-pinout-005.md](./r07-stm32-g0-pinout-005.md) | 引脚映射 | stm32-g0 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32G0 引脚映射速查表：LittleFS 挂载与恢复（STM32G031K8T6 · R07-005） |
| [r07-stm32-g0-pinout-006.md](./r07-stm32-g0-pinout-006.md) | 引脚映射 | stm32-g0 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32G0 引脚映射速查表：QSPI 四线模式与模式位（STM32G030F6P6 · R07-006） |
| [r07-stm32-g0-pinout-007.md](./r07-stm32-g0-pinout-007.md) | 引脚映射 | stm32-g0 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32G0 引脚映射速查表：ACK 轮询与超时（STM32G071RBT6 · R07-007） |
| [r07-stm32-g0-pinout-008.md](./r07-stm32-g0-pinout-008.md) | 引脚映射 | stm32-g0 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STM32G0 引脚映射速查表：OTA 回滚与确认标志（STM32G0B1RET6 · R07-008） |
| [r07-stm32-g0-periph-001.md](./r07-stm32-g0-periph-001.md) | 外设/寄存器 | stm32-g0 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32G0 外设/寄存器速查表：USB DFU 升级（STM32G071RBT6 · R07-001） |
| [r07-stm32-g0-periph-002.md](./r07-stm32-g0-periph-002.md) | 外设/寄存器 | stm32-g0 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32G0 外设/寄存器速查表：启动标志与 A/B 槽位（STM32G0B1RET6 · R07-002） |
| [r07-stm32-g0-periph-003.md](./r07-stm32-g0-periph-003.md) | 外设/寄存器 | stm32-g0 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32G0 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-G071RB · R07-003） |
| [r07-stm32-g0-periph-004.md](./r07-stm32-g0-periph-004.md) | 外设/寄存器 | stm32-g0 | Flash 读写与擦除：写保护与状态寄存器 | STM32G0 外设/寄存器速查表：写保护与状态寄存器（STM32G031K8T6 · R07-004） |
| [r07-stm32-g0-periph-005.md](./r07-stm32-g0-periph-005.md) | 外设/寄存器 | stm32-g0 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32G0 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32G030F6P6 · R07-005） |
| [r07-stm32-g0-periph-006.md](./r07-stm32-g0-periph-006.md) | 外设/寄存器 | stm32-g0 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32G0 外设/寄存器速查表：UART IAP 升级（STM32G071RBT6 · R07-006） |
| [r07-stm32-g0-periph-007.md](./r07-stm32-g0-periph-007.md) | 外设/寄存器 | stm32-g0 | 分区表与启动布局：A/B 应用分区 | STM32G0 外设/寄存器速查表：A/B 应用分区（STM32G0B1RET6 · R07-007） |
| [r07-stm32-g0-periph-008.md](./r07-stm32-g0-periph-008.md) | 外设/寄存器 | stm32-g0 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STM32G0 外设/寄存器速查表：外置 Flash 坏块管理（Nucleo-G071RB · R07-008） |
| [r07-stm32-g0-wiring-001.md](./r07-stm32-g0-wiring-001.md) | 模块接线 | stm32-g0 | 文件系统与掉电一致性：临时文件写后替换 | STM32G0 模块接线速查表：临时文件写后替换（STM32G0B1RET6 · R07-001） |
| [r07-stm32-g0-wiring-002.md](./r07-stm32-g0-wiring-002.md) | 模块接线 | stm32-g0 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32G0 模块接线速查表：双 Bank 交换与回滚（Nucleo-G071RB · R07-002） |
| [r07-stm32-g0-wiring-003.md](./r07-stm32-g0-wiring-003.md) | 模块接线 | stm32-g0 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32G0 模块接线速查表：模拟记录与垃圾回收（STM32G031K8T6 · R07-003） |
| [r07-stm32-g0-wiring-004.md](./r07-stm32-g0-wiring-004.md) | 模块接线 | stm32-g0 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32G0 模块接线速查表：USB DFU 升级（STM32G030F6P6 · R07-004） |
| [r07-stm32-g0-wiring-005.md](./r07-stm32-g0-wiring-005.md) | 模块接线 | stm32-g0 | 分区表与启动布局：链接脚本与 Flash 偏移 | STM32G0 模块接线速查表：链接脚本与 Flash 偏移（STM32G071RBT6 · R07-005） |
| [r07-stm32-g0-toolchain-001.md](./r07-stm32-g0-toolchain-001.md) | 工具链命令 | stm32-g0 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32G0 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-G071RB · R07-001） |
| [r07-stm32-g0-toolchain-002.md](./r07-stm32-g0-toolchain-002.md) | 工具链命令 | stm32-g0 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32G0 工具链命令速查表：Bootloader 自身升级（STM32G031K8T6 · R07-002） |
| [r07-stm32-g0-toolchain-003.md](./r07-stm32-g0-toolchain-003.md) | 工具链命令 | stm32-g0 | 分区表与启动布局：参数页双备份 | STM32G0 工具链命令速查表：参数页双备份（STM32G030F6P6 · R07-003） |
| [r07-stm32-g0-toolchain-004.md](./r07-stm32-g0-toolchain-004.md) | 工具链命令 | stm32-g0 | 文件系统与掉电一致性：初始化失败排查 | STM32G0 工具链命令速查表：初始化失败排查（STM32G071RBT6 · R07-004） |
| [r07-stm32-g0-toolchain-005.md](./r07-stm32-g0-toolchain-005.md) | 工具链命令 | stm32-g0 | Flash 读写与擦除：SPI 时序与上拉 | STM32G0 工具链命令速查表：SPI 时序与上拉（STM32G0B1RET6 · R07-005） |
| [r07-stm32-g0-toolchain-006.md](./r07-stm32-g0-toolchain-006.md) | 工具链命令 | stm32-g0 | EEPROM/NVS 配置存储：掉电配置原子写 | STM32G0 工具链命令速查表：掉电配置原子写（Nucleo-G071RB · R07-006） |
| [r07-stm32-g0-error-001.md](./r07-stm32-g0-error-001.md) | 错误码 | stm32-g0 | 分区表与启动布局：分区标签命名 | STM32G0 错误码速查表：分区标签命名（STM32G031K8T6 · R07-001） |
| [r07-stm32-g0-error-002.md](./r07-stm32-g0-error-002.md) | 错误码 | stm32-g0 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32G0 错误码速查表：磨损均衡与块分配（STM32G030F6P6 · R07-002） |
| [r07-stm32-g0-error-003.md](./r07-stm32-g0-error-003.md) | 错误码 | stm32-g0 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32G0 错误码速查表：容量识别与 0x9F 命令（STM32G071RBT6 · R07-003） |
| [r07-stm32-g0-error-004.md](./r07-stm32-g0-error-004.md) | 错误码 | stm32-g0 | EEPROM/NVS 配置存储：配置版本迁移 | STM32G0 错误码速查表：配置版本迁移（STM32G0B1RET6 · R07-004） |
| [r07-stm32-g0-error-005.md](./r07-stm32-g0-error-005.md) | 错误码 | stm32-g0 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32G0 错误码速查表：升级前后配置保留（Nucleo-G071RB · R07-005） |
| [r07-stm32-g0-api-001.md](./r07-stm32-g0-api-001.md) | API 对照 | stm32-g0 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32G0 API 对照速查表：Flash 寿命与数据保持（STM32G030F6P6 · R07-001） |
| [r07-stm32-g0-api-002.md](./r07-stm32-g0-api-002.md) | API 对照 | stm32-g0 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32G0 API 对照速查表：配置区对齐与填充（STM32G071RBT6 · R07-002） |
| [r07-stm32-g0-api-003.md](./r07-stm32-g0-api-003.md) | API 对照 | stm32-g0 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32G0 API 对照速查表：升级日志与上报（STM32G0B1RET6 · R07-003） |
| [r07-stm32-g0-api-004.md](./r07-stm32-g0-api-004.md) | API 对照 | stm32-g0 | 分区表与启动布局：FATFS 分区对齐 | STM32G0 API 对照速查表：FATFS 分区对齐（Nucleo-G071RB · R07-004） |
| [r07-stm32-g0-api-005.md](./r07-stm32-g0-api-005.md) | API 对照 | stm32-g0 | 文件系统与掉电一致性：文件系统日志模式 | STM32G0 API 对照速查表：文件系统日志模式（STM32G031K8T6 · R07-005） |
| [r07-stm32-g0-porting-001.md](./r07-stm32-g0-porting-001.md) | 移植/验证 | stm32-g0 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32G0 移植/验证速查表：从 STM32F4 迁到 STM32G0——密文固件与解密（STM32F4 → STM32G0 · R07-001） |
| [r07-stm32-g0-porting-002.md](./r07-stm32-g0-porting-002.md) | 移植/验证 | stm32-g0 | 分区表与启动布局：分区表与链接脚本 | STM32G0 移植/验证速查表：从 STM32L0 迁到 STM32G0——分区表与链接脚本（STM32L0 → STM32G0 · R07-002） |
| [r07-stm32-g0-porting-003.md](./r07-stm32-g0-porting-003.md) | 移植/验证 | stm32-g0 | 文件系统与掉电一致性：分区格式化 | STM32G0 移植/验证速查表：从 STM32U0 迁到 STM32G0——分区格式化（STM32U0 → STM32G0 · R07-003） |
| [r07-stm32-g4-pinout-001.md](./r07-stm32-g4-pinout-001.md) | 引脚映射 | stm32-g4 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32G4 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32G431CBU6 · R07-001） |
| [r07-stm32-g4-pinout-002.md](./r07-stm32-g4-pinout-002.md) | 引脚映射 | stm32-g4 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32G4 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32G474RET6 · R07-002） |
| [r07-stm32-g4-pinout-003.md](./r07-stm32-g4-pinout-003.md) | 引脚映射 | stm32-g4 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32G4 引脚映射速查表：A/B 双分区 OTA（STM32G474QET6 · R07-003） |
| [r07-stm32-g4-pinout-004.md](./r07-stm32-g4-pinout-004.md) | 引脚映射 | stm32-g4 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32G4 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-G474RE · R07-004） |
| [r07-stm32-g4-pinout-005.md](./r07-stm32-g4-pinout-005.md) | 引脚映射 | stm32-g4 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32G4 引脚映射速查表：LittleFS 挂载与恢复（STM32G431RBT6 · R07-005） |
| [r07-stm32-g4-pinout-006.md](./r07-stm32-g4-pinout-006.md) | 引脚映射 | stm32-g4 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32G4 引脚映射速查表：QSPI 四线模式与模式位（STM32G431CBU6 · R07-006） |
| [r07-stm32-g4-pinout-007.md](./r07-stm32-g4-pinout-007.md) | 引脚映射 | stm32-g4 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32G4 引脚映射速查表：ACK 轮询与超时（STM32G474RET6 · R07-007） |
| [r07-stm32-g4-pinout-008.md](./r07-stm32-g4-pinout-008.md) | 引脚映射 | stm32-g4 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STM32G4 引脚映射速查表：OTA 回滚与确认标志（STM32G474QET6 · R07-008） |
| [r07-stm32-g4-pinout-009.md](./r07-stm32-g4-pinout-009.md) | 引脚映射 | stm32-g4 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | STM32G4 引脚映射速查表：参数页/模拟 EEPROM 分区（Nucleo-G474RE · R07-009） |
| [r07-stm32-g4-pinout-010.md](./r07-stm32-g4-pinout-010.md) | 引脚映射 | stm32-g4 | 文件系统与掉电一致性：FatFs 与 LittleFS 选型 | STM32G4 引脚映射速查表：FatFs 与 LittleFS 选型（STM32G431RBT6 · R07-010） |
| [r07-stm32-g4-periph-001.md](./r07-stm32-g4-periph-001.md) | 外设/寄存器 | stm32-g4 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32G4 外设/寄存器速查表：USB DFU 升级（STM32G474RET6 · R07-001） |
| [r07-stm32-g4-periph-002.md](./r07-stm32-g4-periph-002.md) | 外设/寄存器 | stm32-g4 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32G4 外设/寄存器速查表：启动标志与 A/B 槽位（STM32G474QET6 · R07-002） |
| [r07-stm32-g4-periph-003.md](./r07-stm32-g4-periph-003.md) | 外设/寄存器 | stm32-g4 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32G4 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-G474RE · R07-003） |
| [r07-stm32-g4-periph-004.md](./r07-stm32-g4-periph-004.md) | 外设/寄存器 | stm32-g4 | Flash 读写与擦除：写保护与状态寄存器 | STM32G4 外设/寄存器速查表：写保护与状态寄存器（STM32G431RBT6 · R07-004） |
| [r07-stm32-g4-periph-005.md](./r07-stm32-g4-periph-005.md) | 外设/寄存器 | stm32-g4 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32G4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32G431CBU6 · R07-005） |
| [r07-stm32-g4-periph-006.md](./r07-stm32-g4-periph-006.md) | 外设/寄存器 | stm32-g4 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32G4 外设/寄存器速查表：UART IAP 升级（STM32G474RET6 · R07-006） |
| [r07-stm32-g4-periph-007.md](./r07-stm32-g4-periph-007.md) | 外设/寄存器 | stm32-g4 | 分区表与启动布局：A/B 应用分区 | STM32G4 外设/寄存器速查表：A/B 应用分区（STM32G474QET6 · R07-007） |
| [r07-stm32-g4-periph-008.md](./r07-stm32-g4-periph-008.md) | 外设/寄存器 | stm32-g4 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STM32G4 外设/寄存器速查表：外置 Flash 坏块管理（Nucleo-G474RE · R07-008） |
| [r07-stm32-g4-periph-009.md](./r07-stm32-g4-periph-009.md) | 外设/寄存器 | stm32-g4 | Flash 读写与擦除：XIP 与内存映射 | STM32G4 外设/寄存器速查表：XIP 与内存映射（STM32G431RBT6 · R07-009） |
| [r07-stm32-g4-periph-010.md](./r07-stm32-g4-periph-010.md) | 外设/寄存器 | stm32-g4 | EEPROM/NVS 配置存储：EEPROM 模拟键值与记录头 | STM32G4 外设/寄存器速查表：EEPROM 模拟键值与记录头（STM32G431CBU6 · R07-010） |
| [r07-stm32-g4-wiring-001.md](./r07-stm32-g4-wiring-001.md) | 模块接线 | stm32-g4 | 文件系统与掉电一致性：临时文件写后替换 | STM32G4 模块接线速查表：临时文件写后替换（STM32G474QET6 · R07-001） |
| [r07-stm32-g4-wiring-002.md](./r07-stm32-g4-wiring-002.md) | 模块接线 | stm32-g4 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32G4 模块接线速查表：双 Bank 交换与回滚（Nucleo-G474RE · R07-002） |
| [r07-stm32-g4-wiring-003.md](./r07-stm32-g4-wiring-003.md) | 模块接线 | stm32-g4 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32G4 模块接线速查表：模拟记录与垃圾回收（STM32G431RBT6 · R07-003） |
| [r07-stm32-g4-wiring-004.md](./r07-stm32-g4-wiring-004.md) | 模块接线 | stm32-g4 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32G4 模块接线速查表：USB DFU 升级（STM32G431CBU6 · R07-004） |
| [r07-stm32-g4-wiring-005.md](./r07-stm32-g4-wiring-005.md) | 模块接线 | stm32-g4 | 分区表与启动布局：链接脚本与 Flash 偏移 | STM32G4 模块接线速查表：链接脚本与 Flash 偏移（STM32G474RET6 · R07-005） |
| [r07-stm32-g4-wiring-006.md](./r07-stm32-g4-wiring-006.md) | 模块接线 | stm32-g4 | 文件系统与掉电一致性：目录项与掉电恢复 | STM32G4 模块接线速查表：目录项与掉电恢复（STM32G474QET6 · R07-006） |
| [r07-stm32-g4-toolchain-001.md](./r07-stm32-g4-toolchain-001.md) | 工具链命令 | stm32-g4 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32G4 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-G474RE · R07-001） |
| [r07-stm32-g4-toolchain-002.md](./r07-stm32-g4-toolchain-002.md) | 工具链命令 | stm32-g4 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32G4 工具链命令速查表：Bootloader 自身升级（STM32G431RBT6 · R07-002） |
| [r07-stm32-g4-toolchain-003.md](./r07-stm32-g4-toolchain-003.md) | 工具链命令 | stm32-g4 | 分区表与启动布局：参数页双备份 | STM32G4 工具链命令速查表：参数页双备份（STM32G431CBU6 · R07-003） |
| [r07-stm32-g4-toolchain-004.md](./r07-stm32-g4-toolchain-004.md) | 工具链命令 | stm32-g4 | 文件系统与掉电一致性：初始化失败排查 | STM32G4 工具链命令速查表：初始化失败排查（STM32G474RET6 · R07-004） |
| [r07-stm32-g4-toolchain-005.md](./r07-stm32-g4-toolchain-005.md) | 工具链命令 | stm32-g4 | Flash 读写与擦除：SPI 时序与上拉 | STM32G4 工具链命令速查表：SPI 时序与上拉（STM32G474QET6 · R07-005） |
| [r07-stm32-g4-toolchain-006.md](./r07-stm32-g4-toolchain-006.md) | 工具链命令 | stm32-g4 | EEPROM/NVS 配置存储：掉电配置原子写 | STM32G4 工具链命令速查表：掉电配置原子写（Nucleo-G474RE · R07-006） |
| [r07-stm32-g4-toolchain-007.md](./r07-stm32-g4-toolchain-007.md) | 工具链命令 | stm32-g4 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | STM32G4 工具链命令速查表：升级状态机与断电恢复（STM32G431RBT6 · R07-007） |
| [r07-stm32-g4-error-001.md](./r07-stm32-g4-error-001.md) | 错误码 | stm32-g4 | 分区表与启动布局：分区标签命名 | STM32G4 错误码速查表：分区标签命名（STM32G431RBT6 · R07-001） |
| [r07-stm32-g4-error-002.md](./r07-stm32-g4-error-002.md) | 错误码 | stm32-g4 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32G4 错误码速查表：磨损均衡与块分配（STM32G431CBU6 · R07-002） |
| [r07-stm32-g4-error-003.md](./r07-stm32-g4-error-003.md) | 错误码 | stm32-g4 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32G4 错误码速查表：容量识别与 0x9F 命令（STM32G474RET6 · R07-003） |
| [r07-stm32-g4-error-004.md](./r07-stm32-g4-error-004.md) | 错误码 | stm32-g4 | EEPROM/NVS 配置存储：配置版本迁移 | STM32G4 错误码速查表：配置版本迁移（STM32G474QET6 · R07-004） |
| [r07-stm32-g4-error-005.md](./r07-stm32-g4-error-005.md) | 错误码 | stm32-g4 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32G4 错误码速查表：升级前后配置保留（Nucleo-G474RE · R07-005） |
| [r07-stm32-g4-error-006.md](./r07-stm32-g4-error-006.md) | 错误码 | stm32-g4 | 分区表与启动布局：分区容量计算 | STM32G4 错误码速查表：分区容量计算（STM32G431RBT6 · R07-006） |
| [r07-stm32-g4-error-007.md](./r07-stm32-g4-error-007.md) | 错误码 | stm32-g4 | 文件系统与掉电一致性：文件系统块大小 | STM32G4 错误码速查表：文件系统块大小（STM32G431CBU6 · R07-007） |
| [r07-stm32-g4-api-001.md](./r07-stm32-g4-api-001.md) | API 对照 | stm32-g4 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32G4 API 对照速查表：Flash 寿命与数据保持（STM32G431CBU6 · R07-001） |
| [r07-stm32-g4-api-002.md](./r07-stm32-g4-api-002.md) | API 对照 | stm32-g4 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32G4 API 对照速查表：配置区对齐与填充（STM32G474RET6 · R07-002） |
| [r07-stm32-g4-api-003.md](./r07-stm32-g4-api-003.md) | API 对照 | stm32-g4 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32G4 API 对照速查表：升级日志与上报（STM32G474QET6 · R07-003） |
| [r07-stm32-g4-api-004.md](./r07-stm32-g4-api-004.md) | API 对照 | stm32-g4 | 分区表与启动布局：FATFS 分区对齐 | STM32G4 API 对照速查表：FATFS 分区对齐（Nucleo-G474RE · R07-004） |
| [r07-stm32-g4-api-005.md](./r07-stm32-g4-api-005.md) | API 对照 | stm32-g4 | 文件系统与掉电一致性：文件系统日志模式 | STM32G4 API 对照速查表：文件系统日志模式（STM32G431RBT6 · R07-005） |
| [r07-stm32-g4-api-006.md](./r07-stm32-g4-api-006.md) | API 对照 | stm32-g4 | Flash 读写与擦除：外部 Flash 供电与去耦 | STM32G4 API 对照速查表：外部 Flash 供电与去耦（STM32G431CBU6 · R07-006） |
| [r07-stm32-g4-porting-001.md](./r07-stm32-g4-porting-001.md) | 移植/验证 | stm32-g4 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——密文固件与解密（STM32MP1 → STM32G4 · R07-001） |
| [r07-stm32-g4-porting-002.md](./r07-stm32-g4-porting-002.md) | 移植/验证 | stm32-g4 | 分区表与启动布局：分区表与链接脚本 | STM32G4 移植/验证速查表：从 STM32H7 迁到 STM32G4——分区表与链接脚本（STM32H7 → STM32G4 · R07-002） |
| [r07-stm32-g4-porting-003.md](./r07-stm32-g4-porting-003.md) | 移植/验证 | stm32-g4 | 文件系统与掉电一致性：分区格式化 | STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G4——分区格式化（STM32F0 → STM32G4 · R07-003） |
| [r07-stm32-g4-porting-004.md](./r07-stm32-g4-porting-004.md) | 移植/验证 | stm32-g4 | Flash 读写与擦除：量产烧录与校验 | STM32G4 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G4——量产烧录与校验（STM32L4/L4+ → STM32G4 · R07-004） |
| [r07-stm32-h5-pinout-001.md](./r07-stm32-h5-pinout-001.md) | 引脚映射 | stm32-h5 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32H5 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32H563ZIT6 · R07-001） |
| [r07-stm32-h5-pinout-002.md](./r07-stm32-h5-pinout-002.md) | 引脚映射 | stm32-h5 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32H5 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32H503CBT6 · R07-002） |
| [r07-stm32-h5-pinout-003.md](./r07-stm32-h5-pinout-003.md) | 引脚映射 | stm32-h5 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32H5 引脚映射速查表：A/B 双分区 OTA（STM32H562RGT6 · R07-003） |
| [r07-stm32-h5-pinout-004.md](./r07-stm32-h5-pinout-004.md) | 引脚映射 | stm32-h5 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32H5 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-H563ZI · R07-004） |
| [r07-stm32-h5-pinout-005.md](./r07-stm32-h5-pinout-005.md) | 引脚映射 | stm32-h5 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32H5 引脚映射速查表：LittleFS 挂载与恢复（STM32H533RET6 · R07-005） |
| [r07-stm32-h5-pinout-006.md](./r07-stm32-h5-pinout-006.md) | 引脚映射 | stm32-h5 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32H5 引脚映射速查表：QSPI 四线模式与模式位（STM32H563ZIT6 · R07-006） |
| [r07-stm32-h5-pinout-007.md](./r07-stm32-h5-pinout-007.md) | 引脚映射 | stm32-h5 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32H5 引脚映射速查表：ACK 轮询与超时（STM32H503CBT6 · R07-007） |
| [r07-stm32-h5-periph-001.md](./r07-stm32-h5-periph-001.md) | 外设/寄存器 | stm32-h5 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32H5 外设/寄存器速查表：USB DFU 升级（STM32H503CBT6 · R07-001） |
| [r07-stm32-h5-periph-002.md](./r07-stm32-h5-periph-002.md) | 外设/寄存器 | stm32-h5 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32H5 外设/寄存器速查表：启动标志与 A/B 槽位（STM32H562RGT6 · R07-002） |
| [r07-stm32-h5-periph-003.md](./r07-stm32-h5-periph-003.md) | 外设/寄存器 | stm32-h5 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32H5 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-H563ZI · R07-003） |
| [r07-stm32-h5-periph-004.md](./r07-stm32-h5-periph-004.md) | 外设/寄存器 | stm32-h5 | Flash 读写与擦除：写保护与状态寄存器 | STM32H5 外设/寄存器速查表：写保护与状态寄存器（STM32H533RET6 · R07-004） |
| [r07-stm32-h5-periph-005.md](./r07-stm32-h5-periph-005.md) | 外设/寄存器 | stm32-h5 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32H5 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32H563ZIT6 · R07-005） |
| [r07-stm32-h5-periph-006.md](./r07-stm32-h5-periph-006.md) | 外设/寄存器 | stm32-h5 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32H5 外设/寄存器速查表：UART IAP 升级（STM32H503CBT6 · R07-006） |
| [r07-stm32-h5-periph-007.md](./r07-stm32-h5-periph-007.md) | 外设/寄存器 | stm32-h5 | 分区表与启动布局：A/B 应用分区 | STM32H5 外设/寄存器速查表：A/B 应用分区（STM32H562RGT6 · R07-007） |
| [r07-stm32-h5-wiring-001.md](./r07-stm32-h5-wiring-001.md) | 模块接线 | stm32-h5 | 文件系统与掉电一致性：临时文件写后替换 | STM32H5 模块接线速查表：临时文件写后替换（STM32H562RGT6 · R07-001） |
| [r07-stm32-h5-wiring-002.md](./r07-stm32-h5-wiring-002.md) | 模块接线 | stm32-h5 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32H5 模块接线速查表：双 Bank 交换与回滚（Nucleo-H563ZI · R07-002） |
| [r07-stm32-h5-wiring-003.md](./r07-stm32-h5-wiring-003.md) | 模块接线 | stm32-h5 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32H5 模块接线速查表：模拟记录与垃圾回收（STM32H533RET6 · R07-003） |
| [r07-stm32-h5-wiring-004.md](./r07-stm32-h5-wiring-004.md) | 模块接线 | stm32-h5 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32H5 模块接线速查表：USB DFU 升级（STM32H563ZIT6 · R07-004） |
| [r07-stm32-h5-toolchain-001.md](./r07-stm32-h5-toolchain-001.md) | 工具链命令 | stm32-h5 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32H5 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-H563ZI · R07-001） |
| [r07-stm32-h5-toolchain-002.md](./r07-stm32-h5-toolchain-002.md) | 工具链命令 | stm32-h5 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32H5 工具链命令速查表：Bootloader 自身升级（STM32H533RET6 · R07-002） |
| [r07-stm32-h5-toolchain-003.md](./r07-stm32-h5-toolchain-003.md) | 工具链命令 | stm32-h5 | 分区表与启动布局：参数页双备份 | STM32H5 工具链命令速查表：参数页双备份（STM32H563ZIT6 · R07-003） |
| [r07-stm32-h5-toolchain-004.md](./r07-stm32-h5-toolchain-004.md) | 工具链命令 | stm32-h5 | 文件系统与掉电一致性：初始化失败排查 | STM32H5 工具链命令速查表：初始化失败排查（STM32H503CBT6 · R07-004） |
| [r07-stm32-h5-toolchain-005.md](./r07-stm32-h5-toolchain-005.md) | 工具链命令 | stm32-h5 | Flash 读写与擦除：SPI 时序与上拉 | STM32H5 工具链命令速查表：SPI 时序与上拉（STM32H562RGT6 · R07-005） |
| [r07-stm32-h5-error-001.md](./r07-stm32-h5-error-001.md) | 错误码 | stm32-h5 | 分区表与启动布局：分区标签命名 | STM32H5 错误码速查表：分区标签命名（STM32H533RET6 · R07-001） |
| [r07-stm32-h5-error-002.md](./r07-stm32-h5-error-002.md) | 错误码 | stm32-h5 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32H5 错误码速查表：磨损均衡与块分配（STM32H563ZIT6 · R07-002） |
| [r07-stm32-h5-error-003.md](./r07-stm32-h5-error-003.md) | 错误码 | stm32-h5 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32H5 错误码速查表：容量识别与 0x9F 命令（STM32H503CBT6 · R07-003） |
| [r07-stm32-h5-error-004.md](./r07-stm32-h5-error-004.md) | 错误码 | stm32-h5 | EEPROM/NVS 配置存储：配置版本迁移 | STM32H5 错误码速查表：配置版本迁移（STM32H562RGT6 · R07-004） |
| [r07-stm32-h5-api-001.md](./r07-stm32-h5-api-001.md) | API 对照 | stm32-h5 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32H5 API 对照速查表：Flash 寿命与数据保持（STM32H563ZIT6 · R07-001） |
| [r07-stm32-h5-api-002.md](./r07-stm32-h5-api-002.md) | API 对照 | stm32-h5 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32H5 API 对照速查表：配置区对齐与填充（STM32H503CBT6 · R07-002） |
| [r07-stm32-h5-api-003.md](./r07-stm32-h5-api-003.md) | API 对照 | stm32-h5 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32H5 API 对照速查表：升级日志与上报（STM32H562RGT6 · R07-003） |
| [r07-stm32-h5-api-004.md](./r07-stm32-h5-api-004.md) | API 对照 | stm32-h5 | 分区表与启动布局：FATFS 分区对齐 | STM32H5 API 对照速查表：FATFS 分区对齐（Nucleo-H563ZI · R07-004） |
| [r07-stm32-h5-api-005.md](./r07-stm32-h5-api-005.md) | API 对照 | stm32-h5 | 文件系统与掉电一致性：文件系统日志模式 | STM32H5 API 对照速查表：文件系统日志模式（STM32H533RET6 · R07-005） |
| [r07-stm32-h5-porting-001.md](./r07-stm32-h5-porting-001.md) | 移植/验证 | stm32-h5 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32H5 移植/验证速查表：从 STM32L1 迁到 STM32H5——密文固件与解密（STM32L1 → STM32H5 · R07-001） |
| [r07-stm32-h5-porting-002.md](./r07-stm32-h5-porting-002.md) | 移植/验证 | stm32-h5 | 分区表与启动布局：分区表与链接脚本 | STM32H5 移植/验证速查表：从 STM32G4 迁到 STM32H5——分区表与链接脚本（STM32G4 → STM32H5 · R07-002） |
| [r07-stm32-h5-porting-003.md](./r07-stm32-h5-porting-003.md) | 移植/验证 | stm32-h5 | 文件系统与掉电一致性：分区格式化 | STM32H5 移植/验证速查表：从 STM32L1 迁到 STM32H5——分区格式化（STM32L1 → STM32H5 · R07-003） |
| [r07-stm32-h7-pinout-001.md](./r07-stm32-h7-pinout-001.md) | 引脚映射 | stm32-h7 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32H7 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32H743ZIT6 · R07-001） |
| [r07-stm32-h7-pinout-002.md](./r07-stm32-h7-pinout-002.md) | 引脚映射 | stm32-h7 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32H7 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32H750VBT6 · R07-002） |
| [r07-stm32-h7-pinout-003.md](./r07-stm32-h7-pinout-003.md) | 引脚映射 | stm32-h7 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32H7 引脚映射速查表：A/B 双分区 OTA（STM32H723ZGT6 · R07-003） |
| [r07-stm32-h7-pinout-004.md](./r07-stm32-h7-pinout-004.md) | 引脚映射 | stm32-h7 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32H7 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-H743ZI2 · R07-004） |
| [r07-stm32-h7-pinout-005.md](./r07-stm32-h7-pinout-005.md) | 引脚映射 | stm32-h7 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32H7 引脚映射速查表：LittleFS 挂载与恢复（STM32H745ZIT6（双核） · R07-005） |
| [r07-stm32-h7-pinout-006.md](./r07-stm32-h7-pinout-006.md) | 引脚映射 | stm32-h7 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32H7 引脚映射速查表：QSPI 四线模式与模式位（STM32H743ZIT6 · R07-006） |
| [r07-stm32-h7-pinout-007.md](./r07-stm32-h7-pinout-007.md) | 引脚映射 | stm32-h7 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32H7 引脚映射速查表：ACK 轮询与超时（STM32H750VBT6 · R07-007） |
| [r07-stm32-h7-pinout-008.md](./r07-stm32-h7-pinout-008.md) | 引脚映射 | stm32-h7 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STM32H7 引脚映射速查表：OTA 回滚与确认标志（STM32H723ZGT6 · R07-008） |
| [r07-stm32-h7-pinout-009.md](./r07-stm32-h7-pinout-009.md) | 引脚映射 | stm32-h7 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | STM32H7 引脚映射速查表：参数页/模拟 EEPROM 分区（Nucleo-H743ZI2 · R07-009） |
| [r07-stm32-h7-pinout-010.md](./r07-stm32-h7-pinout-010.md) | 引脚映射 | stm32-h7 | 文件系统与掉电一致性：FatFs 与 LittleFS 选型 | STM32H7 引脚映射速查表：FatFs 与 LittleFS 选型（STM32H745ZIT6（双核） · R07-010） |
| [r07-stm32-h7-pinout-011.md](./r07-stm32-h7-pinout-011.md) | 引脚映射 | stm32-h7 | Flash 读写与擦除：擦除粒度与页编程 | STM32H7 引脚映射速查表：擦除粒度与页编程（STM32H743ZIT6 · R07-011） |
| [r07-stm32-h7-periph-001.md](./r07-stm32-h7-periph-001.md) | 外设/寄存器 | stm32-h7 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32H7 外设/寄存器速查表：USB DFU 升级（STM32H750VBT6 · R07-001） |
| [r07-stm32-h7-periph-002.md](./r07-stm32-h7-periph-002.md) | 外设/寄存器 | stm32-h7 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32H7 外设/寄存器速查表：启动标志与 A/B 槽位（STM32H723ZGT6 · R07-002） |
| [r07-stm32-h7-periph-003.md](./r07-stm32-h7-periph-003.md) | 外设/寄存器 | stm32-h7 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32H7 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-H743ZI2 · R07-003） |
| [r07-stm32-h7-periph-004.md](./r07-stm32-h7-periph-004.md) | 外设/寄存器 | stm32-h7 | Flash 读写与擦除：写保护与状态寄存器 | STM32H7 外设/寄存器速查表：写保护与状态寄存器（STM32H745ZIT6（双核） · R07-004） |
| [r07-stm32-h7-periph-005.md](./r07-stm32-h7-periph-005.md) | 外设/寄存器 | stm32-h7 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32H7 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32H743ZIT6 · R07-005） |
| [r07-stm32-h7-periph-006.md](./r07-stm32-h7-periph-006.md) | 外设/寄存器 | stm32-h7 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32H7 外设/寄存器速查表：UART IAP 升级（STM32H750VBT6 · R07-006） |
| [r07-stm32-h7-periph-007.md](./r07-stm32-h7-periph-007.md) | 外设/寄存器 | stm32-h7 | 分区表与启动布局：A/B 应用分区 | STM32H7 外设/寄存器速查表：A/B 应用分区（STM32H723ZGT6 · R07-007） |
| [r07-stm32-h7-periph-008.md](./r07-stm32-h7-periph-008.md) | 外设/寄存器 | stm32-h7 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STM32H7 外设/寄存器速查表：外置 Flash 坏块管理（Nucleo-H743ZI2 · R07-008） |
| [r07-stm32-h7-periph-009.md](./r07-stm32-h7-periph-009.md) | 外设/寄存器 | stm32-h7 | Flash 读写与擦除：XIP 与内存映射 | STM32H7 外设/寄存器速查表：XIP 与内存映射（STM32H745ZIT6（双核） · R07-009） |
| [r07-stm32-h7-periph-010.md](./r07-stm32-h7-periph-010.md) | 外设/寄存器 | stm32-h7 | EEPROM/NVS 配置存储：EEPROM 模拟键值与记录头 | STM32H7 外设/寄存器速查表：EEPROM 模拟键值与记录头（STM32H743ZIT6 · R07-010） |
| [r07-stm32-h7-periph-011.md](./r07-stm32-h7-periph-011.md) | 外设/寄存器 | stm32-h7 | OTA/DFU/IAP 固件升级：双 Bank A/B 槽 | STM32H7 外设/寄存器速查表：双 Bank A/B 槽（STM32H750VBT6 · R07-011） |
| [r07-stm32-h7-wiring-001.md](./r07-stm32-h7-wiring-001.md) | 模块接线 | stm32-h7 | 文件系统与掉电一致性：临时文件写后替换 | STM32H7 模块接线速查表：临时文件写后替换（STM32H723ZGT6 · R07-001） |
| [r07-stm32-h7-wiring-002.md](./r07-stm32-h7-wiring-002.md) | 模块接线 | stm32-h7 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32H7 模块接线速查表：双 Bank 交换与回滚（Nucleo-H743ZI2 · R07-002） |
| [r07-stm32-h7-wiring-003.md](./r07-stm32-h7-wiring-003.md) | 模块接线 | stm32-h7 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32H7 模块接线速查表：模拟记录与垃圾回收（STM32H745ZIT6（双核） · R07-003） |
| [r07-stm32-h7-wiring-004.md](./r07-stm32-h7-wiring-004.md) | 模块接线 | stm32-h7 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32H7 模块接线速查表：USB DFU 升级（STM32H743ZIT6 · R07-004） |
| [r07-stm32-h7-wiring-005.md](./r07-stm32-h7-wiring-005.md) | 模块接线 | stm32-h7 | 分区表与启动布局：链接脚本与 Flash 偏移 | STM32H7 模块接线速查表：链接脚本与 Flash 偏移（STM32H750VBT6 · R07-005） |
| [r07-stm32-h7-wiring-006.md](./r07-stm32-h7-wiring-006.md) | 模块接线 | stm32-h7 | 文件系统与掉电一致性：目录项与掉电恢复 | STM32H7 模块接线速查表：目录项与掉电恢复（STM32H723ZGT6 · R07-006） |
| [r07-stm32-h7-toolchain-001.md](./r07-stm32-h7-toolchain-001.md) | 工具链命令 | stm32-h7 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32H7 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-H743ZI2 · R07-001） |
| [r07-stm32-h7-toolchain-002.md](./r07-stm32-h7-toolchain-002.md) | 工具链命令 | stm32-h7 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32H7 工具链命令速查表：Bootloader 自身升级（STM32H745ZIT6（双核） · R07-002） |
| [r07-stm32-h7-toolchain-003.md](./r07-stm32-h7-toolchain-003.md) | 工具链命令 | stm32-h7 | 分区表与启动布局：参数页双备份 | STM32H7 工具链命令速查表：参数页双备份（STM32H743ZIT6 · R07-003） |
| [r07-stm32-h7-toolchain-004.md](./r07-stm32-h7-toolchain-004.md) | 工具链命令 | stm32-h7 | 文件系统与掉电一致性：初始化失败排查 | STM32H7 工具链命令速查表：初始化失败排查（STM32H750VBT6 · R07-004） |
| [r07-stm32-h7-toolchain-005.md](./r07-stm32-h7-toolchain-005.md) | 工具链命令 | stm32-h7 | Flash 读写与擦除：SPI 时序与上拉 | STM32H7 工具链命令速查表：SPI 时序与上拉（STM32H723ZGT6 · R07-005） |
| [r07-stm32-h7-toolchain-006.md](./r07-stm32-h7-toolchain-006.md) | 工具链命令 | stm32-h7 | EEPROM/NVS 配置存储：掉电配置原子写 | STM32H7 工具链命令速查表：掉电配置原子写（Nucleo-H743ZI2 · R07-006） |
| [r07-stm32-h7-toolchain-007.md](./r07-stm32-h7-toolchain-007.md) | 工具链命令 | stm32-h7 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | STM32H7 工具链命令速查表：升级状态机与断电恢复（STM32H745ZIT6（双核） · R07-007） |
| [r07-stm32-h7-toolchain-008.md](./r07-stm32-h7-toolchain-008.md) | 工具链命令 | stm32-h7 | 分区表与启动布局：扇区与分区边界对齐 | STM32H7 工具链命令速查表：扇区与分区边界对齐（STM32H743ZIT6 · R07-008） |
| [r07-stm32-h7-error-001.md](./r07-stm32-h7-error-001.md) | 错误码 | stm32-h7 | 分区表与启动布局：分区标签命名 | STM32H7 错误码速查表：分区标签命名（STM32H745ZIT6（双核） · R07-001） |
| [r07-stm32-h7-error-002.md](./r07-stm32-h7-error-002.md) | 错误码 | stm32-h7 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32H7 错误码速查表：磨损均衡与块分配（STM32H743ZIT6 · R07-002） |
| [r07-stm32-h7-error-003.md](./r07-stm32-h7-error-003.md) | 错误码 | stm32-h7 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32H7 错误码速查表：容量识别与 0x9F 命令（STM32H750VBT6 · R07-003） |
| [r07-stm32-h7-error-004.md](./r07-stm32-h7-error-004.md) | 错误码 | stm32-h7 | EEPROM/NVS 配置存储：配置版本迁移 | STM32H7 错误码速查表：配置版本迁移（STM32H723ZGT6 · R07-004） |
| [r07-stm32-h7-error-005.md](./r07-stm32-h7-error-005.md) | 错误码 | stm32-h7 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32H7 错误码速查表：升级前后配置保留（Nucleo-H743ZI2 · R07-005） |
| [r07-stm32-h7-error-006.md](./r07-stm32-h7-error-006.md) | 错误码 | stm32-h7 | 分区表与启动布局：分区容量计算 | STM32H7 错误码速查表：分区容量计算（STM32H745ZIT6（双核） · R07-006） |
| [r07-stm32-h7-error-007.md](./r07-stm32-h7-error-007.md) | 错误码 | stm32-h7 | 文件系统与掉电一致性：文件系统块大小 | STM32H7 错误码速查表：文件系统块大小（STM32H743ZIT6 · R07-007） |
| [r07-stm32-h7-api-001.md](./r07-stm32-h7-api-001.md) | API 对照 | stm32-h7 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32H7 API 对照速查表：Flash 寿命与数据保持（STM32H743ZIT6 · R07-001） |
| [r07-stm32-h7-api-002.md](./r07-stm32-h7-api-002.md) | API 对照 | stm32-h7 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32H7 API 对照速查表：配置区对齐与填充（STM32H750VBT6 · R07-002） |
| [r07-stm32-h7-api-003.md](./r07-stm32-h7-api-003.md) | API 对照 | stm32-h7 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32H7 API 对照速查表：升级日志与上报（STM32H723ZGT6 · R07-003） |
| [r07-stm32-h7-api-004.md](./r07-stm32-h7-api-004.md) | API 对照 | stm32-h7 | 分区表与启动布局：FATFS 分区对齐 | STM32H7 API 对照速查表：FATFS 分区对齐（Nucleo-H743ZI2 · R07-004） |
| [r07-stm32-h7-api-005.md](./r07-stm32-h7-api-005.md) | API 对照 | stm32-h7 | 文件系统与掉电一致性：文件系统日志模式 | STM32H7 API 对照速查表：文件系统日志模式（STM32H745ZIT6（双核） · R07-005） |
| [r07-stm32-h7-api-006.md](./r07-stm32-h7-api-006.md) | API 对照 | stm32-h7 | Flash 读写与擦除：外部 Flash 供电与去耦 | STM32H7 API 对照速查表：外部 Flash 供电与去耦（STM32H743ZIT6 · R07-006） |
| [r07-stm32-h7-api-007.md](./r07-stm32-h7-api-007.md) | API 对照 | stm32-h7 | EEPROM/NVS 配置存储：选项字节与 OTP 存储 | STM32H7 API 对照速查表：选项字节与 OTP 存储（STM32H750VBT6 · R07-007） |
| [r07-stm32-h7-porting-001.md](./r07-stm32-h7-porting-001.md) | 移植/验证 | stm32-h7 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32H7 移植/验证速查表：从 STM32WB 迁到 STM32H7——密文固件与解密（STM32WB → STM32H7 · R07-001） |
| [r07-stm32-h7-porting-002.md](./r07-stm32-h7-porting-002.md) | 移植/验证 | stm32-h7 | 分区表与启动布局：分区表与链接脚本 | STM32H7 移植/验证速查表：从 STM32L5 迁到 STM32H7——分区表与链接脚本（STM32L5 → STM32H7 · R07-002） |
| [r07-stm32-h7-porting-003.md](./r07-stm32-h7-porting-003.md) | 移植/验证 | stm32-h7 | 文件系统与掉电一致性：分区格式化 | STM32H7 移植/验证速查表：从 STM32F1 迁到 STM32H7——分区格式化（STM32F1 → STM32H7 · R07-003） |
| [r07-stm32-h7-porting-004.md](./r07-stm32-h7-porting-004.md) | 移植/验证 | stm32-h7 | Flash 读写与擦除：量产烧录与校验 | STM32H7 移植/验证速查表：从 STM32F4 迁到 STM32H7——量产烧录与校验（STM32F4 → STM32H7 · R07-004） |
| [r07-stm32-h7-porting-005.md](./r07-stm32-h7-porting-005.md) | 移植/验证 | stm32-h7 | EEPROM/NVS 配置存储：配置回滚与默认值 | STM32H7 移植/验证速查表：从 STM32F0 迁到 STM32H7——配置回滚与默认值（STM32F0 → STM32H7 · R07-005） |
| [r07-stm32-l0-pinout-001.md](./r07-stm32-l0-pinout-001.md) | 引脚映射 | stm32-l0 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32L0 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32L053R8T6 · R07-001） |
| [r07-stm32-l0-pinout-002.md](./r07-stm32-l0-pinout-002.md) | 引脚映射 | stm32-l0 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32L0 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32L073RZT6 · R07-002） |
| [r07-stm32-l0-pinout-003.md](./r07-stm32-l0-pinout-003.md) | 引脚映射 | stm32-l0 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32L0 引脚映射速查表：A/B 双分区 OTA（STM32L010F4P6 · R07-003） |
| [r07-stm32-l0-pinout-004.md](./r07-stm32-l0-pinout-004.md) | 引脚映射 | stm32-l0 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32L0 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-L053R8 · R07-004） |
| [r07-stm32-l0-pinout-005.md](./r07-stm32-l0-pinout-005.md) | 引脚映射 | stm32-l0 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32L0 引脚映射速查表：LittleFS 挂载与恢复（STM32L031K6T6 · R07-005） |
| [r07-stm32-l0-pinout-006.md](./r07-stm32-l0-pinout-006.md) | 引脚映射 | stm32-l0 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32L0 引脚映射速查表：QSPI 四线模式与模式位（STM32L053R8T6 · R07-006） |
| [r07-stm32-l0-periph-001.md](./r07-stm32-l0-periph-001.md) | 外设/寄存器 | stm32-l0 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32L0 外设/寄存器速查表：USB DFU 升级（STM32L073RZT6 · R07-001） |
| [r07-stm32-l0-periph-002.md](./r07-stm32-l0-periph-002.md) | 外设/寄存器 | stm32-l0 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32L0 外设/寄存器速查表：启动标志与 A/B 槽位（STM32L010F4P6 · R07-002） |
| [r07-stm32-l0-periph-003.md](./r07-stm32-l0-periph-003.md) | 外设/寄存器 | stm32-l0 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32L0 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-L053R8 · R07-003） |
| [r07-stm32-l0-periph-004.md](./r07-stm32-l0-periph-004.md) | 外设/寄存器 | stm32-l0 | Flash 读写与擦除：写保护与状态寄存器 | STM32L0 外设/寄存器速查表：写保护与状态寄存器（STM32L031K6T6 · R07-004） |
| [r07-stm32-l0-periph-005.md](./r07-stm32-l0-periph-005.md) | 外设/寄存器 | stm32-l0 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32L0 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L053R8T6 · R07-005） |
| [r07-stm32-l0-periph-006.md](./r07-stm32-l0-periph-006.md) | 外设/寄存器 | stm32-l0 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32L0 外设/寄存器速查表：UART IAP 升级（STM32L073RZT6 · R07-006） |
| [r07-stm32-l0-wiring-001.md](./r07-stm32-l0-wiring-001.md) | 模块接线 | stm32-l0 | 文件系统与掉电一致性：临时文件写后替换 | STM32L0 模块接线速查表：临时文件写后替换（STM32L010F4P6 · R07-001） |
| [r07-stm32-l0-wiring-002.md](./r07-stm32-l0-wiring-002.md) | 模块接线 | stm32-l0 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32L0 模块接线速查表：双 Bank 交换与回滚（Nucleo-L053R8 · R07-002） |
| [r07-stm32-l0-wiring-003.md](./r07-stm32-l0-wiring-003.md) | 模块接线 | stm32-l0 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32L0 模块接线速查表：模拟记录与垃圾回收（STM32L031K6T6 · R07-003） |
| [r07-stm32-l0-toolchain-001.md](./r07-stm32-l0-toolchain-001.md) | 工具链命令 | stm32-l0 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32L0 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-L053R8 · R07-001） |
| [r07-stm32-l0-toolchain-002.md](./r07-stm32-l0-toolchain-002.md) | 工具链命令 | stm32-l0 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32L0 工具链命令速查表：Bootloader 自身升级（STM32L031K6T6 · R07-002） |
| [r07-stm32-l0-toolchain-003.md](./r07-stm32-l0-toolchain-003.md) | 工具链命令 | stm32-l0 | 分区表与启动布局：参数页双备份 | STM32L0 工具链命令速查表：参数页双备份（STM32L053R8T6 · R07-003） |
| [r07-stm32-l0-toolchain-004.md](./r07-stm32-l0-toolchain-004.md) | 工具链命令 | stm32-l0 | 文件系统与掉电一致性：初始化失败排查 | STM32L0 工具链命令速查表：初始化失败排查（STM32L073RZT6 · R07-004） |
| [r07-stm32-l0-error-001.md](./r07-stm32-l0-error-001.md) | 错误码 | stm32-l0 | 分区表与启动布局：分区标签命名 | STM32L0 错误码速查表：分区标签命名（STM32L031K6T6 · R07-001） |
| [r07-stm32-l0-error-002.md](./r07-stm32-l0-error-002.md) | 错误码 | stm32-l0 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32L0 错误码速查表：磨损均衡与块分配（STM32L053R8T6 · R07-002） |
| [r07-stm32-l0-error-003.md](./r07-stm32-l0-error-003.md) | 错误码 | stm32-l0 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32L0 错误码速查表：容量识别与 0x9F 命令（STM32L073RZT6 · R07-003） |
| [r07-stm32-l0-error-004.md](./r07-stm32-l0-error-004.md) | 错误码 | stm32-l0 | EEPROM/NVS 配置存储：配置版本迁移 | STM32L0 错误码速查表：配置版本迁移（STM32L010F4P6 · R07-004） |
| [r07-stm32-l0-api-001.md](./r07-stm32-l0-api-001.md) | API 对照 | stm32-l0 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32L0 API 对照速查表：Flash 寿命与数据保持（STM32L053R8T6 · R07-001） |
| [r07-stm32-l0-api-002.md](./r07-stm32-l0-api-002.md) | API 对照 | stm32-l0 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32L0 API 对照速查表：配置区对齐与填充（STM32L073RZT6 · R07-002） |
| [r07-stm32-l0-api-003.md](./r07-stm32-l0-api-003.md) | API 对照 | stm32-l0 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32L0 API 对照速查表：升级日志与上报（STM32L010F4P6 · R07-003） |
| [r07-stm32-l0-api-004.md](./r07-stm32-l0-api-004.md) | API 对照 | stm32-l0 | 分区表与启动布局：FATFS 分区对齐 | STM32L0 API 对照速查表：FATFS 分区对齐（Nucleo-L053R8 · R07-004） |
| [r07-stm32-l0-porting-001.md](./r07-stm32-l0-porting-001.md) | 移植/验证 | stm32-l0 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32L0 移植/验证速查表：从 STM32F7 迁到 STM32L0——密文固件与解密（STM32F7 → STM32L0 · R07-001） |
| [r07-stm32-l0-porting-002.md](./r07-stm32-l0-porting-002.md) | 移植/验证 | stm32-l0 | 分区表与启动布局：分区表与链接脚本 | STM32L0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32L0——分区表与链接脚本（STM32L4/L4+ → STM32L0 · R07-002） |
| [r07-stm32-l0-porting-003.md](./r07-stm32-l0-porting-003.md) | 移植/验证 | stm32-l0 | 文件系统与掉电一致性：分区格式化 | STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——分区格式化（STM32F4 → STM32L0 · R07-003） |
| [r07-stm32-l1-pinout-001.md](./r07-stm32-l1-pinout-001.md) | 引脚映射 | stm32-l1 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32L1 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32L151C8T6 · R07-001） |
| [r07-stm32-l1-pinout-002.md](./r07-stm32-l1-pinout-002.md) | 引脚映射 | stm32-l1 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32L1 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32L152RBT6 · R07-002） |
| [r07-stm32-l1-pinout-003.md](./r07-stm32-l1-pinout-003.md) | 引脚映射 | stm32-l1 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32L1 引脚映射速查表：A/B 双分区 OTA（STM32L152RET6 · R07-003） |
| [r07-stm32-l1-pinout-004.md](./r07-stm32-l1-pinout-004.md) | 引脚映射 | stm32-l1 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32L1 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-L152RE · R07-004） |
| [r07-stm32-l1-pinout-005.md](./r07-stm32-l1-pinout-005.md) | 引脚映射 | stm32-l1 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32L1 引脚映射速查表：LittleFS 挂载与恢复（STM32L151RCT6 · R07-005） |
| [r07-stm32-l1-pinout-006.md](./r07-stm32-l1-pinout-006.md) | 引脚映射 | stm32-l1 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32L1 引脚映射速查表：QSPI 四线模式与模式位（STM32L151C8T6 · R07-006） |
| [r07-stm32-l1-pinout-007.md](./r07-stm32-l1-pinout-007.md) | 引脚映射 | stm32-l1 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32L1 引脚映射速查表：ACK 轮询与超时（STM32L152RBT6 · R07-007） |
| [r07-stm32-l1-periph-001.md](./r07-stm32-l1-periph-001.md) | 外设/寄存器 | stm32-l1 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32L1 外设/寄存器速查表：USB DFU 升级（STM32L152RBT6 · R07-001） |
| [r07-stm32-l1-periph-002.md](./r07-stm32-l1-periph-002.md) | 外设/寄存器 | stm32-l1 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32L1 外设/寄存器速查表：启动标志与 A/B 槽位（STM32L152RET6 · R07-002） |
| [r07-stm32-l1-periph-003.md](./r07-stm32-l1-periph-003.md) | 外设/寄存器 | stm32-l1 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32L1 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-L152RE · R07-003） |
| [r07-stm32-l1-periph-004.md](./r07-stm32-l1-periph-004.md) | 外设/寄存器 | stm32-l1 | Flash 读写与擦除：写保护与状态寄存器 | STM32L1 外设/寄存器速查表：写保护与状态寄存器（STM32L151RCT6 · R07-004） |
| [r07-stm32-l1-periph-005.md](./r07-stm32-l1-periph-005.md) | 外设/寄存器 | stm32-l1 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32L1 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L151C8T6 · R07-005） |
| [r07-stm32-l1-periph-006.md](./r07-stm32-l1-periph-006.md) | 外设/寄存器 | stm32-l1 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32L1 外设/寄存器速查表：UART IAP 升级（STM32L152RBT6 · R07-006） |
| [r07-stm32-l1-periph-007.md](./r07-stm32-l1-periph-007.md) | 外设/寄存器 | stm32-l1 | 分区表与启动布局：A/B 应用分区 | STM32L1 外设/寄存器速查表：A/B 应用分区（STM32L152RET6 · R07-007） |
| [r07-stm32-l1-wiring-001.md](./r07-stm32-l1-wiring-001.md) | 模块接线 | stm32-l1 | 文件系统与掉电一致性：临时文件写后替换 | STM32L1 模块接线速查表：临时文件写后替换（STM32L152RET6 · R07-001） |
| [r07-stm32-l1-wiring-002.md](./r07-stm32-l1-wiring-002.md) | 模块接线 | stm32-l1 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32L1 模块接线速查表：双 Bank 交换与回滚（Nucleo-L152RE · R07-002） |
| [r07-stm32-l1-wiring-003.md](./r07-stm32-l1-wiring-003.md) | 模块接线 | stm32-l1 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32L1 模块接线速查表：模拟记录与垃圾回收（STM32L151RCT6 · R07-003） |
| [r07-stm32-l1-wiring-004.md](./r07-stm32-l1-wiring-004.md) | 模块接线 | stm32-l1 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32L1 模块接线速查表：USB DFU 升级（STM32L151C8T6 · R07-004） |
| [r07-stm32-l1-toolchain-001.md](./r07-stm32-l1-toolchain-001.md) | 工具链命令 | stm32-l1 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32L1 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-L152RE · R07-001） |
| [r07-stm32-l1-toolchain-002.md](./r07-stm32-l1-toolchain-002.md) | 工具链命令 | stm32-l1 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32L1 工具链命令速查表：Bootloader 自身升级（STM32L151RCT6 · R07-002） |
| [r07-stm32-l1-toolchain-003.md](./r07-stm32-l1-toolchain-003.md) | 工具链命令 | stm32-l1 | 分区表与启动布局：参数页双备份 | STM32L1 工具链命令速查表：参数页双备份（STM32L151C8T6 · R07-003） |
| [r07-stm32-l1-toolchain-004.md](./r07-stm32-l1-toolchain-004.md) | 工具链命令 | stm32-l1 | 文件系统与掉电一致性：初始化失败排查 | STM32L1 工具链命令速查表：初始化失败排查（STM32L152RBT6 · R07-004） |
| [r07-stm32-l1-toolchain-005.md](./r07-stm32-l1-toolchain-005.md) | 工具链命令 | stm32-l1 | Flash 读写与擦除：SPI 时序与上拉 | STM32L1 工具链命令速查表：SPI 时序与上拉（STM32L152RET6 · R07-005） |
| [r07-stm32-l1-error-001.md](./r07-stm32-l1-error-001.md) | 错误码 | stm32-l1 | 分区表与启动布局：分区标签命名 | STM32L1 错误码速查表：分区标签命名（STM32L151RCT6 · R07-001） |
| [r07-stm32-l1-error-002.md](./r07-stm32-l1-error-002.md) | 错误码 | stm32-l1 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32L1 错误码速查表：磨损均衡与块分配（STM32L151C8T6 · R07-002） |
| [r07-stm32-l1-error-003.md](./r07-stm32-l1-error-003.md) | 错误码 | stm32-l1 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32L1 错误码速查表：容量识别与 0x9F 命令（STM32L152RBT6 · R07-003） |
| [r07-stm32-l1-error-004.md](./r07-stm32-l1-error-004.md) | 错误码 | stm32-l1 | EEPROM/NVS 配置存储：配置版本迁移 | STM32L1 错误码速查表：配置版本迁移（STM32L152RET6 · R07-004） |
| [r07-stm32-l1-error-005.md](./r07-stm32-l1-error-005.md) | 错误码 | stm32-l1 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32L1 错误码速查表：升级前后配置保留（Nucleo-L152RE · R07-005） |
| [r07-stm32-l1-api-001.md](./r07-stm32-l1-api-001.md) | API 对照 | stm32-l1 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32L1 API 对照速查表：Flash 寿命与数据保持（STM32L151C8T6 · R07-001） |
| [r07-stm32-l1-api-002.md](./r07-stm32-l1-api-002.md) | API 对照 | stm32-l1 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32L1 API 对照速查表：配置区对齐与填充（STM32L152RBT6 · R07-002） |
| [r07-stm32-l1-api-003.md](./r07-stm32-l1-api-003.md) | API 对照 | stm32-l1 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32L1 API 对照速查表：升级日志与上报（STM32L152RET6 · R07-003） |
| [r07-stm32-l1-api-004.md](./r07-stm32-l1-api-004.md) | API 对照 | stm32-l1 | 分区表与启动布局：FATFS 分区对齐 | STM32L1 API 对照速查表：FATFS 分区对齐（Nucleo-L152RE · R07-004） |
| [r07-stm32-l1-porting-001.md](./r07-stm32-l1-porting-001.md) | 移植/验证 | stm32-l1 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32L1 移植/验证速查表：从 STM32F1 迁到 STM32L1——密文固件与解密（STM32F1 → STM32L1 · R07-001） |
| [r07-stm32-l1-porting-002.md](./r07-stm32-l1-porting-002.md) | 移植/验证 | stm32-l1 | 分区表与启动布局：分区表与链接脚本 | STM32L1 移植/验证速查表：从 STM32F4 迁到 STM32L1——分区表与链接脚本（STM32F4 → STM32L1 · R07-002） |
| [r07-stm32-l1-porting-003.md](./r07-stm32-l1-porting-003.md) | 移植/验证 | stm32-l1 | 文件系统与掉电一致性：分区格式化 | STM32L1 移植/验证速查表：从 STM32MP1 迁到 STM32L1——分区格式化（STM32MP1 → STM32L1 · R07-003） |
| [r07-stm32-l4-pinout-001.md](./r07-stm32-l4-pinout-001.md) | 引脚映射 | stm32-l4 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32L4/L4+ 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32L476RGT6 · R07-001） |
| [r07-stm32-l4-pinout-002.md](./r07-stm32-l4-pinout-002.md) | 引脚映射 | stm32-l4 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32L4/L4+ 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32L476VGT6 · R07-002） |
| [r07-stm32-l4-pinout-003.md](./r07-stm32-l4-pinout-003.md) | 引脚映射 | stm32-l4 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32L4/L4+ 引脚映射速查表：A/B 双分区 OTA（STM32L431RCT6 · R07-003） |
| [r07-stm32-l4-pinout-004.md](./r07-stm32-l4-pinout-004.md) | 引脚映射 | stm32-l4 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32L4/L4+ 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-L476RG · R07-004） |
| [r07-stm32-l4-pinout-005.md](./r07-stm32-l4-pinout-005.md) | 引脚映射 | stm32-l4 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32L4/L4+ 引脚映射速查表：LittleFS 挂载与恢复（STM32L4R5ZI（L4+） · R07-005） |
| [r07-stm32-l4-pinout-006.md](./r07-stm32-l4-pinout-006.md) | 引脚映射 | stm32-l4 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32L4/L4+ 引脚映射速查表：QSPI 四线模式与模式位（STM32L476RGT6 · R07-006） |
| [r07-stm32-l4-pinout-007.md](./r07-stm32-l4-pinout-007.md) | 引脚映射 | stm32-l4 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32L4/L4+ 引脚映射速查表：ACK 轮询与超时（STM32L476VGT6 · R07-007） |
| [r07-stm32-l4-pinout-008.md](./r07-stm32-l4-pinout-008.md) | 引脚映射 | stm32-l4 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STM32L4/L4+ 引脚映射速查表：OTA 回滚与确认标志（STM32L431RCT6 · R07-008） |
| [r07-stm32-l4-pinout-009.md](./r07-stm32-l4-pinout-009.md) | 引脚映射 | stm32-l4 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | STM32L4/L4+ 引脚映射速查表：参数页/模拟 EEPROM 分区（Nucleo-L476RG · R07-009） |
| [r07-stm32-l4-periph-001.md](./r07-stm32-l4-periph-001.md) | 外设/寄存器 | stm32-l4 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32L4/L4+ 外设/寄存器速查表：USB DFU 升级（STM32L476VGT6 · R07-001） |
| [r07-stm32-l4-periph-002.md](./r07-stm32-l4-periph-002.md) | 外设/寄存器 | stm32-l4 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32L4/L4+ 外设/寄存器速查表：启动标志与 A/B 槽位（STM32L431RCT6 · R07-002） |
| [r07-stm32-l4-periph-003.md](./r07-stm32-l4-periph-003.md) | 外设/寄存器 | stm32-l4 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32L4/L4+ 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-L476RG · R07-003） |
| [r07-stm32-l4-periph-004.md](./r07-stm32-l4-periph-004.md) | 外设/寄存器 | stm32-l4 | Flash 读写与擦除：写保护与状态寄存器 | STM32L4/L4+ 外设/寄存器速查表：写保护与状态寄存器（STM32L4R5ZI（L4+） · R07-004） |
| [r07-stm32-l4-periph-005.md](./r07-stm32-l4-periph-005.md) | 外设/寄存器 | stm32-l4 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32L4/L4+ 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L476RGT6 · R07-005） |
| [r07-stm32-l4-periph-006.md](./r07-stm32-l4-periph-006.md) | 外设/寄存器 | stm32-l4 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32L4/L4+ 外设/寄存器速查表：UART IAP 升级（STM32L476VGT6 · R07-006） |
| [r07-stm32-l4-periph-007.md](./r07-stm32-l4-periph-007.md) | 外设/寄存器 | stm32-l4 | 分区表与启动布局：A/B 应用分区 | STM32L4/L4+ 外设/寄存器速查表：A/B 应用分区（STM32L431RCT6 · R07-007） |
| [r07-stm32-l4-periph-008.md](./r07-stm32-l4-periph-008.md) | 外设/寄存器 | stm32-l4 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STM32L4/L4+ 外设/寄存器速查表：外置 Flash 坏块管理（Nucleo-L476RG · R07-008） |
| [r07-stm32-l4-periph-009.md](./r07-stm32-l4-periph-009.md) | 外设/寄存器 | stm32-l4 | Flash 读写与擦除：XIP 与内存映射 | STM32L4/L4+ 外设/寄存器速查表：XIP 与内存映射（STM32L4R5ZI（L4+） · R07-009） |
| [r07-stm32-l4-wiring-001.md](./r07-stm32-l4-wiring-001.md) | 模块接线 | stm32-l4 | 文件系统与掉电一致性：临时文件写后替换 | STM32L4/L4+ 模块接线速查表：临时文件写后替换（STM32L431RCT6 · R07-001） |
| [r07-stm32-l4-wiring-002.md](./r07-stm32-l4-wiring-002.md) | 模块接线 | stm32-l4 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32L4/L4+ 模块接线速查表：双 Bank 交换与回滚（Nucleo-L476RG · R07-002） |
| [r07-stm32-l4-wiring-003.md](./r07-stm32-l4-wiring-003.md) | 模块接线 | stm32-l4 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32L4/L4+ 模块接线速查表：模拟记录与垃圾回收（STM32L4R5ZI（L4+） · R07-003） |
| [r07-stm32-l4-wiring-004.md](./r07-stm32-l4-wiring-004.md) | 模块接线 | stm32-l4 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32L4/L4+ 模块接线速查表：USB DFU 升级（STM32L476RGT6 · R07-004） |
| [r07-stm32-l4-wiring-005.md](./r07-stm32-l4-wiring-005.md) | 模块接线 | stm32-l4 | 分区表与启动布局：链接脚本与 Flash 偏移 | STM32L4/L4+ 模块接线速查表：链接脚本与 Flash 偏移（STM32L476VGT6 · R07-005） |
| [r07-stm32-l4-toolchain-001.md](./r07-stm32-l4-toolchain-001.md) | 工具链命令 | stm32-l4 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32L4/L4+ 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-L476RG · R07-001） |
| [r07-stm32-l4-toolchain-002.md](./r07-stm32-l4-toolchain-002.md) | 工具链命令 | stm32-l4 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（STM32L4R5ZI（L4+） · R07-002） |
| [r07-stm32-l4-toolchain-003.md](./r07-stm32-l4-toolchain-003.md) | 工具链命令 | stm32-l4 | 分区表与启动布局：参数页双备份 | STM32L4/L4+ 工具链命令速查表：参数页双备份（STM32L476RGT6 · R07-003） |
| [r07-stm32-l4-toolchain-004.md](./r07-stm32-l4-toolchain-004.md) | 工具链命令 | stm32-l4 | 文件系统与掉电一致性：初始化失败排查 | STM32L4/L4+ 工具链命令速查表：初始化失败排查（STM32L476VGT6 · R07-004） |
| [r07-stm32-l4-toolchain-005.md](./r07-stm32-l4-toolchain-005.md) | 工具链命令 | stm32-l4 | Flash 读写与擦除：SPI 时序与上拉 | STM32L4/L4+ 工具链命令速查表：SPI 时序与上拉（STM32L431RCT6 · R07-005） |
| [r07-stm32-l4-toolchain-006.md](./r07-stm32-l4-toolchain-006.md) | 工具链命令 | stm32-l4 | EEPROM/NVS 配置存储：掉电配置原子写 | STM32L4/L4+ 工具链命令速查表：掉电配置原子写（Nucleo-L476RG · R07-006） |
| [r07-stm32-l4-error-001.md](./r07-stm32-l4-error-001.md) | 错误码 | stm32-l4 | 分区表与启动布局：分区标签命名 | STM32L4/L4+ 错误码速查表：分区标签命名（STM32L4R5ZI（L4+） · R07-001） |
| [r07-stm32-l4-error-002.md](./r07-stm32-l4-error-002.md) | 错误码 | stm32-l4 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32L4/L4+ 错误码速查表：磨损均衡与块分配（STM32L476RGT6 · R07-002） |
| [r07-stm32-l4-error-003.md](./r07-stm32-l4-error-003.md) | 错误码 | stm32-l4 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令（STM32L476VGT6 · R07-003） |
| [r07-stm32-l4-error-004.md](./r07-stm32-l4-error-004.md) | 错误码 | stm32-l4 | EEPROM/NVS 配置存储：配置版本迁移 | STM32L4/L4+ 错误码速查表：配置版本迁移（STM32L431RCT6 · R07-004） |
| [r07-stm32-l4-error-005.md](./r07-stm32-l4-error-005.md) | 错误码 | stm32-l4 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STM32L4/L4+ 错误码速查表：升级前后配置保留（Nucleo-L476RG · R07-005） |
| [r07-stm32-l4-error-006.md](./r07-stm32-l4-error-006.md) | 错误码 | stm32-l4 | 分区表与启动布局：分区容量计算 | STM32L4/L4+ 错误码速查表：分区容量计算（STM32L4R5ZI（L4+） · R07-006） |
| [r07-stm32-l4-api-001.md](./r07-stm32-l4-api-001.md) | API 对照 | stm32-l4 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32L4/L4+ API 对照速查表：Flash 寿命与数据保持（STM32L476RGT6 · R07-001） |
| [r07-stm32-l4-api-002.md](./r07-stm32-l4-api-002.md) | API 对照 | stm32-l4 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32L4/L4+ API 对照速查表：配置区对齐与填充（STM32L476VGT6 · R07-002） |
| [r07-stm32-l4-api-003.md](./r07-stm32-l4-api-003.md) | API 对照 | stm32-l4 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32L4/L4+ API 对照速查表：升级日志与上报（STM32L431RCT6 · R07-003） |
| [r07-stm32-l4-api-004.md](./r07-stm32-l4-api-004.md) | API 对照 | stm32-l4 | 分区表与启动布局：FATFS 分区对齐 | STM32L4/L4+ API 对照速查表：FATFS 分区对齐（Nucleo-L476RG · R07-004） |
| [r07-stm32-l4-api-005.md](./r07-stm32-l4-api-005.md) | API 对照 | stm32-l4 | 文件系统与掉电一致性：文件系统日志模式 | STM32L4/L4+ API 对照速查表：文件系统日志模式（STM32L4R5ZI（L4+） · R07-005） |
| [r07-stm32-l4-api-006.md](./r07-stm32-l4-api-006.md) | API 对照 | stm32-l4 | Flash 读写与擦除：外部 Flash 供电与去耦 | STM32L4/L4+ API 对照速查表：外部 Flash 供电与去耦（STM32L476RGT6 · R07-006） |
| [r07-stm32-l4-porting-001.md](./r07-stm32-l4-porting-001.md) | 移植/验证 | stm32-l4 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32L4/L4+ 移植/验证速查表：从 STM32F2 迁到 STM32L4/L4+——密文固件与解密（STM32F2 → STM32L4/L4+ · R07-001） |
| [r07-stm32-l4-porting-002.md](./r07-stm32-l4-porting-002.md) | 移植/验证 | stm32-l4 | 分区表与启动布局：分区表与链接脚本 | STM32L4/L4+ 移植/验证速查表：从 STM32F7 迁到 STM32L4/L4+——分区表与链接脚本（STM32F7 → STM32L4/L4+ · R07-002） |
| [r07-stm32-l4-porting-003.md](./r07-stm32-l4-porting-003.md) | 移植/验证 | stm32-l4 | 文件系统与掉电一致性：分区格式化 | STM32L4/L4+ 移植/验证速查表：从 STM32F0 迁到 STM32L4/L4+——分区格式化（STM32F0 → STM32L4/L4+ · R07-003） |
| [r07-stm32-l4-porting-004.md](./r07-stm32-l4-porting-004.md) | 移植/验证 | stm32-l4 | Flash 读写与擦除：量产烧录与校验 | STM32L4/L4+ 移植/验证速查表：从 STM32F7 迁到 STM32L4/L4+——量产烧录与校验（STM32F7 → STM32L4/L4+ · R07-004） |
| [r07-stm32-l5-pinout-001.md](./r07-stm32-l5-pinout-001.md) | 引脚映射 | stm32-l5 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32L5 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32L552ZET6 · R07-001） |
| [r07-stm32-l5-pinout-002.md](./r07-stm32-l5-pinout-002.md) | 引脚映射 | stm32-l5 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32L5 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32L562QEI6 · R07-002） |
| [r07-stm32-l5-pinout-003.md](./r07-stm32-l5-pinout-003.md) | 引脚映射 | stm32-l5 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32L5 引脚映射速查表：A/B 双分区 OTA（STM32L552CET6 · R07-003） |
| [r07-stm32-l5-pinout-004.md](./r07-stm32-l5-pinout-004.md) | 引脚映射 | stm32-l5 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32L5 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-L552ZE-Q · R07-004） |
| [r07-stm32-l5-pinout-005.md](./r07-stm32-l5-pinout-005.md) | 引脚映射 | stm32-l5 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32L5 引脚映射速查表：LittleFS 挂载与恢复（STM32L562RET6 · R07-005） |
| [r07-stm32-l5-pinout-006.md](./r07-stm32-l5-pinout-006.md) | 引脚映射 | stm32-l5 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32L5 引脚映射速查表：QSPI 四线模式与模式位（STM32L552ZET6 · R07-006） |
| [r07-stm32-l5-periph-001.md](./r07-stm32-l5-periph-001.md) | 外设/寄存器 | stm32-l5 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32L5 外设/寄存器速查表：USB DFU 升级（STM32L562QEI6 · R07-001） |
| [r07-stm32-l5-periph-002.md](./r07-stm32-l5-periph-002.md) | 外设/寄存器 | stm32-l5 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32L5 外设/寄存器速查表：启动标志与 A/B 槽位（STM32L552CET6 · R07-002） |
| [r07-stm32-l5-periph-003.md](./r07-stm32-l5-periph-003.md) | 外设/寄存器 | stm32-l5 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32L5 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-L552ZE-Q · R07-003） |
| [r07-stm32-l5-periph-004.md](./r07-stm32-l5-periph-004.md) | 外设/寄存器 | stm32-l5 | Flash 读写与擦除：写保护与状态寄存器 | STM32L5 外设/寄存器速查表：写保护与状态寄存器（STM32L562RET6 · R07-004） |
| [r07-stm32-l5-periph-005.md](./r07-stm32-l5-periph-005.md) | 外设/寄存器 | stm32-l5 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32L5 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L552ZET6 · R07-005） |
| [r07-stm32-l5-periph-006.md](./r07-stm32-l5-periph-006.md) | 外设/寄存器 | stm32-l5 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32L5 外设/寄存器速查表：UART IAP 升级（STM32L562QEI6 · R07-006） |
| [r07-stm32-l5-wiring-001.md](./r07-stm32-l5-wiring-001.md) | 模块接线 | stm32-l5 | 文件系统与掉电一致性：临时文件写后替换 | STM32L5 模块接线速查表：临时文件写后替换（STM32L552CET6 · R07-001） |
| [r07-stm32-l5-wiring-002.md](./r07-stm32-l5-wiring-002.md) | 模块接线 | stm32-l5 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32L5 模块接线速查表：双 Bank 交换与回滚（Nucleo-L552ZE-Q · R07-002） |
| [r07-stm32-l5-wiring-003.md](./r07-stm32-l5-wiring-003.md) | 模块接线 | stm32-l5 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32L5 模块接线速查表：模拟记录与垃圾回收（STM32L562RET6 · R07-003） |
| [r07-stm32-l5-toolchain-001.md](./r07-stm32-l5-toolchain-001.md) | 工具链命令 | stm32-l5 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32L5 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-L552ZE-Q · R07-001） |
| [r07-stm32-l5-toolchain-002.md](./r07-stm32-l5-toolchain-002.md) | 工具链命令 | stm32-l5 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32L5 工具链命令速查表：Bootloader 自身升级（STM32L562RET6 · R07-002） |
| [r07-stm32-l5-toolchain-003.md](./r07-stm32-l5-toolchain-003.md) | 工具链命令 | stm32-l5 | 分区表与启动布局：参数页双备份 | STM32L5 工具链命令速查表：参数页双备份（STM32L552ZET6 · R07-003） |
| [r07-stm32-l5-toolchain-004.md](./r07-stm32-l5-toolchain-004.md) | 工具链命令 | stm32-l5 | 文件系统与掉电一致性：初始化失败排查 | STM32L5 工具链命令速查表：初始化失败排查（STM32L562QEI6 · R07-004） |
| [r07-stm32-l5-error-001.md](./r07-stm32-l5-error-001.md) | 错误码 | stm32-l5 | 分区表与启动布局：分区标签命名 | STM32L5 错误码速查表：分区标签命名（STM32L562RET6 · R07-001） |
| [r07-stm32-l5-error-002.md](./r07-stm32-l5-error-002.md) | 错误码 | stm32-l5 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32L5 错误码速查表：磨损均衡与块分配（STM32L552ZET6 · R07-002） |
| [r07-stm32-l5-error-003.md](./r07-stm32-l5-error-003.md) | 错误码 | stm32-l5 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32L5 错误码速查表：容量识别与 0x9F 命令（STM32L562QEI6 · R07-003） |
| [r07-stm32-l5-error-004.md](./r07-stm32-l5-error-004.md) | 错误码 | stm32-l5 | EEPROM/NVS 配置存储：配置版本迁移 | STM32L5 错误码速查表：配置版本迁移（STM32L552CET6 · R07-004） |
| [r07-stm32-l5-api-001.md](./r07-stm32-l5-api-001.md) | API 对照 | stm32-l5 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32L5 API 对照速查表：Flash 寿命与数据保持（STM32L552ZET6 · R07-001） |
| [r07-stm32-l5-api-002.md](./r07-stm32-l5-api-002.md) | API 对照 | stm32-l5 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32L5 API 对照速查表：配置区对齐与填充（STM32L562QEI6 · R07-002） |
| [r07-stm32-l5-api-003.md](./r07-stm32-l5-api-003.md) | API 对照 | stm32-l5 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32L5 API 对照速查表：升级日志与上报（STM32L552CET6 · R07-003） |
| [r07-stm32-l5-api-004.md](./r07-stm32-l5-api-004.md) | API 对照 | stm32-l5 | 分区表与启动布局：FATFS 分区对齐 | STM32L5 API 对照速查表：FATFS 分区对齐（Nucleo-L552ZE-Q · R07-004） |
| [r07-stm32-l5-porting-001.md](./r07-stm32-l5-porting-001.md) | 移植/验证 | stm32-l5 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32L5 移植/验证速查表：从 STM32F1 迁到 STM32L5——密文固件与解密（STM32F1 → STM32L5 · R07-001） |
| [r07-stm32-l5-porting-002.md](./r07-stm32-l5-porting-002.md) | 移植/验证 | stm32-l5 | 分区表与启动布局：分区表与链接脚本 | STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——分区表与链接脚本（STM32H7 → STM32L5 · R07-002） |
| [r07-stm32-l5-porting-003.md](./r07-stm32-l5-porting-003.md) | 移植/验证 | stm32-l5 | 文件系统与掉电一致性：分区格式化 | STM32L5 移植/验证速查表：从 STM32L1 迁到 STM32L5——分区格式化（STM32L1 → STM32L5 · R07-003） |
| [r07-stm32-mp1-pinout-001.md](./r07-stm32-mp1-pinout-001.md) | 引脚映射 | stm32-mp1 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32MP1 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32MP157A-DK1 · R07-001） |
| [r07-stm32-mp1-pinout-002.md](./r07-stm32-mp1-pinout-002.md) | 引脚映射 | stm32-mp1 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32MP1 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32MP157C-DK2 · R07-002） |
| [r07-stm32-mp1-pinout-003.md](./r07-stm32-mp1-pinout-003.md) | 引脚映射 | stm32-mp1 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32MP1 引脚映射速查表：A/B 双分区 OTA（STM32MP157F-DK2 · R07-003） |
| [r07-stm32-mp1-pinout-004.md](./r07-stm32-mp1-pinout-004.md) | 引脚映射 | stm32-mp1 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32MP1 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32MP135F-DK · R07-004） |
| [r07-stm32-mp1-pinout-005.md](./r07-stm32-mp1-pinout-005.md) | 引脚映射 | stm32-mp1 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32MP1 引脚映射速查表：LittleFS 挂载与恢复（STM32MP157AAC · R07-005） |
| [r07-stm32-mp1-periph-001.md](./r07-stm32-mp1-periph-001.md) | 外设/寄存器 | stm32-mp1 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32MP1 外设/寄存器速查表：USB DFU 升级（STM32MP157C-DK2 · R07-001） |
| [r07-stm32-mp1-periph-002.md](./r07-stm32-mp1-periph-002.md) | 外设/寄存器 | stm32-mp1 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32MP1 外设/寄存器速查表：启动标志与 A/B 槽位（STM32MP157F-DK2 · R07-002） |
| [r07-stm32-mp1-periph-003.md](./r07-stm32-mp1-periph-003.md) | 外设/寄存器 | stm32-mp1 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32MP1 外设/寄存器速查表：外置 Flash 只读镜像（STM32MP135F-DK · R07-003） |
| [r07-stm32-mp1-periph-004.md](./r07-stm32-mp1-periph-004.md) | 外设/寄存器 | stm32-mp1 | Flash 读写与擦除：写保护与状态寄存器 | STM32MP1 外设/寄存器速查表：写保护与状态寄存器（STM32MP157AAC · R07-004） |
| [r07-stm32-mp1-periph-005.md](./r07-stm32-mp1-periph-005.md) | 外设/寄存器 | stm32-mp1 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32MP1 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32MP157A-DK1 · R07-005） |
| [r07-stm32-mp1-wiring-001.md](./r07-stm32-mp1-wiring-001.md) | 模块接线 | stm32-mp1 | 文件系统与掉电一致性：临时文件写后替换 | STM32MP1 模块接线速查表：临时文件写后替换（STM32MP157F-DK2 · R07-001） |
| [r07-stm32-mp1-wiring-002.md](./r07-stm32-mp1-wiring-002.md) | 模块接线 | stm32-mp1 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32MP1 模块接线速查表：双 Bank 交换与回滚（STM32MP135F-DK · R07-002） |
| [r07-stm32-mp1-wiring-003.md](./r07-stm32-mp1-wiring-003.md) | 模块接线 | stm32-mp1 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32MP1 模块接线速查表：模拟记录与垃圾回收（STM32MP157AAC · R07-003） |
| [r07-stm32-mp1-toolchain-001.md](./r07-stm32-mp1-toolchain-001.md) | 工具链命令 | stm32-mp1 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32MP1 工具链命令速查表：EEPROM 模拟写入策略（STM32MP135F-DK · R07-001） |
| [r07-stm32-mp1-toolchain-002.md](./r07-stm32-mp1-toolchain-002.md) | 工具链命令 | stm32-mp1 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32MP1 工具链命令速查表：Bootloader 自身升级（STM32MP157AAC · R07-002） |
| [r07-stm32-mp1-toolchain-003.md](./r07-stm32-mp1-toolchain-003.md) | 工具链命令 | stm32-mp1 | 分区表与启动布局：参数页双备份 | STM32MP1 工具链命令速查表：参数页双备份（STM32MP157A-DK1 · R07-003） |
| [r07-stm32-mp1-toolchain-004.md](./r07-stm32-mp1-toolchain-004.md) | 工具链命令 | stm32-mp1 | 文件系统与掉电一致性：初始化失败排查 | STM32MP1 工具链命令速查表：初始化失败排查（STM32MP157C-DK2 · R07-004） |
| [r07-stm32-mp1-error-001.md](./r07-stm32-mp1-error-001.md) | 错误码 | stm32-mp1 | 分区表与启动布局：分区标签命名 | STM32MP1 错误码速查表：分区标签命名（STM32MP157AAC · R07-001） |
| [r07-stm32-mp1-error-002.md](./r07-stm32-mp1-error-002.md) | 错误码 | stm32-mp1 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32MP1 错误码速查表：磨损均衡与块分配（STM32MP157A-DK1 · R07-002） |
| [r07-stm32-mp1-error-003.md](./r07-stm32-mp1-error-003.md) | 错误码 | stm32-mp1 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32MP1 错误码速查表：容量识别与 0x9F 命令（STM32MP157C-DK2 · R07-003） |
| [r07-stm32-mp1-api-001.md](./r07-stm32-mp1-api-001.md) | API 对照 | stm32-mp1 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32MP1 API 对照速查表：Flash 寿命与数据保持（STM32MP157A-DK1 · R07-001） |
| [r07-stm32-mp1-api-002.md](./r07-stm32-mp1-api-002.md) | API 对照 | stm32-mp1 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32MP1 API 对照速查表：配置区对齐与填充（STM32MP157C-DK2 · R07-002） |
| [r07-stm32-mp1-api-003.md](./r07-stm32-mp1-api-003.md) | API 对照 | stm32-mp1 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32MP1 API 对照速查表：升级日志与上报（STM32MP157F-DK2 · R07-003） |
| [r07-stm32-mp1-porting-001.md](./r07-stm32-mp1-porting-001.md) | 移植/验证 | stm32-mp1 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32MP1 移植/验证速查表：从 STM32F0 迁到 STM32MP1——密文固件与解密（STM32F0 → STM32MP1 · R07-001） |
| [r07-stm32-mp1-porting-002.md](./r07-stm32-mp1-porting-002.md) | 移植/验证 | stm32-mp1 | 分区表与启动布局：分区表与链接脚本 | STM32MP1 移植/验证速查表：从 STM32WB 迁到 STM32MP1——分区表与链接脚本（STM32WB → STM32MP1 · R07-002） |
| [r07-stm32-u0-u5-pinout-001.md](./r07-stm32-u0-u5-pinout-001.md) | 引脚映射 | stm32-u0-u5 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32U0 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32U083RCT6 · R07-001） |
| [r07-stm32-u0-u5-pinout-002.md](./r07-stm32-u0-u5-pinout-002.md) | 引脚映射 | stm32-u0-u5 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32U5 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32U545CET6 · R07-002） |
| [r07-stm32-u0-u5-pinout-003.md](./r07-stm32-u0-u5-pinout-003.md) | 引脚映射 | stm32-u0-u5 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32U5 引脚映射速查表：A/B 双分区 OTA（STM32U575ZIT6 · R07-003） |
| [r07-stm32-u0-u5-pinout-004.md](./r07-stm32-u0-u5-pinout-004.md) | 引脚映射 | stm32-u0-u5 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32U5 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32U599J-DK · R07-004） |
| [r07-stm32-u0-u5-pinout-005.md](./r07-stm32-u0-u5-pinout-005.md) | 引脚映射 | stm32-u0-u5 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32U5 引脚映射速查表：LittleFS 挂载与恢复（Nucleo-U575ZI-Q · R07-005） |
| [r07-stm32-u0-u5-pinout-006.md](./r07-stm32-u0-u5-pinout-006.md) | 引脚映射 | stm32-u0-u5 | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32U0 引脚映射速查表：QSPI 四线模式与模式位（STM32U083RCT6 · R07-006） |
| [r07-stm32-u0-u5-pinout-007.md](./r07-stm32-u0-u5-pinout-007.md) | 引脚映射 | stm32-u0-u5 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32U5 引脚映射速查表：ACK 轮询与超时（STM32U545CET6 · R07-007） |
| [r07-stm32-u0-u5-periph-001.md](./r07-stm32-u0-u5-periph-001.md) | 外设/寄存器 | stm32-u0-u5 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32U5 外设/寄存器速查表：USB DFU 升级（STM32U545CET6 · R07-001） |
| [r07-stm32-u0-u5-periph-002.md](./r07-stm32-u0-u5-periph-002.md) | 外设/寄存器 | stm32-u0-u5 | 分区表与启动布局：启动标志与 A/B 槽位 | STM32U5 外设/寄存器速查表：启动标志与 A/B 槽位（STM32U575ZIT6 · R07-002） |
| [r07-stm32-u0-u5-periph-003.md](./r07-stm32-u0-u5-periph-003.md) | 外设/寄存器 | stm32-u0-u5 | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32U5 外设/寄存器速查表：外置 Flash 只读镜像（STM32U599J-DK · R07-003） |
| [r07-stm32-u0-u5-periph-004.md](./r07-stm32-u0-u5-periph-004.md) | 外设/寄存器 | stm32-u0-u5 | Flash 读写与擦除：写保护与状态寄存器 | STM32U5 外设/寄存器速查表：写保护与状态寄存器（Nucleo-U575ZI-Q · R07-004） |
| [r07-stm32-u0-u5-periph-005.md](./r07-stm32-u0-u5-periph-005.md) | 外设/寄存器 | stm32-u0-u5 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32U0 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32U083RCT6 · R07-005） |
| [r07-stm32-u0-u5-periph-006.md](./r07-stm32-u0-u5-periph-006.md) | 外设/寄存器 | stm32-u0-u5 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32U5 外设/寄存器速查表：UART IAP 升级（STM32U545CET6 · R07-006） |
| [r07-stm32-u0-u5-periph-007.md](./r07-stm32-u0-u5-periph-007.md) | 外设/寄存器 | stm32-u0-u5 | 分区表与启动布局：A/B 应用分区 | STM32U5 外设/寄存器速查表：A/B 应用分区（STM32U575ZIT6 · R07-007） |
| [r07-stm32-u0-u5-wiring-001.md](./r07-stm32-u0-u5-wiring-001.md) | 模块接线 | stm32-u0-u5 | 文件系统与掉电一致性：临时文件写后替换 | STM32U5 模块接线速查表：临时文件写后替换（STM32U575ZIT6 · R07-001） |
| [r07-stm32-u0-u5-wiring-002.md](./r07-stm32-u0-u5-wiring-002.md) | 模块接线 | stm32-u0-u5 | Flash 读写与擦除：双 Bank 交换与回滚 | STM32U5 模块接线速查表：双 Bank 交换与回滚（STM32U599J-DK · R07-002） |
| [r07-stm32-u0-u5-wiring-003.md](./r07-stm32-u0-u5-wiring-003.md) | 模块接线 | stm32-u0-u5 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32U5 模块接线速查表：模拟记录与垃圾回收（Nucleo-U575ZI-Q · R07-003） |
| [r07-stm32-u0-u5-wiring-004.md](./r07-stm32-u0-u5-wiring-004.md) | 模块接线 | stm32-u0-u5 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32U0 模块接线速查表：USB DFU 升级（STM32U083RCT6 · R07-004） |
| [r07-stm32-u0-u5-toolchain-001.md](./r07-stm32-u0-u5-toolchain-001.md) | 工具链命令 | stm32-u0-u5 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32U5 工具链命令速查表：EEPROM 模拟写入策略（STM32U599J-DK · R07-001） |
| [r07-stm32-u0-u5-toolchain-002.md](./r07-stm32-u0-u5-toolchain-002.md) | 工具链命令 | stm32-u0-u5 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32U5 工具链命令速查表：Bootloader 自身升级（Nucleo-U575ZI-Q · R07-002） |
| [r07-stm32-u0-u5-toolchain-003.md](./r07-stm32-u0-u5-toolchain-003.md) | 工具链命令 | stm32-u0-u5 | 分区表与启动布局：参数页双备份 | STM32U0 工具链命令速查表：参数页双备份（STM32U083RCT6 · R07-003） |
| [r07-stm32-u0-u5-toolchain-004.md](./r07-stm32-u0-u5-toolchain-004.md) | 工具链命令 | stm32-u0-u5 | 文件系统与掉电一致性：初始化失败排查 | STM32U5 工具链命令速查表：初始化失败排查（STM32U545CET6 · R07-004） |
| [r07-stm32-u0-u5-toolchain-005.md](./r07-stm32-u0-u5-toolchain-005.md) | 工具链命令 | stm32-u0-u5 | Flash 读写与擦除：SPI 时序与上拉 | STM32U5 工具链命令速查表：SPI 时序与上拉（STM32U575ZIT6 · R07-005） |
| [r07-stm32-u0-u5-error-001.md](./r07-stm32-u0-u5-error-001.md) | 错误码 | stm32-u0-u5 | 分区表与启动布局：分区标签命名 | STM32U5 错误码速查表：分区标签命名（Nucleo-U575ZI-Q · R07-001） |
| [r07-stm32-u0-u5-error-002.md](./r07-stm32-u0-u5-error-002.md) | 错误码 | stm32-u0-u5 | 文件系统与掉电一致性：磨损均衡与块分配 | STM32U0 错误码速查表：磨损均衡与块分配（STM32U083RCT6 · R07-002） |
| [r07-stm32-u0-u5-error-003.md](./r07-stm32-u0-u5-error-003.md) | 错误码 | stm32-u0-u5 | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32U5 错误码速查表：容量识别与 0x9F 命令（STM32U545CET6 · R07-003） |
| [r07-stm32-u0-u5-error-004.md](./r07-stm32-u0-u5-error-004.md) | 错误码 | stm32-u0-u5 | EEPROM/NVS 配置存储：配置版本迁移 | STM32U5 错误码速查表：配置版本迁移（STM32U575ZIT6 · R07-004） |
| [r07-stm32-u0-u5-api-001.md](./r07-stm32-u0-u5-api-001.md) | API 对照 | stm32-u0-u5 | Flash 读写与擦除：Flash 寿命与数据保持 | STM32U0 API 对照速查表：Flash 寿命与数据保持（STM32U083RCT6 · R07-001） |
| [r07-stm32-u0-u5-api-002.md](./r07-stm32-u0-u5-api-002.md) | API 对照 | stm32-u0-u5 | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32U5 API 对照速查表：配置区对齐与填充（STM32U545CET6 · R07-002） |
| [r07-stm32-u0-u5-api-003.md](./r07-stm32-u0-u5-api-003.md) | API 对照 | stm32-u0-u5 | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32U5 API 对照速查表：升级日志与上报（STM32U575ZIT6 · R07-003） |
| [r07-stm32-u0-u5-api-004.md](./r07-stm32-u0-u5-api-004.md) | API 对照 | stm32-u0-u5 | 分区表与启动布局：FATFS 分区对齐 | STM32U5 API 对照速查表：FATFS 分区对齐（STM32U599J-DK · R07-004） |
| [r07-stm32-u0-u5-api-005.md](./r07-stm32-u0-u5-api-005.md) | API 对照 | stm32-u0-u5 | 文件系统与掉电一致性：文件系统日志模式 | STM32U5 API 对照速查表：文件系统日志模式（Nucleo-U575ZI-Q · R07-005） |
| [r07-stm32-u0-u5-porting-001.md](./r07-stm32-u0-u5-porting-001.md) | 移植/验证 | stm32-u0-u5 | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32U5 移植/验证速查表：从 STM32F0 迁到 STM32U5——密文固件与解密（STM32F0 → STM32U5 · R07-001） |
| [r07-stm32-u0-u5-porting-002.md](./r07-stm32-u0-u5-porting-002.md) | 移植/验证 | stm32-u0-u5 | 分区表与启动布局：分区表与链接脚本 | STM32U5 移植/验证速查表：从 STM32H5 迁到 STM32U5——分区表与链接脚本（STM32H5 → STM32U5 · R07-002） |
| [r07-stm32-u0-u5-porting-003.md](./r07-stm32-u0-u5-porting-003.md) | 移植/验证 | stm32-u0-u5 | 文件系统与掉电一致性：分区格式化 | STM32U5 移植/验证速查表：从 STM32F2 迁到 STM32U5——分区格式化（STM32F2 → STM32U5 · R07-003） |
| [r07-stm32-wb-wl-pinout-001.md](./r07-stm32-wb-wl-pinout-001.md) | 引脚映射 | stm32-wb-wl | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STM32WB 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32WB55RGV6 · R07-001） |
| [r07-stm32-wb-wl-pinout-002.md](./r07-stm32-wb-wl-pinout-002.md) | 引脚映射 | stm32-wb-wl | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | STM32WB 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32WB55CGU6 · R07-002） |
| [r07-stm32-wb-wl-pinout-003.md](./r07-stm32-wb-wl-pinout-003.md) | 引脚映射 | stm32-wb-wl | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STM32WB 引脚映射速查表：A/B 双分区 OTA（Nucleo-WB55RG · R07-003） |
| [r07-stm32-wb-wl-pinout-004.md](./r07-stm32-wb-wl-pinout-004.md) | 引脚映射 | stm32-wb-wl | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | STM32WL 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32WL55JCI6 · R07-004） |
| [r07-stm32-wb-wl-pinout-005.md](./r07-stm32-wb-wl-pinout-005.md) | 引脚映射 | stm32-wb-wl | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STM32WL 引脚映射速查表：LittleFS 挂载与恢复（STM32WL55JCI7 · R07-005） |
| [r07-stm32-wb-wl-pinout-006.md](./r07-stm32-wb-wl-pinout-006.md) | 引脚映射 | stm32-wb-wl | Flash 读写与擦除：QSPI 四线模式与模式位 | STM32WB 引脚映射速查表：QSPI 四线模式与模式位（STM32WB55RGV6 · R07-006） |
| [r07-stm32-wb-wl-pinout-007.md](./r07-stm32-wb-wl-pinout-007.md) | 引脚映射 | stm32-wb-wl | EEPROM/NVS 配置存储：ACK 轮询与超时 | STM32WB 引脚映射速查表：ACK 轮询与超时（STM32WB55CGU6 · R07-007） |
| [r07-stm32-wb-wl-periph-001.md](./r07-stm32-wb-wl-periph-001.md) | 外设/寄存器 | stm32-wb-wl | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32WB 外设/寄存器速查表：USB DFU 升级（STM32WB55CGU6 · R07-001） |
| [r07-stm32-wb-wl-periph-002.md](./r07-stm32-wb-wl-periph-002.md) | 外设/寄存器 | stm32-wb-wl | 分区表与启动布局：启动标志与 A/B 槽位 | STM32WB 外设/寄存器速查表：启动标志与 A/B 槽位（Nucleo-WB55RG · R07-002） |
| [r07-stm32-wb-wl-periph-003.md](./r07-stm32-wb-wl-periph-003.md) | 外设/寄存器 | stm32-wb-wl | 文件系统与掉电一致性：外置 Flash 只读镜像 | STM32WL 外设/寄存器速查表：外置 Flash 只读镜像（STM32WL55JCI6 · R07-003） |
| [r07-stm32-wb-wl-periph-004.md](./r07-stm32-wb-wl-periph-004.md) | 外设/寄存器 | stm32-wb-wl | Flash 读写与擦除：写保护与状态寄存器 | STM32WL 外设/寄存器速查表：写保护与状态寄存器（STM32WL55JCI7 · R07-004） |
| [r07-stm32-wb-wl-periph-005.md](./r07-stm32-wb-wl-periph-005.md) | 外设/寄存器 | stm32-wb-wl | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STM32WB 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32WB55RGV6 · R07-005） |
| [r07-stm32-wb-wl-periph-006.md](./r07-stm32-wb-wl-periph-006.md) | 外设/寄存器 | stm32-wb-wl | OTA/DFU/IAP 固件升级：UART IAP 升级 | STM32WB 外设/寄存器速查表：UART IAP 升级（STM32WB55CGU6 · R07-006） |
| [r07-stm32-wb-wl-periph-007.md](./r07-stm32-wb-wl-periph-007.md) | 外设/寄存器 | stm32-wb-wl | 分区表与启动布局：A/B 应用分区 | STM32WB 外设/寄存器速查表：A/B 应用分区（Nucleo-WB55RG · R07-007） |
| [r07-stm32-wb-wl-wiring-001.md](./r07-stm32-wb-wl-wiring-001.md) | 模块接线 | stm32-wb-wl | 文件系统与掉电一致性：临时文件写后替换 | STM32WB 模块接线速查表：临时文件写后替换（Nucleo-WB55RG · R07-001） |
| [r07-stm32-wb-wl-wiring-002.md](./r07-stm32-wb-wl-wiring-002.md) | 模块接线 | stm32-wb-wl | Flash 读写与擦除：双 Bank 交换与回滚 | STM32WL 模块接线速查表：双 Bank 交换与回滚（STM32WL55JCI6 · R07-002） |
| [r07-stm32-wb-wl-wiring-003.md](./r07-stm32-wb-wl-wiring-003.md) | 模块接线 | stm32-wb-wl | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | STM32WL 模块接线速查表：模拟记录与垃圾回收（STM32WL55JCI7 · R07-003） |
| [r07-stm32-wb-wl-wiring-004.md](./r07-stm32-wb-wl-wiring-004.md) | 模块接线 | stm32-wb-wl | OTA/DFU/IAP 固件升级：USB DFU 升级 | STM32WB 模块接线速查表：USB DFU 升级（STM32WB55RGV6 · R07-004） |
| [r07-stm32-wb-wl-toolchain-001.md](./r07-stm32-wb-wl-toolchain-001.md) | 工具链命令 | stm32-wb-wl | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | STM32WL 工具链命令速查表：EEPROM 模拟写入策略（STM32WL55JCI6 · R07-001） |
| [r07-stm32-wb-wl-toolchain-002.md](./r07-stm32-wb-wl-toolchain-002.md) | 工具链命令 | stm32-wb-wl | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STM32WL 工具链命令速查表：Bootloader 自身升级（STM32WL55JCI7 · R07-002） |
| [r07-stm32-wb-wl-toolchain-003.md](./r07-stm32-wb-wl-toolchain-003.md) | 工具链命令 | stm32-wb-wl | 分区表与启动布局：参数页双备份 | STM32WB 工具链命令速查表：参数页双备份（STM32WB55RGV6 · R07-003） |
| [r07-stm32-wb-wl-toolchain-004.md](./r07-stm32-wb-wl-toolchain-004.md) | 工具链命令 | stm32-wb-wl | 文件系统与掉电一致性：初始化失败排查 | STM32WB 工具链命令速查表：初始化失败排查（STM32WB55CGU6 · R07-004） |
| [r07-stm32-wb-wl-toolchain-005.md](./r07-stm32-wb-wl-toolchain-005.md) | 工具链命令 | stm32-wb-wl | Flash 读写与擦除：SPI 时序与上拉 | STM32WB 工具链命令速查表：SPI 时序与上拉（Nucleo-WB55RG · R07-005） |
| [r07-stm32-wb-wl-toolchain-006.md](./r07-stm32-wb-wl-toolchain-006.md) | 工具链命令 | stm32-wb-wl | EEPROM/NVS 配置存储：掉电配置原子写 | STM32WL 工具链命令速查表：掉电配置原子写（STM32WL55JCI6 · R07-006） |
| [r07-stm32-wb-wl-error-001.md](./r07-stm32-wb-wl-error-001.md) | 错误码 | stm32-wb-wl | 分区表与启动布局：分区标签命名 | STM32WL 错误码速查表：分区标签命名（STM32WL55JCI7 · R07-001） |
| [r07-stm32-wb-wl-error-002.md](./r07-stm32-wb-wl-error-002.md) | 错误码 | stm32-wb-wl | 文件系统与掉电一致性：磨损均衡与块分配 | STM32WB 错误码速查表：磨损均衡与块分配（STM32WB55RGV6 · R07-002） |
| [r07-stm32-wb-wl-error-003.md](./r07-stm32-wb-wl-error-003.md) | 错误码 | stm32-wb-wl | Flash 读写与擦除：容量识别与 0x9F 命令 | STM32WB 错误码速查表：容量识别与 0x9F 命令（STM32WB55CGU6 · R07-003） |
| [r07-stm32-wb-wl-error-004.md](./r07-stm32-wb-wl-error-004.md) | 错误码 | stm32-wb-wl | EEPROM/NVS 配置存储：配置版本迁移 | STM32WB 错误码速查表：配置版本迁移（Nucleo-WB55RG · R07-004） |
| [r07-stm32-wb-wl-api-001.md](./r07-stm32-wb-wl-api-001.md) | API 对照 | stm32-wb-wl | Flash 读写与擦除：Flash 寿命与数据保持 | STM32WB API 对照速查表：Flash 寿命与数据保持（STM32WB55RGV6 · R07-001） |
| [r07-stm32-wb-wl-api-002.md](./r07-stm32-wb-wl-api-002.md) | API 对照 | stm32-wb-wl | EEPROM/NVS 配置存储：配置区对齐与填充 | STM32WB API 对照速查表：配置区对齐与填充（STM32WB55CGU6 · R07-002） |
| [r07-stm32-wb-wl-api-003.md](./r07-stm32-wb-wl-api-003.md) | API 对照 | stm32-wb-wl | OTA/DFU/IAP 固件升级：升级日志与上报 | STM32WB API 对照速查表：升级日志与上报（Nucleo-WB55RG · R07-003） |
| [r07-stm32-wb-wl-api-004.md](./r07-stm32-wb-wl-api-004.md) | API 对照 | stm32-wb-wl | 分区表与启动布局：FATFS 分区对齐 | STM32WL API 对照速查表：FATFS 分区对齐（STM32WL55JCI6 · R07-004） |
| [r07-stm32-wb-wl-porting-001.md](./r07-stm32-wb-wl-porting-001.md) | 移植/验证 | stm32-wb-wl | OTA/DFU/IAP 固件升级：密文固件与解密 | STM32WB 移植/验证速查表：从 STM32F1 迁到 STM32WB——密文固件与解密（STM32F1 → STM32WB · R07-001） |
| [r07-stm32-wb-wl-porting-002.md](./r07-stm32-wb-wl-porting-002.md) | 移植/验证 | stm32-wb-wl | 分区表与启动布局：分区表与链接脚本 | STM32WB 移植/验证速查表：从 STM32G0 迁到 STM32WB——分区表与链接脚本（STM32G0 → STM32WB · R07-002） |
| [r07-stm32-wb-wl-porting-003.md](./r07-stm32-wb-wl-porting-003.md) | 移植/验证 | stm32-wb-wl | 文件系统与掉电一致性：分区格式化 | STM32WL 移植/验证速查表：从 STM32L1 迁到 STM32WL——分区格式化（STM32L1 → STM32WL · R07-003） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 700 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 18 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 141 |
| 音频接口与采集（`i2s-audio`） | 138 |
| 摄像头采集与接口（`camera`） | 145 |
| 显示接口与图形（`display`） | 142 |
| 边缘 AI 推理与加速（`edge-ai`） | 134 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| stm32-f0 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f1 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 6、API 对照 7、移植/验证 4 |
| stm32-f2 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-f3 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-f4 | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 8、移植/验证 5 |
| stm32-f7 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-g0 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 6、错误码 5、API 对照 5、移植/验证 3 |
| stm32-g4 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 6、工具链命令 7、错误码 7、API 对照 6、移植/验证 4 |
| stm32-h5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-h7 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 6、工具链命令 8、错误码 7、API 对照 7、移植/验证 5 |
| stm32-l0 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-l1 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 5、API 对照 4、移植/验证 3 |
| stm32-l4 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 6、API 对照 6、移植/验证 4 |
| stm32-l5 | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |
| stm32-u0-u5 | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 5、错误码 4、API 对照 5、移植/验证 3 |
| stm32-wb-wl | 35 | 引脚映射 7、外设/寄存器 7、模块接线 4、工具链命令 6、错误码 4、API 对照 4、移植/验证 3 |
| stm32-mp1 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 4、错误码 3、API 对照 3、移植/验证 2 |
| stm32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 4、工具链命令 4、错误码 4、API 对照 4、移植/验证 2 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-stm32-cross-pinout-001.md](./r08-stm32-cross-pinout-001.md) | 引脚映射 | stm32-cross | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F1 ↔ STM32F4 · R08-001） |
| [r08-stm32-cross-pinout-002.md](./r08-stm32-cross-pinout-002.md) | 引脚映射 | stm32-cross | 音频接口与采集：I2S 主从时钟与采样率 | STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：I2S 主从时钟与采样率（STM32F1 ↔ STM32G4 · R08-002） |
| [r08-stm32-cross-pinout-003.md](./r08-stm32-cross-pinout-003.md) | 引脚映射 | stm32-cross | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F1 ↔ STM32H7 · R08-003） |
| [r08-stm32-cross-pinout-004.md](./r08-stm32-cross-pinout-004.md) | 引脚映射 | stm32-cross | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32F1 ↔ STM32L4/L4+ · R08-004） |
| [r08-stm32-cross-pinout-005.md](./r08-stm32-cross-pinout-005.md) | 引脚映射 | stm32-cross | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32 跨系列｜STM32F1 ↔ STM32G0 引脚映射速查表：TinyML 模型量化 int8（STM32F1 ↔ STM32G0 · R08-005） |
| [r08-stm32-cross-pinout-006.md](./r08-stm32-cross-pinout-006.md) | 引脚映射 | stm32-cross | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：SPI 时钟频率与刷新率（STM32F4 ↔ STM32G4 · R08-006） |
| [r08-stm32-cross-periph-001.md](./r08-stm32-cross-periph-001.md) | 外设/寄存器 | stm32-cross | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F1 ↔ STM32H7 · R08-001） |
| [r08-stm32-cross-periph-002.md](./r08-stm32-cross-periph-002.md) | 外设/寄存器 | stm32-cross | 显示接口与图形：小屏显示输出配置 | STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：小屏显示输出配置（STM32F1 ↔ STM32L4/L4+ · R08-002） |
| [r08-stm32-cross-periph-003.md](./r08-stm32-cross-periph-003.md) | 外设/寄存器 | stm32-cross | 边缘 AI 推理与加速：推理时延测量 | STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：推理时延测量（STM32F1 ↔ STM32G0 · R08-003） |
| [r08-stm32-cross-periph-004.md](./r08-stm32-cross-periph-004.md) | 外设/寄存器 | stm32-cross | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：字库与位图存储布局（STM32F4 ↔ STM32G4 · R08-004） |
| [r08-stm32-cross-periph-005.md](./r08-stm32-cross-periph-005.md) | 外设/寄存器 | stm32-cross | 音频接口与采集：数字麦克风 I2S 采集 | STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F4 ↔ STM32H7 · R08-005） |
| [r08-stm32-cross-periph-006.md](./r08-stm32-cross-periph-006.md) | 外设/寄存器 | stm32-cross | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F4 ↔ STM32L4/L4+ · R08-006） |
| [r08-stm32-cross-wiring-001.md](./r08-stm32-cross-wiring-001.md) | 模块接线 | stm32-cross | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：CPU/TinyML 推理（STM32F1 ↔ STM32G0 · R08-001） |
| [r08-stm32-cross-wiring-002.md](./r08-stm32-cross-wiring-002.md) | 模块接线 | stm32-cross | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：背光 PWM 调光频率（STM32F4 ↔ STM32G4 · R08-002） |
| [r08-stm32-cross-wiring-003.md](./r08-stm32-cross-wiring-003.md) | 模块接线 | stm32-cross | 音频接口与采集：ADC 麦克风采样与偏置 | STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：ADC 麦克风采样与偏置（STM32F4 ↔ STM32H7 · R08-003） |
| [r08-stm32-cross-wiring-004.md](./r08-stm32-cross-wiring-004.md) | 模块接线 | stm32-cross | 摄像头采集与接口：自动曝光与白平衡 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：自动曝光与白平衡（STM32F4 ↔ STM32L4/L4+ · R08-004） |
| [r08-stm32-cross-toolchain-001.md](./r08-stm32-cross-toolchain-001.md) | 工具链命令 | stm32-cross | 音频接口与采集：音频采样率换算 | STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：音频采样率换算（STM32F4 ↔ STM32H7 · R08-001） |
| [r08-stm32-cross-toolchain-002.md](./r08-stm32-cross-toolchain-002.md) | 工具链命令 | stm32-cross | 摄像头采集与接口：摄像头供电与去耦 | STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：摄像头供电与去耦（STM32F4 ↔ STM32L4/L4+ · R08-002） |
| [r08-stm32-cross-toolchain-003.md](./r08-stm32-cross-toolchain-003.md) | 工具链命令 | stm32-cross | 显示接口与图形：显示电源上电时序 | STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：显示电源上电时序（STM32F4 ↔ STM32G0 · R08-003） |
| [r08-stm32-cross-toolchain-004.md](./r08-stm32-cross-toolchain-004.md) | 工具链命令 | stm32-cross | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：关键词唤醒 KWS（STM32G4 ↔ STM32H7 · R08-004） |
| [r08-stm32-cross-error-001.md](./r08-stm32-cross-error-001.md) | 错误码 | stm32-cross | 显示接口与图形：窗口叠加与透明色 | STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：窗口叠加与透明色（STM32F4 ↔ STM32G0 · R08-001） |
| [r08-stm32-cross-error-002.md](./r08-stm32-cross-error-002.md) | 错误码 | stm32-cross | 边缘 AI 推理与加速：内存带宽与推理 | STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：内存带宽与推理（STM32G4 ↔ STM32H7 · R08-002） |
| [r08-stm32-cross-error-003.md](./r08-stm32-cross-error-003.md) | 错误码 | stm32-cross | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：RGB565 颜色格式转换（STM32G4 ↔ STM32L4/L4+ · R08-003） |
| [r08-stm32-cross-error-004.md](./r08-stm32-cross-error-004.md) | 错误码 | stm32-cross | 音频接口与采集：音频回环测试方法 | STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：音频回环测试方法（STM32G4 ↔ STM32G0 · R08-004） |
| [r08-stm32-cross-api-001.md](./r08-stm32-cross-api-001.md) | API 对照 | stm32-cross | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：OLED 对比度与偏压设置（STM32G4 ↔ STM32L4/L4+ · R08-001） |
| [r08-stm32-cross-api-002.md](./r08-stm32-cross-api-002.md) | API 对照 | stm32-cross | 音频接口与采集：麦克风增益与高通滤波 | STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：麦克风增益与高通滤波（STM32G4 ↔ STM32G0 · R08-002） |
| [r08-stm32-cross-api-003.md](./r08-stm32-cross-api-003.md) | API 对照 | stm32-cross | 摄像头采集与接口：摄像头时钟干扰 | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：摄像头时钟干扰（STM32H7 ↔ STM32L4/L4+ · R08-003） |
| [r08-stm32-cross-api-004.md](./r08-stm32-cross-api-004.md) | API 对照 | stm32-cross | 显示接口与图形：图形显示管线 | STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：图形显示管线（STM32H7 ↔ STM32G0 · R08-004） |
| [r08-stm32-cross-porting-001.md](./r08-stm32-cross-porting-001.md) | 移植/验证 | stm32-cross | 摄像头采集与接口：摄像头待机功耗 | STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——摄像头待机功耗（R08-001） |
| [r08-stm32-cross-porting-002.md](./r08-stm32-cross-porting-002.md) | 移植/验证 | stm32-cross | 显示接口与图形：显示撕裂与刷新同步 | STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——显示撕裂与刷新同步（R08-002） |
| [r08-stm32-f0-pinout-001.md](./r08-stm32-f0-pinout-001.md) | 引脚映射 | stm32-f0 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32F0 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F030F4P6 · R08-001） |
| [r08-stm32-f0-pinout-002.md](./r08-stm32-f0-pinout-002.md) | 引脚映射 | stm32-f0 | 音频接口与采集：I2S 主从时钟与采样率 | STM32F0 引脚映射速查表：I2S 主从时钟与采样率（STM32F030C8T6 · R08-002） |
| [r08-stm32-f0-pinout-003.md](./r08-stm32-f0-pinout-003.md) | 引脚映射 | stm32-f0 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32F0 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F072CBT6 · R08-003） |
| [r08-stm32-f0-pinout-004.md](./r08-stm32-f0-pinout-004.md) | 引脚映射 | stm32-f0 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32F0 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-F030R8 · R08-004） |
| [r08-stm32-f0-pinout-005.md](./r08-stm32-f0-pinout-005.md) | 引脚映射 | stm32-f0 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32F0 引脚映射速查表：TinyML 模型量化 int8（STM32F070F6P6 · R08-005） |
| [r08-stm32-f0-pinout-006.md](./r08-stm32-f0-pinout-006.md) | 引脚映射 | stm32-f0 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32F0 引脚映射速查表：SPI 时钟频率与刷新率（STM32F030F4P6 · R08-006） |
| [r08-stm32-f0-pinout-007.md](./r08-stm32-f0-pinout-007.md) | 引脚映射 | stm32-f0 | 音频接口与采集：I2S 位深与帧格式 | STM32F0 引脚映射速查表：I2S 位深与帧格式（STM32F030C8T6 · R08-007） |
| [r08-stm32-f0-periph-001.md](./r08-stm32-f0-periph-001.md) | 外设/寄存器 | stm32-f0 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32F0 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F030C8T6 · R08-001） |
| [r08-stm32-f0-periph-002.md](./r08-stm32-f0-periph-002.md) | 外设/寄存器 | stm32-f0 | 显示接口与图形：小屏显示输出配置 | STM32F0 外设/寄存器速查表：小屏显示输出配置（STM32F072CBT6 · R08-002） |
| [r08-stm32-f0-periph-003.md](./r08-stm32-f0-periph-003.md) | 外设/寄存器 | stm32-f0 | 边缘 AI 推理与加速：推理时延测量 | STM32F0 外设/寄存器速查表：推理时延测量（Nucleo-F030R8 · R08-003） |
| [r08-stm32-f0-periph-004.md](./r08-stm32-f0-periph-004.md) | 外设/寄存器 | stm32-f0 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32F0 外设/寄存器速查表：字库与位图存储布局（STM32F070F6P6 · R08-004） |
| [r08-stm32-f0-periph-005.md](./r08-stm32-f0-periph-005.md) | 外设/寄存器 | stm32-f0 | 音频接口与采集：数字麦克风 I2S 采集 | STM32F0 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F030F4P6 · R08-005） |
| [r08-stm32-f0-periph-006.md](./r08-stm32-f0-periph-006.md) | 外设/寄存器 | stm32-f0 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32F0 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F030C8T6 · R08-006） |
| [r08-stm32-f0-periph-007.md](./r08-stm32-f0-periph-007.md) | 外设/寄存器 | stm32-f0 | 显示接口与图形：显示图层与窗口裁剪 | STM32F0 外设/寄存器速查表：显示图层与窗口裁剪（STM32F072CBT6 · R08-007） |
| [r08-stm32-f0-wiring-001.md](./r08-stm32-f0-wiring-001.md) | 模块接线 | stm32-f0 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32F0 模块接线速查表：CPU/TinyML 推理（STM32F072CBT6 · R08-001） |
| [r08-stm32-f0-wiring-002.md](./r08-stm32-f0-wiring-002.md) | 模块接线 | stm32-f0 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32F0 模块接线速查表：背光 PWM 调光频率（Nucleo-F030R8 · R08-002） |
| [r08-stm32-f0-wiring-003.md](./r08-stm32-f0-wiring-003.md) | 模块接线 | stm32-f0 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32F0 模块接线速查表：ADC 麦克风采样与偏置（STM32F070F6P6 · R08-003） |
| [r08-stm32-f0-wiring-004.md](./r08-stm32-f0-wiring-004.md) | 模块接线 | stm32-f0 | 摄像头采集与接口：自动曝光与白平衡 | STM32F0 模块接线速查表：自动曝光与白平衡（STM32F030F4P6 · R08-004） |
| [r08-stm32-f0-toolchain-001.md](./r08-stm32-f0-toolchain-001.md) | 工具链命令 | stm32-f0 | 音频接口与采集：音频采样率换算 | STM32F0 工具链命令速查表：音频采样率换算（Nucleo-F030R8 · R08-001） |
| [r08-stm32-f0-toolchain-002.md](./r08-stm32-f0-toolchain-002.md) | 工具链命令 | stm32-f0 | 摄像头采集与接口：摄像头供电与去耦 | STM32F0 工具链命令速查表：摄像头供电与去耦（STM32F070F6P6 · R08-002） |
| [r08-stm32-f0-toolchain-003.md](./r08-stm32-f0-toolchain-003.md) | 工具链命令 | stm32-f0 | 显示接口与图形：显示电源上电时序 | STM32F0 工具链命令速查表：显示电源上电时序（STM32F030F4P6 · R08-003） |
| [r08-stm32-f0-toolchain-004.md](./r08-stm32-f0-toolchain-004.md) | 工具链命令 | stm32-f0 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32F0 工具链命令速查表：关键词唤醒 KWS（STM32F030C8T6 · R08-004） |
| [r08-stm32-f0-toolchain-005.md](./r08-stm32-f0-toolchain-005.md) | 工具链命令 | stm32-f0 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32F0 工具链命令速查表：SPI 屏 DMA 刷新（STM32F072CBT6 · R08-005） |
| [r08-stm32-f0-error-001.md](./r08-stm32-f0-error-001.md) | 错误码 | stm32-f0 | 显示接口与图形：窗口叠加与透明色 | STM32F0 错误码速查表：窗口叠加与透明色（STM32F070F6P6 · R08-001） |
| [r08-stm32-f0-error-002.md](./r08-stm32-f0-error-002.md) | 错误码 | stm32-f0 | 边缘 AI 推理与加速：内存带宽与推理 | STM32F0 错误码速查表：内存带宽与推理（STM32F030F4P6 · R08-002） |
| [r08-stm32-f0-error-003.md](./r08-stm32-f0-error-003.md) | 错误码 | stm32-f0 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32F0 错误码速查表：RGB565 颜色格式转换（STM32F030C8T6 · R08-003） |
| [r08-stm32-f0-error-004.md](./r08-stm32-f0-error-004.md) | 错误码 | stm32-f0 | 音频接口与采集：音频回环测试方法 | STM32F0 错误码速查表：音频回环测试方法（STM32F072CBT6 · R08-004） |
| [r08-stm32-f0-error-005.md](./r08-stm32-f0-error-005.md) | 错误码 | stm32-f0 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32F0 错误码速查表：摄像头帧丢弃排查（Nucleo-F030R8 · R08-005） |
| [r08-stm32-f0-api-001.md](./r08-stm32-f0-api-001.md) | API 对照 | stm32-f0 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32F0 API 对照速查表：OLED 对比度与偏压设置（STM32F030F4P6 · R08-001） |
| [r08-stm32-f0-api-002.md](./r08-stm32-f0-api-002.md) | API 对照 | stm32-f0 | 音频接口与采集：麦克风增益与高通滤波 | STM32F0 API 对照速查表：麦克风增益与高通滤波（STM32F030C8T6 · R08-002） |
| [r08-stm32-f0-api-003.md](./r08-stm32-f0-api-003.md) | API 对照 | stm32-f0 | 摄像头采集与接口：摄像头时钟干扰 | STM32F0 API 对照速查表：摄像头时钟干扰（STM32F072CBT6 · R08-003） |
| [r08-stm32-f0-api-004.md](./r08-stm32-f0-api-004.md) | API 对照 | stm32-f0 | 显示接口与图形：图形显示管线 | STM32F0 API 对照速查表：图形显示管线（Nucleo-F030R8 · R08-004） |
| [r08-stm32-f0-porting-001.md](./r08-stm32-f0-porting-001.md) | 移植/验证 | stm32-f0 | 摄像头采集与接口：摄像头待机功耗 | STM32F0 移植/验证速查表：从 STM32G0 迁到 STM32F0——摄像头待机功耗（STM32G0 → STM32F0 · R08-001） |
| [r08-stm32-f0-porting-002.md](./r08-stm32-f0-porting-002.md) | 移植/验证 | stm32-f0 | 显示接口与图形：显示撕裂与刷新同步 | STM32F0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F0——显示撕裂与刷新同步（STM32L4/L4+ → STM32F0 · R08-002） |
| [r08-stm32-f0-porting-003.md](./r08-stm32-f0-porting-003.md) | 移植/验证 | stm32-f0 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32F0 移植/验证速查表：从 STM32MP1 迁到 STM32F0——边缘模型存储与加载（STM32MP1 → STM32F0 · R08-003） |
| [r08-stm32-f1-pinout-001.md](./r08-stm32-f1-pinout-001.md) | 引脚映射 | stm32-f1 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32F1 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F103C8T6 · R08-001） |
| [r08-stm32-f1-pinout-002.md](./r08-stm32-f1-pinout-002.md) | 引脚映射 | stm32-f1 | 音频接口与采集：I2S 主从时钟与采样率 | STM32F1 引脚映射速查表：I2S 主从时钟与采样率（STM32F103RBT6 · R08-002） |
| [r08-stm32-f1-pinout-003.md](./r08-stm32-f1-pinout-003.md) | 引脚映射 | stm32-f1 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32F1 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F103ZET6 · R08-003） |
| [r08-stm32-f1-pinout-004.md](./r08-stm32-f1-pinout-004.md) | 引脚映射 | stm32-f1 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32F1 引脚映射速查表：小尺寸 SPI 屏行场同步（Blue Pill F103C8T6 · R08-004） |
| [r08-stm32-f1-pinout-005.md](./r08-stm32-f1-pinout-005.md) | 引脚映射 | stm32-f1 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32F1 引脚映射速查表：TinyML 模型量化 int8（Nucleo-F103RB · R08-005） |
| [r08-stm32-f1-pinout-006.md](./r08-stm32-f1-pinout-006.md) | 引脚映射 | stm32-f1 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32F1 引脚映射速查表：SPI 时钟频率与刷新率（STM32F103C8T6 · R08-006） |
| [r08-stm32-f1-pinout-007.md](./r08-stm32-f1-pinout-007.md) | 引脚映射 | stm32-f1 | 音频接口与采集：I2S 位深与帧格式 | STM32F1 引脚映射速查表：I2S 位深与帧格式（STM32F103RBT6 · R08-007） |
| [r08-stm32-f1-pinout-008.md](./r08-stm32-f1-pinout-008.md) | 引脚映射 | stm32-f1 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STM32F1 引脚映射速查表：摄像头串口链路 通道与速率（STM32F103ZET6 · R08-008） |
| [r08-stm32-f1-pinout-009.md](./r08-stm32-f1-pinout-009.md) | 引脚映射 | stm32-f1 | 显示接口与图形：SPI 屏初始化与通道核对 | STM32F1 引脚映射速查表：SPI 屏初始化与通道核对（Blue Pill F103C8T6 · R08-009） |
| [r08-stm32-f1-pinout-010.md](./r08-stm32-f1-pinout-010.md) | 引脚映射 | stm32-f1 | 边缘 AI 推理与加速：模型算子与内存规划 | STM32F1 引脚映射速查表：模型算子与内存规划（Nucleo-F103RB · R08-010） |
| [r08-stm32-f1-periph-001.md](./r08-stm32-f1-periph-001.md) | 外设/寄存器 | stm32-f1 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32F1 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F103RBT6 · R08-001） |
| [r08-stm32-f1-periph-002.md](./r08-stm32-f1-periph-002.md) | 外设/寄存器 | stm32-f1 | 显示接口与图形：小屏显示输出配置 | STM32F1 外设/寄存器速查表：小屏显示输出配置（STM32F103ZET6 · R08-002） |
| [r08-stm32-f1-periph-003.md](./r08-stm32-f1-periph-003.md) | 外设/寄存器 | stm32-f1 | 边缘 AI 推理与加速：推理时延测量 | STM32F1 外设/寄存器速查表：推理时延测量（Blue Pill F103C8T6 · R08-003） |
| [r08-stm32-f1-periph-004.md](./r08-stm32-f1-periph-004.md) | 外设/寄存器 | stm32-f1 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32F1 外设/寄存器速查表：字库与位图存储布局（Nucleo-F103RB · R08-004） |
| [r08-stm32-f1-periph-005.md](./r08-stm32-f1-periph-005.md) | 外设/寄存器 | stm32-f1 | 音频接口与采集：数字麦克风 I2S 采集 | STM32F1 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F103C8T6 · R08-005） |
| [r08-stm32-f1-periph-006.md](./r08-stm32-f1-periph-006.md) | 外设/寄存器 | stm32-f1 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32F1 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F103RBT6 · R08-006） |
| [r08-stm32-f1-periph-007.md](./r08-stm32-f1-periph-007.md) | 外设/寄存器 | stm32-f1 | 显示接口与图形：显示图层与窗口裁剪 | STM32F1 外设/寄存器速查表：显示图层与窗口裁剪（STM32F103ZET6 · R08-007） |
| [r08-stm32-f1-periph-008.md](./r08-stm32-f1-periph-008.md) | 外设/寄存器 | stm32-f1 | 边缘 AI 推理与加速：摄像头推理流水线 | STM32F1 外设/寄存器速查表：摄像头推理流水线（Blue Pill F103C8T6 · R08-008） |
| [r08-stm32-f1-periph-009.md](./r08-stm32-f1-periph-009.md) | 外设/寄存器 | stm32-f1 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STM32F1 外设/寄存器速查表：LVGL 缓冲与刷新区域（Nucleo-F103RB · R08-009） |
| [r08-stm32-f1-periph-010.md](./r08-stm32-f1-periph-010.md) | 外设/寄存器 | stm32-f1 | 音频接口与采集：I2S 与 I2S 接口差异 | STM32F1 外设/寄存器速查表：I2S 与 I2S 接口差异（STM32F103C8T6 · R08-010） |
| [r08-stm32-f1-wiring-001.md](./r08-stm32-f1-wiring-001.md) | 模块接线 | stm32-f1 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32F1 模块接线速查表：CPU/TinyML 推理（STM32F103ZET6 · R08-001） |
| [r08-stm32-f1-wiring-002.md](./r08-stm32-f1-wiring-002.md) | 模块接线 | stm32-f1 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32F1 模块接线速查表：背光 PWM 调光频率（Blue Pill F103C8T6 · R08-002） |
| [r08-stm32-f1-wiring-003.md](./r08-stm32-f1-wiring-003.md) | 模块接线 | stm32-f1 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32F1 模块接线速查表：ADC 麦克风采样与偏置（Nucleo-F103RB · R08-003） |
| [r08-stm32-f1-wiring-004.md](./r08-stm32-f1-wiring-004.md) | 模块接线 | stm32-f1 | 摄像头采集与接口：自动曝光与白平衡 | STM32F1 模块接线速查表：自动曝光与白平衡（STM32F103C8T6 · R08-004） |
| [r08-stm32-f1-wiring-005.md](./r08-stm32-f1-wiring-005.md) | 模块接线 | stm32-f1 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STM32F1 模块接线速查表：帧缓冲双缓冲与撕裂（STM32F103RBT6 · R08-005） |
| [r08-stm32-f1-wiring-006.md](./r08-stm32-f1-wiring-006.md) | 模块接线 | stm32-f1 | 边缘 AI 推理与加速：模型转换与校准集 | STM32F1 模块接线速查表：模型转换与校准集（STM32F103ZET6 · R08-006） |
| [r08-stm32-f1-toolchain-001.md](./r08-stm32-f1-toolchain-001.md) | 工具链命令 | stm32-f1 | 音频接口与采集：音频采样率换算 | STM32F1 工具链命令速查表：音频采样率换算（Blue Pill F103C8T6 · R08-001） |
| [r08-stm32-f1-toolchain-002.md](./r08-stm32-f1-toolchain-002.md) | 工具链命令 | stm32-f1 | 摄像头采集与接口：摄像头供电与去耦 | STM32F1 工具链命令速查表：摄像头供电与去耦（Nucleo-F103RB · R08-002） |
| [r08-stm32-f1-toolchain-003.md](./r08-stm32-f1-toolchain-003.md) | 工具链命令 | stm32-f1 | 显示接口与图形：显示电源上电时序 | STM32F1 工具链命令速查表：显示电源上电时序（STM32F103C8T6 · R08-003） |
| [r08-stm32-f1-toolchain-004.md](./r08-stm32-f1-toolchain-004.md) | 工具链命令 | stm32-f1 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32F1 工具链命令速查表：关键词唤醒 KWS（STM32F103RBT6 · R08-004） |
| [r08-stm32-f1-toolchain-005.md](./r08-stm32-f1-toolchain-005.md) | 工具链命令 | stm32-f1 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32F1 工具链命令速查表：SPI 屏 DMA 刷新（STM32F103ZET6 · R08-005） |
| [r08-stm32-f1-toolchain-006.md](./r08-stm32-f1-toolchain-006.md) | 工具链命令 | stm32-f1 | 音频接口与采集：音频缓冲欠载处理 | STM32F1 工具链命令速查表：音频缓冲欠载处理（Blue Pill F103C8T6 · R08-006） |
| [r08-stm32-f1-toolchain-007.md](./r08-stm32-f1-toolchain-007.md) | 工具链命令 | stm32-f1 | 摄像头采集与接口：排线长度与信号完整性 | STM32F1 工具链命令速查表：排线长度与信号完整性（Nucleo-F103RB · R08-007） |
| [r08-stm32-f1-error-001.md](./r08-stm32-f1-error-001.md) | 错误码 | stm32-f1 | 显示接口与图形：窗口叠加与透明色 | STM32F1 错误码速查表：窗口叠加与透明色（Nucleo-F103RB · R08-001） |
| [r08-stm32-f1-error-002.md](./r08-stm32-f1-error-002.md) | 错误码 | stm32-f1 | 边缘 AI 推理与加速：内存带宽与推理 | STM32F1 错误码速查表：内存带宽与推理（STM32F103C8T6 · R08-002） |
| [r08-stm32-f1-error-003.md](./r08-stm32-f1-error-003.md) | 错误码 | stm32-f1 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32F1 错误码速查表：RGB565 颜色格式转换（STM32F103RBT6 · R08-003） |
| [r08-stm32-f1-error-004.md](./r08-stm32-f1-error-004.md) | 错误码 | stm32-f1 | 音频接口与采集：音频回环测试方法 | STM32F1 错误码速查表：音频回环测试方法（STM32F103ZET6 · R08-004） |
| [r08-stm32-f1-error-005.md](./r08-stm32-f1-error-005.md) | 错误码 | stm32-f1 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32F1 错误码速查表：摄像头帧丢弃排查（Blue Pill F103C8T6 · R08-005） |
| [r08-stm32-f1-error-006.md](./r08-stm32-f1-error-006.md) | 错误码 | stm32-f1 | 显示接口与图形：显示色彩格式与色深 | STM32F1 错误码速查表：显示色彩格式与色深（Nucleo-F103RB · R08-006） |
| [r08-stm32-f1-api-001.md](./r08-stm32-f1-api-001.md) | API 对照 | stm32-f1 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32F1 API 对照速查表：OLED 对比度与偏压设置（STM32F103C8T6 · R08-001） |
| [r08-stm32-f1-api-002.md](./r08-stm32-f1-api-002.md) | API 对照 | stm32-f1 | 音频接口与采集：麦克风增益与高通滤波 | STM32F1 API 对照速查表：麦克风增益与高通滤波（STM32F103RBT6 · R08-002） |
| [r08-stm32-f1-api-003.md](./r08-stm32-f1-api-003.md) | API 对照 | stm32-f1 | 摄像头采集与接口：摄像头时钟干扰 | STM32F1 API 对照速查表：摄像头时钟干扰（STM32F103ZET6 · R08-003） |
| [r08-stm32-f1-api-004.md](./r08-stm32-f1-api-004.md) | API 对照 | stm32-f1 | 显示接口与图形：图形显示管线 | STM32F1 API 对照速查表：图形显示管线（Blue Pill F103C8T6 · R08-004） |
| [r08-stm32-f1-api-005.md](./r08-stm32-f1-api-005.md) | API 对照 | stm32-f1 | 边缘 AI 推理与加速：推理功耗与散热 | STM32F1 API 对照速查表：推理功耗与散热（Nucleo-F103RB · R08-005） |
| [r08-stm32-f1-api-006.md](./r08-stm32-f1-api-006.md) | API 对照 | stm32-f1 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | STM32F1 API 对照速查表：TFT 复位与上电时序（STM32F103C8T6 · R08-006） |
| [r08-stm32-f1-api-007.md](./r08-stm32-f1-api-007.md) | API 对照 | stm32-f1 | 音频接口与采集：麦克风偏置与隔直电容 | STM32F1 API 对照速查表：麦克风偏置与隔直电容（STM32F103RBT6 · R08-007） |
| [r08-stm32-f1-porting-001.md](./r08-stm32-f1-porting-001.md) | 移植/验证 | stm32-f1 | 摄像头采集与接口：摄像头待机功耗 | STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——摄像头待机功耗（STM32L5 → STM32F1 · R08-001） |
| [r08-stm32-f1-porting-002.md](./r08-stm32-f1-porting-002.md) | 移植/验证 | stm32-f1 | 显示接口与图形：显示撕裂与刷新同步 | STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——显示撕裂与刷新同步（STM32L5 → STM32F1 · R08-002） |
| [r08-stm32-f1-porting-003.md](./r08-stm32-f1-porting-003.md) | 移植/验证 | stm32-f1 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——边缘模型存储与加载（STM32MP1 → STM32F1 · R08-003） |
| [r08-stm32-f1-porting-004.md](./r08-stm32-f1-porting-004.md) | 移植/验证 | stm32-f1 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STM32F1 移植/验证速查表：从 STM32WB 迁到 STM32F1——低功耗显示刷新策略（STM32WB → STM32F1 · R08-004） |
| [r08-stm32-f2-pinout-001.md](./r08-stm32-f2-pinout-001.md) | 引脚映射 | stm32-f2 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32F2 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F205RGT6 · R08-001） |
| [r08-stm32-f2-pinout-002.md](./r08-stm32-f2-pinout-002.md) | 引脚映射 | stm32-f2 | 音频接口与采集：I2S 主从时钟与采样率 | STM32F2 引脚映射速查表：I2S 主从时钟与采样率（STM32F207ZGT6 · R08-002） |
| [r08-stm32-f2-pinout-003.md](./r08-stm32-f2-pinout-003.md) | 引脚映射 | stm32-f2 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32F2 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F215RET6 · R08-003） |
| [r08-stm32-f2-pinout-004.md](./r08-stm32-f2-pinout-004.md) | 引脚映射 | stm32-f2 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32F2 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32F205RBT6 · R08-004） |
| [r08-stm32-f2-pinout-005.md](./r08-stm32-f2-pinout-005.md) | 引脚映射 | stm32-f2 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32F2 引脚映射速查表：TinyML 模型量化 int8（STM32F207VGT6 · R08-005） |
| [r08-stm32-f2-pinout-006.md](./r08-stm32-f2-pinout-006.md) | 引脚映射 | stm32-f2 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32F2 引脚映射速查表：SPI 时钟频率与刷新率（STM32F205RGT6 · R08-006） |
| [r08-stm32-f2-periph-001.md](./r08-stm32-f2-periph-001.md) | 外设/寄存器 | stm32-f2 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32F2 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F207ZGT6 · R08-001） |
| [r08-stm32-f2-periph-002.md](./r08-stm32-f2-periph-002.md) | 外设/寄存器 | stm32-f2 | 显示接口与图形：小屏显示输出配置 | STM32F2 外设/寄存器速查表：小屏显示输出配置（STM32F215RET6 · R08-002） |
| [r08-stm32-f2-periph-003.md](./r08-stm32-f2-periph-003.md) | 外设/寄存器 | stm32-f2 | 边缘 AI 推理与加速：推理时延测量 | STM32F2 外设/寄存器速查表：推理时延测量（STM32F205RBT6 · R08-003） |
| [r08-stm32-f2-periph-004.md](./r08-stm32-f2-periph-004.md) | 外设/寄存器 | stm32-f2 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32F2 外设/寄存器速查表：字库与位图存储布局（STM32F207VGT6 · R08-004） |
| [r08-stm32-f2-periph-005.md](./r08-stm32-f2-periph-005.md) | 外设/寄存器 | stm32-f2 | 音频接口与采集：数字麦克风 I2S 采集 | STM32F2 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F205RGT6 · R08-005） |
| [r08-stm32-f2-periph-006.md](./r08-stm32-f2-periph-006.md) | 外设/寄存器 | stm32-f2 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32F2 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F207ZGT6 · R08-006） |
| [r08-stm32-f2-wiring-001.md](./r08-stm32-f2-wiring-001.md) | 模块接线 | stm32-f2 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32F2 模块接线速查表：CPU/TinyML 推理（STM32F215RET6 · R08-001） |
| [r08-stm32-f2-wiring-002.md](./r08-stm32-f2-wiring-002.md) | 模块接线 | stm32-f2 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32F2 模块接线速查表：背光 PWM 调光频率（STM32F205RBT6 · R08-002） |
| [r08-stm32-f2-wiring-003.md](./r08-stm32-f2-wiring-003.md) | 模块接线 | stm32-f2 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32F2 模块接线速查表：ADC 麦克风采样与偏置（STM32F207VGT6 · R08-003） |
| [r08-stm32-f2-toolchain-001.md](./r08-stm32-f2-toolchain-001.md) | 工具链命令 | stm32-f2 | 音频接口与采集：音频采样率换算 | STM32F2 工具链命令速查表：音频采样率换算（STM32F205RBT6 · R08-001） |
| [r08-stm32-f2-toolchain-002.md](./r08-stm32-f2-toolchain-002.md) | 工具链命令 | stm32-f2 | 摄像头采集与接口：摄像头供电与去耦 | STM32F2 工具链命令速查表：摄像头供电与去耦（STM32F207VGT6 · R08-002） |
| [r08-stm32-f2-toolchain-003.md](./r08-stm32-f2-toolchain-003.md) | 工具链命令 | stm32-f2 | 显示接口与图形：显示电源上电时序 | STM32F2 工具链命令速查表：显示电源上电时序（STM32F205RGT6 · R08-003） |
| [r08-stm32-f2-toolchain-004.md](./r08-stm32-f2-toolchain-004.md) | 工具链命令 | stm32-f2 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32F2 工具链命令速查表：关键词唤醒 KWS（STM32F207ZGT6 · R08-004） |
| [r08-stm32-f2-error-001.md](./r08-stm32-f2-error-001.md) | 错误码 | stm32-f2 | 显示接口与图形：窗口叠加与透明色 | STM32F2 错误码速查表：窗口叠加与透明色（STM32F207VGT6 · R08-001） |
| [r08-stm32-f2-error-002.md](./r08-stm32-f2-error-002.md) | 错误码 | stm32-f2 | 边缘 AI 推理与加速：内存带宽与推理 | STM32F2 错误码速查表：内存带宽与推理（STM32F205RGT6 · R08-002） |
| [r08-stm32-f2-error-003.md](./r08-stm32-f2-error-003.md) | 错误码 | stm32-f2 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32F2 错误码速查表：RGB565 颜色格式转换（STM32F207ZGT6 · R08-003） |
| [r08-stm32-f2-error-004.md](./r08-stm32-f2-error-004.md) | 错误码 | stm32-f2 | 音频接口与采集：音频回环测试方法 | STM32F2 错误码速查表：音频回环测试方法（STM32F215RET6 · R08-004） |
| [r08-stm32-f2-api-001.md](./r08-stm32-f2-api-001.md) | API 对照 | stm32-f2 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32F2 API 对照速查表：OLED 对比度与偏压设置（STM32F205RGT6 · R08-001） |
| [r08-stm32-f2-api-002.md](./r08-stm32-f2-api-002.md) | API 对照 | stm32-f2 | 音频接口与采集：麦克风增益与高通滤波 | STM32F2 API 对照速查表：麦克风增益与高通滤波（STM32F207ZGT6 · R08-002） |
| [r08-stm32-f2-api-003.md](./r08-stm32-f2-api-003.md) | API 对照 | stm32-f2 | 摄像头采集与接口：摄像头时钟干扰 | STM32F2 API 对照速查表：摄像头时钟干扰（STM32F215RET6 · R08-003） |
| [r08-stm32-f2-api-004.md](./r08-stm32-f2-api-004.md) | API 对照 | stm32-f2 | 显示接口与图形：图形显示管线 | STM32F2 API 对照速查表：图形显示管线（STM32F205RBT6 · R08-004） |
| [r08-stm32-f2-porting-001.md](./r08-stm32-f2-porting-001.md) | 移植/验证 | stm32-f2 | 摄像头采集与接口：摄像头待机功耗 | STM32F2 移植/验证速查表：从 STM32F7 迁到 STM32F2——摄像头待机功耗（STM32F7 → STM32F2 · R08-001） |
| [r08-stm32-f2-porting-002.md](./r08-stm32-f2-porting-002.md) | 移植/验证 | stm32-f2 | 显示接口与图形：显示撕裂与刷新同步 | STM32F2 移植/验证速查表：从 STM32F4 迁到 STM32F2——显示撕裂与刷新同步（STM32F4 → STM32F2 · R08-002） |
| [r08-stm32-f2-porting-003.md](./r08-stm32-f2-porting-003.md) | 移植/验证 | stm32-f2 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32F2 移植/验证速查表：从 STM32F7 迁到 STM32F2——边缘模型存储与加载（STM32F7 → STM32F2 · R08-003） |
| [r08-stm32-f3-pinout-001.md](./r08-stm32-f3-pinout-001.md) | 引脚映射 | stm32-f3 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32F3 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F303RCT6 · R08-001） |
| [r08-stm32-f3-pinout-002.md](./r08-stm32-f3-pinout-002.md) | 引脚映射 | stm32-f3 | 音频接口与采集：I2S 主从时钟与采样率 | STM32F3 引脚映射速查表：I2S 主从时钟与采样率（STM32F303VCT6 · R08-002） |
| [r08-stm32-f3-pinout-003.md](./r08-stm32-f3-pinout-003.md) | 引脚映射 | stm32-f3 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32F3 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F334R8T6 · R08-003） |
| [r08-stm32-f3-pinout-004.md](./r08-stm32-f3-pinout-004.md) | 引脚映射 | stm32-f3 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32F3 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-F303RE · R08-004） |
| [r08-stm32-f3-pinout-005.md](./r08-stm32-f3-pinout-005.md) | 引脚映射 | stm32-f3 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32F3 引脚映射速查表：TinyML 模型量化 int8（STM32F302R8T6 · R08-005） |
| [r08-stm32-f3-pinout-006.md](./r08-stm32-f3-pinout-006.md) | 引脚映射 | stm32-f3 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32F3 引脚映射速查表：SPI 时钟频率与刷新率（STM32F303RCT6 · R08-006） |
| [r08-stm32-f3-pinout-007.md](./r08-stm32-f3-pinout-007.md) | 引脚映射 | stm32-f3 | 音频接口与采集：I2S 位深与帧格式 | STM32F3 引脚映射速查表：I2S 位深与帧格式（STM32F303VCT6 · R08-007） |
| [r08-stm32-f3-periph-001.md](./r08-stm32-f3-periph-001.md) | 外设/寄存器 | stm32-f3 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32F3 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F303VCT6 · R08-001） |
| [r08-stm32-f3-periph-002.md](./r08-stm32-f3-periph-002.md) | 外设/寄存器 | stm32-f3 | 显示接口与图形：小屏显示输出配置 | STM32F3 外设/寄存器速查表：小屏显示输出配置（STM32F334R8T6 · R08-002） |
| [r08-stm32-f3-periph-003.md](./r08-stm32-f3-periph-003.md) | 外设/寄存器 | stm32-f3 | 边缘 AI 推理与加速：推理时延测量 | STM32F3 外设/寄存器速查表：推理时延测量（Nucleo-F303RE · R08-003） |
| [r08-stm32-f3-periph-004.md](./r08-stm32-f3-periph-004.md) | 外设/寄存器 | stm32-f3 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32F3 外设/寄存器速查表：字库与位图存储布局（STM32F302R8T6 · R08-004） |
| [r08-stm32-f3-periph-005.md](./r08-stm32-f3-periph-005.md) | 外设/寄存器 | stm32-f3 | 音频接口与采集：数字麦克风 I2S 采集 | STM32F3 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F303RCT6 · R08-005） |
| [r08-stm32-f3-periph-006.md](./r08-stm32-f3-periph-006.md) | 外设/寄存器 | stm32-f3 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32F3 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F303VCT6 · R08-006） |
| [r08-stm32-f3-periph-007.md](./r08-stm32-f3-periph-007.md) | 外设/寄存器 | stm32-f3 | 显示接口与图形：显示图层与窗口裁剪 | STM32F3 外设/寄存器速查表：显示图层与窗口裁剪（STM32F334R8T6 · R08-007） |
| [r08-stm32-f3-wiring-001.md](./r08-stm32-f3-wiring-001.md) | 模块接线 | stm32-f3 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32F3 模块接线速查表：CPU/TinyML 推理（STM32F334R8T6 · R08-001） |
| [r08-stm32-f3-wiring-002.md](./r08-stm32-f3-wiring-002.md) | 模块接线 | stm32-f3 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32F3 模块接线速查表：背光 PWM 调光频率（Nucleo-F303RE · R08-002） |
| [r08-stm32-f3-wiring-003.md](./r08-stm32-f3-wiring-003.md) | 模块接线 | stm32-f3 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32F3 模块接线速查表：ADC 麦克风采样与偏置（STM32F302R8T6 · R08-003） |
| [r08-stm32-f3-wiring-004.md](./r08-stm32-f3-wiring-004.md) | 模块接线 | stm32-f3 | 摄像头采集与接口：自动曝光与白平衡 | STM32F3 模块接线速查表：自动曝光与白平衡（STM32F303RCT6 · R08-004） |
| [r08-stm32-f3-toolchain-001.md](./r08-stm32-f3-toolchain-001.md) | 工具链命令 | stm32-f3 | 音频接口与采集：音频采样率换算 | STM32F3 工具链命令速查表：音频采样率换算（Nucleo-F303RE · R08-001） |
| [r08-stm32-f3-toolchain-002.md](./r08-stm32-f3-toolchain-002.md) | 工具链命令 | stm32-f3 | 摄像头采集与接口：摄像头供电与去耦 | STM32F3 工具链命令速查表：摄像头供电与去耦（STM32F302R8T6 · R08-002） |
| [r08-stm32-f3-toolchain-003.md](./r08-stm32-f3-toolchain-003.md) | 工具链命令 | stm32-f3 | 显示接口与图形：显示电源上电时序 | STM32F3 工具链命令速查表：显示电源上电时序（STM32F303RCT6 · R08-003） |
| [r08-stm32-f3-toolchain-004.md](./r08-stm32-f3-toolchain-004.md) | 工具链命令 | stm32-f3 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32F3 工具链命令速查表：关键词唤醒 KWS（STM32F303VCT6 · R08-004） |
| [r08-stm32-f3-toolchain-005.md](./r08-stm32-f3-toolchain-005.md) | 工具链命令 | stm32-f3 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32F3 工具链命令速查表：SPI 屏 DMA 刷新（STM32F334R8T6 · R08-005） |
| [r08-stm32-f3-error-001.md](./r08-stm32-f3-error-001.md) | 错误码 | stm32-f3 | 显示接口与图形：窗口叠加与透明色 | STM32F3 错误码速查表：窗口叠加与透明色（STM32F302R8T6 · R08-001） |
| [r08-stm32-f3-error-002.md](./r08-stm32-f3-error-002.md) | 错误码 | stm32-f3 | 边缘 AI 推理与加速：内存带宽与推理 | STM32F3 错误码速查表：内存带宽与推理（STM32F303RCT6 · R08-002） |
| [r08-stm32-f3-error-003.md](./r08-stm32-f3-error-003.md) | 错误码 | stm32-f3 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32F3 错误码速查表：RGB565 颜色格式转换（STM32F303VCT6 · R08-003） |
| [r08-stm32-f3-error-004.md](./r08-stm32-f3-error-004.md) | 错误码 | stm32-f3 | 音频接口与采集：音频回环测试方法 | STM32F3 错误码速查表：音频回环测试方法（STM32F334R8T6 · R08-004） |
| [r08-stm32-f3-error-005.md](./r08-stm32-f3-error-005.md) | 错误码 | stm32-f3 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32F3 错误码速查表：摄像头帧丢弃排查（Nucleo-F303RE · R08-005） |
| [r08-stm32-f3-api-001.md](./r08-stm32-f3-api-001.md) | API 对照 | stm32-f3 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32F3 API 对照速查表：OLED 对比度与偏压设置（STM32F303RCT6 · R08-001） |
| [r08-stm32-f3-api-002.md](./r08-stm32-f3-api-002.md) | API 对照 | stm32-f3 | 音频接口与采集：麦克风增益与高通滤波 | STM32F3 API 对照速查表：麦克风增益与高通滤波（STM32F303VCT6 · R08-002） |
| [r08-stm32-f3-api-003.md](./r08-stm32-f3-api-003.md) | API 对照 | stm32-f3 | 摄像头采集与接口：摄像头时钟干扰 | STM32F3 API 对照速查表：摄像头时钟干扰（STM32F334R8T6 · R08-003） |
| [r08-stm32-f3-api-004.md](./r08-stm32-f3-api-004.md) | API 对照 | stm32-f3 | 显示接口与图形：图形显示管线 | STM32F3 API 对照速查表：图形显示管线（Nucleo-F303RE · R08-004） |
| [r08-stm32-f3-porting-001.md](./r08-stm32-f3-porting-001.md) | 移植/验证 | stm32-f3 | 摄像头采集与接口：摄像头待机功耗 | STM32F3 移植/验证速查表：从 STM32L1 迁到 STM32F3——摄像头待机功耗（STM32L1 → STM32F3 · R08-001） |
| [r08-stm32-f3-porting-002.md](./r08-stm32-f3-porting-002.md) | 移植/验证 | stm32-f3 | 显示接口与图形：显示撕裂与刷新同步 | STM32F3 移植/验证速查表：从 STM32L0 迁到 STM32F3——显示撕裂与刷新同步（STM32L0 → STM32F3 · R08-002） |
| [r08-stm32-f3-porting-003.md](./r08-stm32-f3-porting-003.md) | 移植/验证 | stm32-f3 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32F3 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F3——边缘模型存储与加载（STM32L4/L4+ → STM32F3 · R08-003） |
| [r08-stm32-f4-pinout-001.md](./r08-stm32-f4-pinout-001.md) | 引脚映射 | stm32-f4 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F407VGT6 · R08-001） |
| [r08-stm32-f4-pinout-002.md](./r08-stm32-f4-pinout-002.md) | 引脚映射 | stm32-f4 | 音频接口与采集：I2S 主从时钟与采样率 | STM32F4 引脚映射速查表：I2S 主从时钟与采样率（STM32F405RGT6 · R08-002） |
| [r08-stm32-f4-pinout-003.md](./r08-stm32-f4-pinout-003.md) | 引脚映射 | stm32-f4 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32F4 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F411CEU6 · R08-003） |
| [r08-stm32-f4-pinout-004.md](./r08-stm32-f4-pinout-004.md) | 引脚映射 | stm32-f4 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32F4 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32F429IGT6 · R08-004） |
| [r08-stm32-f4-pinout-005.md](./r08-stm32-f4-pinout-005.md) | 引脚映射 | stm32-f4 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32F4 引脚映射速查表：TinyML 模型量化 int8（Discovery STM32F407G-DISC1 · R08-005） |
| [r08-stm32-f4-pinout-006.md](./r08-stm32-f4-pinout-006.md) | 引脚映射 | stm32-f4 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32F4 引脚映射速查表：SPI 时钟频率与刷新率（STM32F407VGT6 · R08-006） |
| [r08-stm32-f4-pinout-007.md](./r08-stm32-f4-pinout-007.md) | 引脚映射 | stm32-f4 | 音频接口与采集：I2S 位深与帧格式 | STM32F4 引脚映射速查表：I2S 位深与帧格式（STM32F405RGT6 · R08-007） |
| [r08-stm32-f4-pinout-008.md](./r08-stm32-f4-pinout-008.md) | 引脚映射 | stm32-f4 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STM32F4 引脚映射速查表：摄像头串口链路 通道与速率（STM32F411CEU6 · R08-008） |
| [r08-stm32-f4-pinout-009.md](./r08-stm32-f4-pinout-009.md) | 引脚映射 | stm32-f4 | 显示接口与图形：SPI 屏初始化与通道核对 | STM32F4 引脚映射速查表：SPI 屏初始化与通道核对（STM32F429IGT6 · R08-009） |
| [r08-stm32-f4-pinout-010.md](./r08-stm32-f4-pinout-010.md) | 引脚映射 | stm32-f4 | 边缘 AI 推理与加速：模型算子与内存规划 | STM32F4 引脚映射速查表：模型算子与内存规划（Discovery STM32F407G-DISC1 · R08-010） |
| [r08-stm32-f4-pinout-011.md](./r08-stm32-f4-pinout-011.md) | 引脚映射 | stm32-f4 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | STM32F4 引脚映射速查表：I2C OLED 地址与页刷新（STM32F407VGT6 · R08-011） |
| [r08-stm32-f4-pinout-012.md](./r08-stm32-f4-pinout-012.md) | 引脚映射 | stm32-f4 | 音频接口与采集：I2S DMA 循环缓冲 | STM32F4 引脚映射速查表：I2S DMA 循环缓冲（STM32F405RGT6 · R08-012） |
| [r08-stm32-f4-periph-001.md](./r08-stm32-f4-periph-001.md) | 外设/寄存器 | stm32-f4 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32F4 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F405RGT6 · R08-001） |
| [r08-stm32-f4-periph-002.md](./r08-stm32-f4-periph-002.md) | 外设/寄存器 | stm32-f4 | 显示接口与图形：小屏显示输出配置 | STM32F4 外设/寄存器速查表：小屏显示输出配置（STM32F411CEU6 · R08-002） |
| [r08-stm32-f4-periph-003.md](./r08-stm32-f4-periph-003.md) | 外设/寄存器 | stm32-f4 | 边缘 AI 推理与加速：推理时延测量 | STM32F4 外设/寄存器速查表：推理时延测量（STM32F429IGT6 · R08-003） |
| [r08-stm32-f4-periph-004.md](./r08-stm32-f4-periph-004.md) | 外设/寄存器 | stm32-f4 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32F4 外设/寄存器速查表：字库与位图存储布局（Discovery STM32F407G-DISC1 · R08-004） |
| [r08-stm32-f4-periph-005.md](./r08-stm32-f4-periph-005.md) | 外设/寄存器 | stm32-f4 | 音频接口与采集：数字麦克风 I2S 采集 | STM32F4 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F407VGT6 · R08-005） |
| [r08-stm32-f4-periph-006.md](./r08-stm32-f4-periph-006.md) | 外设/寄存器 | stm32-f4 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F405RGT6 · R08-006） |
| [r08-stm32-f4-periph-007.md](./r08-stm32-f4-periph-007.md) | 外设/寄存器 | stm32-f4 | 显示接口与图形：显示图层与窗口裁剪 | STM32F4 外设/寄存器速查表：显示图层与窗口裁剪（STM32F411CEU6 · R08-007） |
| [r08-stm32-f4-periph-008.md](./r08-stm32-f4-periph-008.md) | 外设/寄存器 | stm32-f4 | 边缘 AI 推理与加速：摄像头推理流水线 | STM32F4 外设/寄存器速查表：摄像头推理流水线（STM32F429IGT6 · R08-008） |
| [r08-stm32-f4-periph-009.md](./r08-stm32-f4-periph-009.md) | 外设/寄存器 | stm32-f4 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STM32F4 外设/寄存器速查表：LVGL 缓冲与刷新区域（Discovery STM32F407G-DISC1 · R08-009） |
| [r08-stm32-f4-periph-010.md](./r08-stm32-f4-periph-010.md) | 外设/寄存器 | stm32-f4 | 音频接口与采集：SAI 与 I2S 接口差异 | STM32F4 外设/寄存器速查表：SAI 与 I2S 接口差异（STM32F407VGT6 · R08-010） |
| [r08-stm32-f4-periph-011.md](./r08-stm32-f4-periph-011.md) | 外设/寄存器 | stm32-f4 | 摄像头采集与接口：JPEG 帧获取与解码 | STM32F4 外设/寄存器速查表：JPEG 帧获取与解码（STM32F405RGT6 · R08-011） |
| [r08-stm32-f4-periph-012.md](./r08-stm32-f4-periph-012.md) | 外设/寄存器 | stm32-f4 | 显示接口与图形：DMA/CPU 图形填充 | STM32F4 外设/寄存器速查表：DMA/CPU 图形填充（STM32F411CEU6 · R08-012） |
| [r08-stm32-f4-wiring-001.md](./r08-stm32-f4-wiring-001.md) | 模块接线 | stm32-f4 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32F4 模块接线速查表：CPU/TinyML 推理（STM32F411CEU6 · R08-001） |
| [r08-stm32-f4-wiring-002.md](./r08-stm32-f4-wiring-002.md) | 模块接线 | stm32-f4 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32F4 模块接线速查表：背光 PWM 调光频率（STM32F429IGT6 · R08-002） |
| [r08-stm32-f4-wiring-003.md](./r08-stm32-f4-wiring-003.md) | 模块接线 | stm32-f4 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32F4 模块接线速查表：ADC 麦克风采样与偏置（Discovery STM32F407G-DISC1 · R08-003） |
| [r08-stm32-f4-wiring-004.md](./r08-stm32-f4-wiring-004.md) | 模块接线 | stm32-f4 | 摄像头采集与接口：自动曝光与白平衡 | STM32F4 模块接线速查表：自动曝光与白平衡（STM32F407VGT6 · R08-004） |
| [r08-stm32-f4-wiring-005.md](./r08-stm32-f4-wiring-005.md) | 模块接线 | stm32-f4 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STM32F4 模块接线速查表：帧缓冲双缓冲与撕裂（STM32F405RGT6 · R08-005） |
| [r08-stm32-f4-wiring-006.md](./r08-stm32-f4-wiring-006.md) | 模块接线 | stm32-f4 | 边缘 AI 推理与加速：模型转换与校准集 | STM32F4 模块接线速查表：模型转换与校准集（STM32F411CEU6 · R08-006） |
| [r08-stm32-f4-wiring-007.md](./r08-stm32-f4-wiring-007.md) | 模块接线 | stm32-f4 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | STM32F4 模块接线速查表：SPI 屏初始化序列（STM32F429IGT6 · R08-007） |
| [r08-stm32-f4-toolchain-001.md](./r08-stm32-f4-toolchain-001.md) | 工具链命令 | stm32-f4 | 音频接口与采集：音频采样率换算 | STM32F4 工具链命令速查表：音频采样率换算（STM32F429IGT6 · R08-001） |
| [r08-stm32-f4-toolchain-002.md](./r08-stm32-f4-toolchain-002.md) | 工具链命令 | stm32-f4 | 摄像头采集与接口：摄像头供电与去耦 | STM32F4 工具链命令速查表：摄像头供电与去耦（Discovery STM32F407G-DISC1 · R08-002） |
| [r08-stm32-f4-toolchain-003.md](./r08-stm32-f4-toolchain-003.md) | 工具链命令 | stm32-f4 | 显示接口与图形：显示电源上电时序 | STM32F4 工具链命令速查表：显示电源上电时序（STM32F407VGT6 · R08-003） |
| [r08-stm32-f4-toolchain-004.md](./r08-stm32-f4-toolchain-004.md) | 工具链命令 | stm32-f4 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32F4 工具链命令速查表：关键词唤醒 KWS（STM32F405RGT6 · R08-004） |
| [r08-stm32-f4-toolchain-005.md](./r08-stm32-f4-toolchain-005.md) | 工具链命令 | stm32-f4 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32F4 工具链命令速查表：SPI 屏 DMA 刷新（STM32F411CEU6 · R08-005） |
| [r08-stm32-f4-toolchain-006.md](./r08-stm32-f4-toolchain-006.md) | 工具链命令 | stm32-f4 | 音频接口与采集：音频缓冲欠载处理 | STM32F4 工具链命令速查表：音频缓冲欠载处理（STM32F429IGT6 · R08-006） |
| [r08-stm32-f4-toolchain-007.md](./r08-stm32-f4-toolchain-007.md) | 工具链命令 | stm32-f4 | 摄像头采集与接口：排线长度与信号完整性 | STM32F4 工具链命令速查表：排线长度与信号完整性（Discovery STM32F407G-DISC1 · R08-007） |
| [r08-stm32-f4-toolchain-008.md](./r08-stm32-f4-toolchain-008.md) | 工具链命令 | stm32-f4 | 显示接口与图形：屏初始化命令序列 | STM32F4 工具链命令速查表：屏初始化命令序列（STM32F407VGT6 · R08-008） |
| [r08-stm32-f4-toolchain-009.md](./r08-stm32-f4-toolchain-009.md) | 工具链命令 | stm32-f4 | 边缘 AI 推理与加速：视觉唤醒词 | STM32F4 工具链命令速查表：视觉唤醒词（STM32F405RGT6 · R08-009） |
| [r08-stm32-f4-error-001.md](./r08-stm32-f4-error-001.md) | 错误码 | stm32-f4 | 显示接口与图形：窗口叠加与透明色 | STM32F4 错误码速查表：窗口叠加与透明色（Discovery STM32F407G-DISC1 · R08-001） |
| [r08-stm32-f4-error-002.md](./r08-stm32-f4-error-002.md) | 错误码 | stm32-f4 | 边缘 AI 推理与加速：内存带宽与推理 | STM32F4 错误码速查表：内存带宽与推理（STM32F407VGT6 · R08-002） |
| [r08-stm32-f4-error-003.md](./r08-stm32-f4-error-003.md) | 错误码 | stm32-f4 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32F4 错误码速查表：RGB565 颜色格式转换（STM32F405RGT6 · R08-003） |
| [r08-stm32-f4-error-004.md](./r08-stm32-f4-error-004.md) | 错误码 | stm32-f4 | 音频接口与采集：音频回环测试方法 | STM32F4 错误码速查表：音频回环测试方法（STM32F411CEU6 · R08-004） |
| [r08-stm32-f4-error-005.md](./r08-stm32-f4-error-005.md) | 错误码 | stm32-f4 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32F4 错误码速查表：摄像头帧丢弃排查（STM32F429IGT6 · R08-005） |
| [r08-stm32-f4-error-006.md](./r08-stm32-f4-error-006.md) | 错误码 | stm32-f4 | 显示接口与图形：显示色彩格式与色深 | STM32F4 错误码速查表：显示色彩格式与色深（Discovery STM32F407G-DISC1 · R08-006） |
| [r08-stm32-f4-error-007.md](./r08-stm32-f4-error-007.md) | 错误码 | stm32-f4 | 边缘 AI 推理与加速：双缓冲采集推理 | STM32F4 错误码速查表：双缓冲采集推理（STM32F407VGT6 · R08-007） |
| [r08-stm32-f4-api-001.md](./r08-stm32-f4-api-001.md) | API 对照 | stm32-f4 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32F4 API 对照速查表：OLED 对比度与偏压设置（STM32F407VGT6 · R08-001） |
| [r08-stm32-f4-api-002.md](./r08-stm32-f4-api-002.md) | API 对照 | stm32-f4 | 音频接口与采集：麦克风增益与高通滤波 | STM32F4 API 对照速查表：麦克风增益与高通滤波（STM32F405RGT6 · R08-002） |
| [r08-stm32-f4-api-003.md](./r08-stm32-f4-api-003.md) | API 对照 | stm32-f4 | 摄像头采集与接口：摄像头时钟干扰 | STM32F4 API 对照速查表：摄像头时钟干扰（STM32F411CEU6 · R08-003） |
| [r08-stm32-f4-api-004.md](./r08-stm32-f4-api-004.md) | API 对照 | stm32-f4 | 显示接口与图形：图形显示管线 | STM32F4 API 对照速查表：图形显示管线（STM32F429IGT6 · R08-004） |
| [r08-stm32-f4-api-005.md](./r08-stm32-f4-api-005.md) | API 对照 | stm32-f4 | 边缘 AI 推理与加速：推理功耗与散热 | STM32F4 API 对照速查表：推理功耗与散热（Discovery STM32F407G-DISC1 · R08-005） |
| [r08-stm32-f4-api-006.md](./r08-stm32-f4-api-006.md) | API 对照 | stm32-f4 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | STM32F4 API 对照速查表：TFT 复位与上电时序（STM32F407VGT6 · R08-006） |
| [r08-stm32-f4-api-007.md](./r08-stm32-f4-api-007.md) | API 对照 | stm32-f4 | 音频接口与采集：麦克风偏置与隔直电容 | STM32F4 API 对照速查表：麦克风偏置与隔直电容（STM32F405RGT6 · R08-007） |
| [r08-stm32-f4-api-008.md](./r08-stm32-f4-api-008.md) | API 对照 | stm32-f4 | 摄像头采集与接口：图像格式 RGB/YUV | STM32F4 API 对照速查表：图像格式 RGB/YUV（STM32F411CEU6 · R08-008） |
| [r08-stm32-f4-porting-001.md](./r08-stm32-f4-porting-001.md) | 移植/验证 | stm32-f4 | 摄像头采集与接口：摄像头待机功耗 | STM32F4 移植/验证速查表：从 STM32L0 迁到 STM32F4——摄像头待机功耗（STM32L0 → STM32F4 · R08-001） |
| [r08-stm32-f4-porting-002.md](./r08-stm32-f4-porting-002.md) | 移植/验证 | stm32-f4 | 显示接口与图形：显示撕裂与刷新同步 | STM32F4 移植/验证速查表：从 STM32H7 迁到 STM32F4——显示撕裂与刷新同步（STM32H7 → STM32F4 · R08-002） |
| [r08-stm32-f4-porting-003.md](./r08-stm32-f4-porting-003.md) | 移植/验证 | stm32-f4 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32F4 移植/验证速查表：从 STM32F7 迁到 STM32F4——边缘模型存储与加载（STM32F7 → STM32F4 · R08-003） |
| [r08-stm32-f4-porting-004.md](./r08-stm32-f4-porting-004.md) | 移植/验证 | stm32-f4 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——低功耗显示刷新策略（STM32L5 → STM32F4 · R08-004） |
| [r08-stm32-f4-porting-005.md](./r08-stm32-f4-porting-005.md) | 移植/验证 | stm32-f4 | 音频接口与采集：音频 THD 测量 | STM32F4 移植/验证速查表：从 STM32G4 迁到 STM32F4——音频 THD 测量（STM32G4 → STM32F4 · R08-005） |
| [r08-stm32-f7-pinout-001.md](./r08-stm32-f7-pinout-001.md) | 引脚映射 | stm32-f7 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32F7 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F746ZGT6 · R08-001） |
| [r08-stm32-f7-pinout-002.md](./r08-stm32-f7-pinout-002.md) | 引脚映射 | stm32-f7 | 音频接口与采集：I2S 主从时钟与采样率 | STM32F7 引脚映射速查表：I2S 主从时钟与采样率（STM32F767ZIT6 · R08-002） |
| [r08-stm32-f7-pinout-003.md](./r08-stm32-f7-pinout-003.md) | 引脚映射 | stm32-f7 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32F7 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F722RET6 · R08-003） |
| [r08-stm32-f7-pinout-004.md](./r08-stm32-f7-pinout-004.md) | 引脚映射 | stm32-f7 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32F7 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32F746G-DISCO · R08-004） |
| [r08-stm32-f7-pinout-005.md](./r08-stm32-f7-pinout-005.md) | 引脚映射 | stm32-f7 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32F7 引脚映射速查表：TinyML 模型量化 int8（Nucleo-F767ZI · R08-005） |
| [r08-stm32-f7-pinout-006.md](./r08-stm32-f7-pinout-006.md) | 引脚映射 | stm32-f7 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32F7 引脚映射速查表：SPI 时钟频率与刷新率（STM32F746ZGT6 · R08-006） |
| [r08-stm32-f7-pinout-007.md](./r08-stm32-f7-pinout-007.md) | 引脚映射 | stm32-f7 | 音频接口与采集：I2S 位深与帧格式 | STM32F7 引脚映射速查表：I2S 位深与帧格式（STM32F767ZIT6 · R08-007） |
| [r08-stm32-f7-pinout-008.md](./r08-stm32-f7-pinout-008.md) | 引脚映射 | stm32-f7 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STM32F7 引脚映射速查表：摄像头串口链路 通道与速率（STM32F722RET6 · R08-008） |
| [r08-stm32-f7-pinout-009.md](./r08-stm32-f7-pinout-009.md) | 引脚映射 | stm32-f7 | 显示接口与图形：SPI 屏初始化与通道核对 | STM32F7 引脚映射速查表：SPI 屏初始化与通道核对（STM32F746G-DISCO · R08-009） |
| [r08-stm32-f7-periph-001.md](./r08-stm32-f7-periph-001.md) | 外设/寄存器 | stm32-f7 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32F7 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F767ZIT6 · R08-001） |
| [r08-stm32-f7-periph-002.md](./r08-stm32-f7-periph-002.md) | 外设/寄存器 | stm32-f7 | 显示接口与图形：小屏显示输出配置 | STM32F7 外设/寄存器速查表：小屏显示输出配置（STM32F722RET6 · R08-002） |
| [r08-stm32-f7-periph-003.md](./r08-stm32-f7-periph-003.md) | 外设/寄存器 | stm32-f7 | 边缘 AI 推理与加速：推理时延测量 | STM32F7 外设/寄存器速查表：推理时延测量（STM32F746G-DISCO · R08-003） |
| [r08-stm32-f7-periph-004.md](./r08-stm32-f7-periph-004.md) | 外设/寄存器 | stm32-f7 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32F7 外设/寄存器速查表：字库与位图存储布局（Nucleo-F767ZI · R08-004） |
| [r08-stm32-f7-periph-005.md](./r08-stm32-f7-periph-005.md) | 外设/寄存器 | stm32-f7 | 音频接口与采集：数字麦克风 I2S 采集 | STM32F7 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F746ZGT6 · R08-005） |
| [r08-stm32-f7-periph-006.md](./r08-stm32-f7-periph-006.md) | 外设/寄存器 | stm32-f7 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32F7 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F767ZIT6 · R08-006） |
| [r08-stm32-f7-periph-007.md](./r08-stm32-f7-periph-007.md) | 外设/寄存器 | stm32-f7 | 显示接口与图形：显示图层与窗口裁剪 | STM32F7 外设/寄存器速查表：显示图层与窗口裁剪（STM32F722RET6 · R08-007） |
| [r08-stm32-f7-periph-008.md](./r08-stm32-f7-periph-008.md) | 外设/寄存器 | stm32-f7 | 边缘 AI 推理与加速：摄像头推理流水线 | STM32F7 外设/寄存器速查表：摄像头推理流水线（STM32F746G-DISCO · R08-008） |
| [r08-stm32-f7-periph-009.md](./r08-stm32-f7-periph-009.md) | 外设/寄存器 | stm32-f7 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STM32F7 外设/寄存器速查表：LVGL 缓冲与刷新区域（Nucleo-F767ZI · R08-009） |
| [r08-stm32-f7-wiring-001.md](./r08-stm32-f7-wiring-001.md) | 模块接线 | stm32-f7 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32F7 模块接线速查表：CPU/TinyML 推理（STM32F722RET6 · R08-001） |
| [r08-stm32-f7-wiring-002.md](./r08-stm32-f7-wiring-002.md) | 模块接线 | stm32-f7 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32F7 模块接线速查表：背光 PWM 调光频率（STM32F746G-DISCO · R08-002） |
| [r08-stm32-f7-wiring-003.md](./r08-stm32-f7-wiring-003.md) | 模块接线 | stm32-f7 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32F7 模块接线速查表：ADC 麦克风采样与偏置（Nucleo-F767ZI · R08-003） |
| [r08-stm32-f7-wiring-004.md](./r08-stm32-f7-wiring-004.md) | 模块接线 | stm32-f7 | 摄像头采集与接口：自动曝光与白平衡 | STM32F7 模块接线速查表：自动曝光与白平衡（STM32F746ZGT6 · R08-004） |
| [r08-stm32-f7-wiring-005.md](./r08-stm32-f7-wiring-005.md) | 模块接线 | stm32-f7 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STM32F7 模块接线速查表：帧缓冲双缓冲与撕裂（STM32F767ZIT6 · R08-005） |
| [r08-stm32-f7-toolchain-001.md](./r08-stm32-f7-toolchain-001.md) | 工具链命令 | stm32-f7 | 音频接口与采集：音频采样率换算 | STM32F7 工具链命令速查表：音频采样率换算（STM32F746G-DISCO · R08-001） |
| [r08-stm32-f7-toolchain-002.md](./r08-stm32-f7-toolchain-002.md) | 工具链命令 | stm32-f7 | 摄像头采集与接口：摄像头供电与去耦 | STM32F7 工具链命令速查表：摄像头供电与去耦（Nucleo-F767ZI · R08-002） |
| [r08-stm32-f7-toolchain-003.md](./r08-stm32-f7-toolchain-003.md) | 工具链命令 | stm32-f7 | 显示接口与图形：显示电源上电时序 | STM32F7 工具链命令速查表：显示电源上电时序（STM32F746ZGT6 · R08-003） |
| [r08-stm32-f7-toolchain-004.md](./r08-stm32-f7-toolchain-004.md) | 工具链命令 | stm32-f7 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32F7 工具链命令速查表：关键词唤醒 KWS（STM32F767ZIT6 · R08-004） |
| [r08-stm32-f7-toolchain-005.md](./r08-stm32-f7-toolchain-005.md) | 工具链命令 | stm32-f7 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32F7 工具链命令速查表：SPI 屏 DMA 刷新（STM32F722RET6 · R08-005） |
| [r08-stm32-f7-toolchain-006.md](./r08-stm32-f7-toolchain-006.md) | 工具链命令 | stm32-f7 | 音频接口与采集：音频缓冲欠载处理 | STM32F7 工具链命令速查表：音频缓冲欠载处理（STM32F746G-DISCO · R08-006） |
| [r08-stm32-f7-error-001.md](./r08-stm32-f7-error-001.md) | 错误码 | stm32-f7 | 显示接口与图形：窗口叠加与透明色 | STM32F7 错误码速查表：窗口叠加与透明色（Nucleo-F767ZI · R08-001） |
| [r08-stm32-f7-error-002.md](./r08-stm32-f7-error-002.md) | 错误码 | stm32-f7 | 边缘 AI 推理与加速：内存带宽与推理 | STM32F7 错误码速查表：内存带宽与推理（STM32F746ZGT6 · R08-002） |
| [r08-stm32-f7-error-003.md](./r08-stm32-f7-error-003.md) | 错误码 | stm32-f7 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32F7 错误码速查表：RGB565 颜色格式转换（STM32F767ZIT6 · R08-003） |
| [r08-stm32-f7-error-004.md](./r08-stm32-f7-error-004.md) | 错误码 | stm32-f7 | 音频接口与采集：音频回环测试方法 | STM32F7 错误码速查表：音频回环测试方法（STM32F722RET6 · R08-004） |
| [r08-stm32-f7-error-005.md](./r08-stm32-f7-error-005.md) | 错误码 | stm32-f7 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32F7 错误码速查表：摄像头帧丢弃排查（STM32F746G-DISCO · R08-005） |
| [r08-stm32-f7-error-006.md](./r08-stm32-f7-error-006.md) | 错误码 | stm32-f7 | 显示接口与图形：显示色彩格式与色深 | STM32F7 错误码速查表：显示色彩格式与色深（Nucleo-F767ZI · R08-006） |
| [r08-stm32-f7-api-001.md](./r08-stm32-f7-api-001.md) | API 对照 | stm32-f7 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32F7 API 对照速查表：OLED 对比度与偏压设置（STM32F746ZGT6 · R08-001） |
| [r08-stm32-f7-api-002.md](./r08-stm32-f7-api-002.md) | API 对照 | stm32-f7 | 音频接口与采集：麦克风增益与高通滤波 | STM32F7 API 对照速查表：麦克风增益与高通滤波（STM32F767ZIT6 · R08-002） |
| [r08-stm32-f7-api-003.md](./r08-stm32-f7-api-003.md) | API 对照 | stm32-f7 | 摄像头采集与接口：摄像头时钟干扰 | STM32F7 API 对照速查表：摄像头时钟干扰（STM32F722RET6 · R08-003） |
| [r08-stm32-f7-api-004.md](./r08-stm32-f7-api-004.md) | API 对照 | stm32-f7 | 显示接口与图形：图形显示管线 | STM32F7 API 对照速查表：图形显示管线（STM32F746G-DISCO · R08-004） |
| [r08-stm32-f7-api-005.md](./r08-stm32-f7-api-005.md) | API 对照 | stm32-f7 | 边缘 AI 推理与加速：推理功耗与散热 | STM32F7 API 对照速查表：推理功耗与散热（Nucleo-F767ZI · R08-005） |
| [r08-stm32-f7-api-006.md](./r08-stm32-f7-api-006.md) | API 对照 | stm32-f7 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | STM32F7 API 对照速查表：TFT 复位与上电时序（STM32F746ZGT6 · R08-006） |
| [r08-stm32-f7-porting-001.md](./r08-stm32-f7-porting-001.md) | 移植/验证 | stm32-f7 | 摄像头采集与接口：摄像头待机功耗 | STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——摄像头待机功耗（STM32F2 → STM32F7 · R08-001） |
| [r08-stm32-f7-porting-002.md](./r08-stm32-f7-porting-002.md) | 移植/验证 | stm32-f7 | 显示接口与图形：显示撕裂与刷新同步 | STM32F7 移植/验证速查表：从 STM32L5 迁到 STM32F7——显示撕裂与刷新同步（STM32L5 → STM32F7 · R08-002） |
| [r08-stm32-f7-porting-003.md](./r08-stm32-f7-porting-003.md) | 移植/验证 | stm32-f7 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32F7 移植/验证速查表：从 STM32H7 迁到 STM32F7——边缘模型存储与加载（STM32H7 → STM32F7 · R08-003） |
| [r08-stm32-f7-porting-004.md](./r08-stm32-f7-porting-004.md) | 移植/验证 | stm32-f7 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STM32F7 移植/验证速查表：从 STM32WB 迁到 STM32F7——低功耗显示刷新策略（STM32WB → STM32F7 · R08-004） |
| [r08-stm32-g0-pinout-001.md](./r08-stm32-g0-pinout-001.md) | 引脚映射 | stm32-g0 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32G0 引脚映射速查表：SPI 屏片选与 DC 时序（STM32G030F6P6 · R08-001） |
| [r08-stm32-g0-pinout-002.md](./r08-stm32-g0-pinout-002.md) | 引脚映射 | stm32-g0 | 音频接口与采集：I2S 主从时钟与采样率 | STM32G0 引脚映射速查表：I2S 主从时钟与采样率（STM32G071RBT6 · R08-002） |
| [r08-stm32-g0-pinout-003.md](./r08-stm32-g0-pinout-003.md) | 引脚映射 | stm32-g0 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32G0 引脚映射速查表：SPI/UART 摄像头模块时序（STM32G0B1RET6 · R08-003） |
| [r08-stm32-g0-pinout-004.md](./r08-stm32-g0-pinout-004.md) | 引脚映射 | stm32-g0 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32G0 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-G071RB · R08-004） |
| [r08-stm32-g0-pinout-005.md](./r08-stm32-g0-pinout-005.md) | 引脚映射 | stm32-g0 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32G0 引脚映射速查表：TinyML 模型量化 int8（STM32G031K8T6 · R08-005） |
| [r08-stm32-g0-pinout-006.md](./r08-stm32-g0-pinout-006.md) | 引脚映射 | stm32-g0 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32G0 引脚映射速查表：SPI 时钟频率与刷新率（STM32G030F6P6 · R08-006） |
| [r08-stm32-g0-pinout-007.md](./r08-stm32-g0-pinout-007.md) | 引脚映射 | stm32-g0 | 音频接口与采集：I2S 位深与帧格式 | STM32G0 引脚映射速查表：I2S 位深与帧格式（STM32G071RBT6 · R08-007） |
| [r08-stm32-g0-pinout-008.md](./r08-stm32-g0-pinout-008.md) | 引脚映射 | stm32-g0 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STM32G0 引脚映射速查表：摄像头串口链路 通道与速率（STM32G0B1RET6 · R08-008） |
| [r08-stm32-g0-periph-001.md](./r08-stm32-g0-periph-001.md) | 外设/寄存器 | stm32-g0 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32G0 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32G071RBT6 · R08-001） |
| [r08-stm32-g0-periph-002.md](./r08-stm32-g0-periph-002.md) | 外设/寄存器 | stm32-g0 | 显示接口与图形：小屏显示输出配置 | STM32G0 外设/寄存器速查表：小屏显示输出配置（STM32G0B1RET6 · R08-002） |
| [r08-stm32-g0-periph-003.md](./r08-stm32-g0-periph-003.md) | 外设/寄存器 | stm32-g0 | 边缘 AI 推理与加速：推理时延测量 | STM32G0 外设/寄存器速查表：推理时延测量（Nucleo-G071RB · R08-003） |
| [r08-stm32-g0-periph-004.md](./r08-stm32-g0-periph-004.md) | 外设/寄存器 | stm32-g0 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32G0 外设/寄存器速查表：字库与位图存储布局（STM32G031K8T6 · R08-004） |
| [r08-stm32-g0-periph-005.md](./r08-stm32-g0-periph-005.md) | 外设/寄存器 | stm32-g0 | 音频接口与采集：数字麦克风 I2S 采集 | STM32G0 外设/寄存器速查表：数字麦克风 I2S 采集（STM32G030F6P6 · R08-005） |
| [r08-stm32-g0-periph-006.md](./r08-stm32-g0-periph-006.md) | 外设/寄存器 | stm32-g0 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32G0 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32G071RBT6 · R08-006） |
| [r08-stm32-g0-periph-007.md](./r08-stm32-g0-periph-007.md) | 外设/寄存器 | stm32-g0 | 显示接口与图形：显示图层与窗口裁剪 | STM32G0 外设/寄存器速查表：显示图层与窗口裁剪（STM32G0B1RET6 · R08-007） |
| [r08-stm32-g0-periph-008.md](./r08-stm32-g0-periph-008.md) | 外设/寄存器 | stm32-g0 | 边缘 AI 推理与加速：摄像头推理流水线 | STM32G0 外设/寄存器速查表：摄像头推理流水线（Nucleo-G071RB · R08-008） |
| [r08-stm32-g0-wiring-001.md](./r08-stm32-g0-wiring-001.md) | 模块接线 | stm32-g0 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32G0 模块接线速查表：CPU/TinyML 推理（STM32G0B1RET6 · R08-001） |
| [r08-stm32-g0-wiring-002.md](./r08-stm32-g0-wiring-002.md) | 模块接线 | stm32-g0 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32G0 模块接线速查表：背光 PWM 调光频率（Nucleo-G071RB · R08-002） |
| [r08-stm32-g0-wiring-003.md](./r08-stm32-g0-wiring-003.md) | 模块接线 | stm32-g0 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32G0 模块接线速查表：ADC 麦克风采样与偏置（STM32G031K8T6 · R08-003） |
| [r08-stm32-g0-wiring-004.md](./r08-stm32-g0-wiring-004.md) | 模块接线 | stm32-g0 | 摄像头采集与接口：自动曝光与白平衡 | STM32G0 模块接线速查表：自动曝光与白平衡（STM32G030F6P6 · R08-004） |
| [r08-stm32-g0-wiring-005.md](./r08-stm32-g0-wiring-005.md) | 模块接线 | stm32-g0 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STM32G0 模块接线速查表：帧缓冲双缓冲与撕裂（STM32G071RBT6 · R08-005） |
| [r08-stm32-g0-toolchain-001.md](./r08-stm32-g0-toolchain-001.md) | 工具链命令 | stm32-g0 | 音频接口与采集：音频采样率换算 | STM32G0 工具链命令速查表：音频采样率换算（Nucleo-G071RB · R08-001） |
| [r08-stm32-g0-toolchain-002.md](./r08-stm32-g0-toolchain-002.md) | 工具链命令 | stm32-g0 | 摄像头采集与接口：摄像头供电与去耦 | STM32G0 工具链命令速查表：摄像头供电与去耦（STM32G031K8T6 · R08-002） |
| [r08-stm32-g0-toolchain-003.md](./r08-stm32-g0-toolchain-003.md) | 工具链命令 | stm32-g0 | 显示接口与图形：显示电源上电时序 | STM32G0 工具链命令速查表：显示电源上电时序（STM32G030F6P6 · R08-003） |
| [r08-stm32-g0-toolchain-004.md](./r08-stm32-g0-toolchain-004.md) | 工具链命令 | stm32-g0 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32G0 工具链命令速查表：关键词唤醒 KWS（STM32G071RBT6 · R08-004） |
| [r08-stm32-g0-toolchain-005.md](./r08-stm32-g0-toolchain-005.md) | 工具链命令 | stm32-g0 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32G0 工具链命令速查表：SPI 屏 DMA 刷新（STM32G0B1RET6 · R08-005） |
| [r08-stm32-g0-toolchain-006.md](./r08-stm32-g0-toolchain-006.md) | 工具链命令 | stm32-g0 | 音频接口与采集：音频缓冲欠载处理 | STM32G0 工具链命令速查表：音频缓冲欠载处理（Nucleo-G071RB · R08-006） |
| [r08-stm32-g0-error-001.md](./r08-stm32-g0-error-001.md) | 错误码 | stm32-g0 | 显示接口与图形：窗口叠加与透明色 | STM32G0 错误码速查表：窗口叠加与透明色（STM32G031K8T6 · R08-001） |
| [r08-stm32-g0-error-002.md](./r08-stm32-g0-error-002.md) | 错误码 | stm32-g0 | 边缘 AI 推理与加速：内存带宽与推理 | STM32G0 错误码速查表：内存带宽与推理（STM32G030F6P6 · R08-002） |
| [r08-stm32-g0-error-003.md](./r08-stm32-g0-error-003.md) | 错误码 | stm32-g0 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32G0 错误码速查表：RGB565 颜色格式转换（STM32G071RBT6 · R08-003） |
| [r08-stm32-g0-error-004.md](./r08-stm32-g0-error-004.md) | 错误码 | stm32-g0 | 音频接口与采集：音频回环测试方法 | STM32G0 错误码速查表：音频回环测试方法（STM32G0B1RET6 · R08-004） |
| [r08-stm32-g0-error-005.md](./r08-stm32-g0-error-005.md) | 错误码 | stm32-g0 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32G0 错误码速查表：摄像头帧丢弃排查（Nucleo-G071RB · R08-005） |
| [r08-stm32-g0-api-001.md](./r08-stm32-g0-api-001.md) | API 对照 | stm32-g0 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32G0 API 对照速查表：OLED 对比度与偏压设置（STM32G030F6P6 · R08-001） |
| [r08-stm32-g0-api-002.md](./r08-stm32-g0-api-002.md) | API 对照 | stm32-g0 | 音频接口与采集：麦克风增益与高通滤波 | STM32G0 API 对照速查表：麦克风增益与高通滤波（STM32G071RBT6 · R08-002） |
| [r08-stm32-g0-api-003.md](./r08-stm32-g0-api-003.md) | API 对照 | stm32-g0 | 摄像头采集与接口：摄像头时钟干扰 | STM32G0 API 对照速查表：摄像头时钟干扰（STM32G0B1RET6 · R08-003） |
| [r08-stm32-g0-api-004.md](./r08-stm32-g0-api-004.md) | API 对照 | stm32-g0 | 显示接口与图形：图形显示管线 | STM32G0 API 对照速查表：图形显示管线（Nucleo-G071RB · R08-004） |
| [r08-stm32-g0-api-005.md](./r08-stm32-g0-api-005.md) | API 对照 | stm32-g0 | 边缘 AI 推理与加速：推理功耗与散热 | STM32G0 API 对照速查表：推理功耗与散热（STM32G031K8T6 · R08-005） |
| [r08-stm32-g0-porting-001.md](./r08-stm32-g0-porting-001.md) | 移植/验证 | stm32-g0 | 摄像头采集与接口：摄像头待机功耗 | STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——摄像头待机功耗（STM32H7 → STM32G0 · R08-001） |
| [r08-stm32-g0-porting-002.md](./r08-stm32-g0-porting-002.md) | 移植/验证 | stm32-g0 | 显示接口与图形：显示撕裂与刷新同步 | STM32G0 移植/验证速查表：从 STM32L0 迁到 STM32G0——显示撕裂与刷新同步（STM32L0 → STM32G0 · R08-002） |
| [r08-stm32-g0-porting-003.md](./r08-stm32-g0-porting-003.md) | 移植/验证 | stm32-g0 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32G0 移植/验证速查表：从 STM32F7 迁到 STM32G0——边缘模型存储与加载（STM32F7 → STM32G0 · R08-003） |
| [r08-stm32-g4-pinout-001.md](./r08-stm32-g4-pinout-001.md) | 引脚映射 | stm32-g4 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32G4 引脚映射速查表：SPI 屏片选与 DC 时序（STM32G431CBU6 · R08-001） |
| [r08-stm32-g4-pinout-002.md](./r08-stm32-g4-pinout-002.md) | 引脚映射 | stm32-g4 | 音频接口与采集：I2S 主从时钟与采样率 | STM32G4 引脚映射速查表：I2S 主从时钟与采样率（STM32G474RET6 · R08-002） |
| [r08-stm32-g4-pinout-003.md](./r08-stm32-g4-pinout-003.md) | 引脚映射 | stm32-g4 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32G4 引脚映射速查表：SPI/UART 摄像头模块时序（STM32G474QET6 · R08-003） |
| [r08-stm32-g4-pinout-004.md](./r08-stm32-g4-pinout-004.md) | 引脚映射 | stm32-g4 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32G4 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-G474RE · R08-004） |
| [r08-stm32-g4-pinout-005.md](./r08-stm32-g4-pinout-005.md) | 引脚映射 | stm32-g4 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32G4 引脚映射速查表：TinyML 模型量化 int8（STM32G431RBT6 · R08-005） |
| [r08-stm32-g4-pinout-006.md](./r08-stm32-g4-pinout-006.md) | 引脚映射 | stm32-g4 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32G4 引脚映射速查表：SPI 时钟频率与刷新率（STM32G431CBU6 · R08-006） |
| [r08-stm32-g4-pinout-007.md](./r08-stm32-g4-pinout-007.md) | 引脚映射 | stm32-g4 | 音频接口与采集：I2S 位深与帧格式 | STM32G4 引脚映射速查表：I2S 位深与帧格式（STM32G474RET6 · R08-007） |
| [r08-stm32-g4-pinout-008.md](./r08-stm32-g4-pinout-008.md) | 引脚映射 | stm32-g4 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STM32G4 引脚映射速查表：摄像头串口链路 通道与速率（STM32G474QET6 · R08-008） |
| [r08-stm32-g4-pinout-009.md](./r08-stm32-g4-pinout-009.md) | 引脚映射 | stm32-g4 | 显示接口与图形：SPI 屏初始化与通道核对 | STM32G4 引脚映射速查表：SPI 屏初始化与通道核对（Nucleo-G474RE · R08-009） |
| [r08-stm32-g4-pinout-010.md](./r08-stm32-g4-pinout-010.md) | 引脚映射 | stm32-g4 | 边缘 AI 推理与加速：模型算子与内存规划 | STM32G4 引脚映射速查表：模型算子与内存规划（STM32G431RBT6 · R08-010） |
| [r08-stm32-g4-periph-001.md](./r08-stm32-g4-periph-001.md) | 外设/寄存器 | stm32-g4 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32G4 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32G474RET6 · R08-001） |
| [r08-stm32-g4-periph-002.md](./r08-stm32-g4-periph-002.md) | 外设/寄存器 | stm32-g4 | 显示接口与图形：小屏显示输出配置 | STM32G4 外设/寄存器速查表：小屏显示输出配置（STM32G474QET6 · R08-002） |
| [r08-stm32-g4-periph-003.md](./r08-stm32-g4-periph-003.md) | 外设/寄存器 | stm32-g4 | 边缘 AI 推理与加速：推理时延测量 | STM32G4 外设/寄存器速查表：推理时延测量（Nucleo-G474RE · R08-003） |
| [r08-stm32-g4-periph-004.md](./r08-stm32-g4-periph-004.md) | 外设/寄存器 | stm32-g4 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32G4 外设/寄存器速查表：字库与位图存储布局（STM32G431RBT6 · R08-004） |
| [r08-stm32-g4-periph-005.md](./r08-stm32-g4-periph-005.md) | 外设/寄存器 | stm32-g4 | 音频接口与采集：数字麦克风 I2S 采集 | STM32G4 外设/寄存器速查表：数字麦克风 I2S 采集（STM32G431CBU6 · R08-005） |
| [r08-stm32-g4-periph-006.md](./r08-stm32-g4-periph-006.md) | 外设/寄存器 | stm32-g4 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32G4 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32G474RET6 · R08-006） |
| [r08-stm32-g4-periph-007.md](./r08-stm32-g4-periph-007.md) | 外设/寄存器 | stm32-g4 | 显示接口与图形：显示图层与窗口裁剪 | STM32G4 外设/寄存器速查表：显示图层与窗口裁剪（STM32G474QET6 · R08-007） |
| [r08-stm32-g4-periph-008.md](./r08-stm32-g4-periph-008.md) | 外设/寄存器 | stm32-g4 | 边缘 AI 推理与加速：摄像头推理流水线 | STM32G4 外设/寄存器速查表：摄像头推理流水线（Nucleo-G474RE · R08-008） |
| [r08-stm32-g4-periph-009.md](./r08-stm32-g4-periph-009.md) | 外设/寄存器 | stm32-g4 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STM32G4 外设/寄存器速查表：LVGL 缓冲与刷新区域（STM32G431RBT6 · R08-009） |
| [r08-stm32-g4-periph-010.md](./r08-stm32-g4-periph-010.md) | 外设/寄存器 | stm32-g4 | 音频接口与采集：I2S 与 I2S 接口差异 | STM32G4 外设/寄存器速查表：I2S 与 I2S 接口差异（STM32G431CBU6 · R08-010） |
| [r08-stm32-g4-wiring-001.md](./r08-stm32-g4-wiring-001.md) | 模块接线 | stm32-g4 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32G4 模块接线速查表：CPU/TinyML 推理（STM32G474QET6 · R08-001） |
| [r08-stm32-g4-wiring-002.md](./r08-stm32-g4-wiring-002.md) | 模块接线 | stm32-g4 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32G4 模块接线速查表：背光 PWM 调光频率（Nucleo-G474RE · R08-002） |
| [r08-stm32-g4-wiring-003.md](./r08-stm32-g4-wiring-003.md) | 模块接线 | stm32-g4 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32G4 模块接线速查表：ADC 麦克风采样与偏置（STM32G431RBT6 · R08-003） |
| [r08-stm32-g4-wiring-004.md](./r08-stm32-g4-wiring-004.md) | 模块接线 | stm32-g4 | 摄像头采集与接口：自动曝光与白平衡 | STM32G4 模块接线速查表：自动曝光与白平衡（STM32G431CBU6 · R08-004） |
| [r08-stm32-g4-wiring-005.md](./r08-stm32-g4-wiring-005.md) | 模块接线 | stm32-g4 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STM32G4 模块接线速查表：帧缓冲双缓冲与撕裂（STM32G474RET6 · R08-005） |
| [r08-stm32-g4-wiring-006.md](./r08-stm32-g4-wiring-006.md) | 模块接线 | stm32-g4 | 边缘 AI 推理与加速：模型转换与校准集 | STM32G4 模块接线速查表：模型转换与校准集（STM32G474QET6 · R08-006） |
| [r08-stm32-g4-toolchain-001.md](./r08-stm32-g4-toolchain-001.md) | 工具链命令 | stm32-g4 | 音频接口与采集：音频采样率换算 | STM32G4 工具链命令速查表：音频采样率换算（Nucleo-G474RE · R08-001） |
| [r08-stm32-g4-toolchain-002.md](./r08-stm32-g4-toolchain-002.md) | 工具链命令 | stm32-g4 | 摄像头采集与接口：摄像头供电与去耦 | STM32G4 工具链命令速查表：摄像头供电与去耦（STM32G431RBT6 · R08-002） |
| [r08-stm32-g4-toolchain-003.md](./r08-stm32-g4-toolchain-003.md) | 工具链命令 | stm32-g4 | 显示接口与图形：显示电源上电时序 | STM32G4 工具链命令速查表：显示电源上电时序（STM32G431CBU6 · R08-003） |
| [r08-stm32-g4-toolchain-004.md](./r08-stm32-g4-toolchain-004.md) | 工具链命令 | stm32-g4 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32G4 工具链命令速查表：关键词唤醒 KWS（STM32G474RET6 · R08-004） |
| [r08-stm32-g4-toolchain-005.md](./r08-stm32-g4-toolchain-005.md) | 工具链命令 | stm32-g4 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32G4 工具链命令速查表：SPI 屏 DMA 刷新（STM32G474QET6 · R08-005） |
| [r08-stm32-g4-toolchain-006.md](./r08-stm32-g4-toolchain-006.md) | 工具链命令 | stm32-g4 | 音频接口与采集：音频缓冲欠载处理 | STM32G4 工具链命令速查表：音频缓冲欠载处理（Nucleo-G474RE · R08-006） |
| [r08-stm32-g4-toolchain-007.md](./r08-stm32-g4-toolchain-007.md) | 工具链命令 | stm32-g4 | 摄像头采集与接口：排线长度与信号完整性 | STM32G4 工具链命令速查表：排线长度与信号完整性（STM32G431RBT6 · R08-007） |
| [r08-stm32-g4-error-001.md](./r08-stm32-g4-error-001.md) | 错误码 | stm32-g4 | 显示接口与图形：窗口叠加与透明色 | STM32G4 错误码速查表：窗口叠加与透明色（STM32G431RBT6 · R08-001） |
| [r08-stm32-g4-error-002.md](./r08-stm32-g4-error-002.md) | 错误码 | stm32-g4 | 边缘 AI 推理与加速：内存带宽与推理 | STM32G4 错误码速查表：内存带宽与推理（STM32G431CBU6 · R08-002） |
| [r08-stm32-g4-error-003.md](./r08-stm32-g4-error-003.md) | 错误码 | stm32-g4 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32G4 错误码速查表：RGB565 颜色格式转换（STM32G474RET6 · R08-003） |
| [r08-stm32-g4-error-004.md](./r08-stm32-g4-error-004.md) | 错误码 | stm32-g4 | 音频接口与采集：音频回环测试方法 | STM32G4 错误码速查表：音频回环测试方法（STM32G474QET6 · R08-004） |
| [r08-stm32-g4-error-005.md](./r08-stm32-g4-error-005.md) | 错误码 | stm32-g4 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32G4 错误码速查表：摄像头帧丢弃排查（Nucleo-G474RE · R08-005） |
| [r08-stm32-g4-error-006.md](./r08-stm32-g4-error-006.md) | 错误码 | stm32-g4 | 显示接口与图形：显示色彩格式与色深 | STM32G4 错误码速查表：显示色彩格式与色深（STM32G431RBT6 · R08-006） |
| [r08-stm32-g4-error-007.md](./r08-stm32-g4-error-007.md) | 错误码 | stm32-g4 | 边缘 AI 推理与加速：双缓冲采集推理 | STM32G4 错误码速查表：双缓冲采集推理（STM32G431CBU6 · R08-007） |
| [r08-stm32-g4-api-001.md](./r08-stm32-g4-api-001.md) | API 对照 | stm32-g4 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32G4 API 对照速查表：OLED 对比度与偏压设置（STM32G431CBU6 · R08-001） |
| [r08-stm32-g4-api-002.md](./r08-stm32-g4-api-002.md) | API 对照 | stm32-g4 | 音频接口与采集：麦克风增益与高通滤波 | STM32G4 API 对照速查表：麦克风增益与高通滤波（STM32G474RET6 · R08-002） |
| [r08-stm32-g4-api-003.md](./r08-stm32-g4-api-003.md) | API 对照 | stm32-g4 | 摄像头采集与接口：摄像头时钟干扰 | STM32G4 API 对照速查表：摄像头时钟干扰（STM32G474QET6 · R08-003） |
| [r08-stm32-g4-api-004.md](./r08-stm32-g4-api-004.md) | API 对照 | stm32-g4 | 显示接口与图形：图形显示管线 | STM32G4 API 对照速查表：图形显示管线（Nucleo-G474RE · R08-004） |
| [r08-stm32-g4-api-005.md](./r08-stm32-g4-api-005.md) | API 对照 | stm32-g4 | 边缘 AI 推理与加速：推理功耗与散热 | STM32G4 API 对照速查表：推理功耗与散热（STM32G431RBT6 · R08-005） |
| [r08-stm32-g4-api-006.md](./r08-stm32-g4-api-006.md) | API 对照 | stm32-g4 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | STM32G4 API 对照速查表：TFT 复位与上电时序（STM32G431CBU6 · R08-006） |
| [r08-stm32-g4-porting-001.md](./r08-stm32-g4-porting-001.md) | 移植/验证 | stm32-g4 | 摄像头采集与接口：摄像头待机功耗 | STM32G4 移植/验证速查表：从 STM32L0 迁到 STM32G4——摄像头待机功耗（STM32L0 → STM32G4 · R08-001） |
| [r08-stm32-g4-porting-002.md](./r08-stm32-g4-porting-002.md) | 移植/验证 | stm32-g4 | 显示接口与图形：显示撕裂与刷新同步 | STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——显示撕裂与刷新同步（STM32MP1 → STM32G4 · R08-002） |
| [r08-stm32-g4-porting-003.md](./r08-stm32-g4-porting-003.md) | 移植/验证 | stm32-g4 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32G4 移植/验证速查表：从 STM32WB 迁到 STM32G4——边缘模型存储与加载（STM32WB → STM32G4 · R08-003） |
| [r08-stm32-g4-porting-004.md](./r08-stm32-g4-porting-004.md) | 移植/验证 | stm32-g4 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——低功耗显示刷新策略（STM32MP1 → STM32G4 · R08-004） |
| [r08-stm32-h5-pinout-001.md](./r08-stm32-h5-pinout-001.md) | 引脚映射 | stm32-h5 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32H5 引脚映射速查表：SPI 屏片选与 DC 时序（STM32H563ZIT6 · R08-001） |
| [r08-stm32-h5-pinout-002.md](./r08-stm32-h5-pinout-002.md) | 引脚映射 | stm32-h5 | 音频接口与采集：I2S 主从时钟与采样率 | STM32H5 引脚映射速查表：I2S 主从时钟与采样率（STM32H503CBT6 · R08-002） |
| [r08-stm32-h5-pinout-003.md](./r08-stm32-h5-pinout-003.md) | 引脚映射 | stm32-h5 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32H5 引脚映射速查表：SPI/UART 摄像头模块时序（STM32H562RGT6 · R08-003） |
| [r08-stm32-h5-pinout-004.md](./r08-stm32-h5-pinout-004.md) | 引脚映射 | stm32-h5 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32H5 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-H563ZI · R08-004） |
| [r08-stm32-h5-pinout-005.md](./r08-stm32-h5-pinout-005.md) | 引脚映射 | stm32-h5 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32H5 引脚映射速查表：TinyML 模型量化 int8（STM32H533RET6 · R08-005） |
| [r08-stm32-h5-pinout-006.md](./r08-stm32-h5-pinout-006.md) | 引脚映射 | stm32-h5 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32H5 引脚映射速查表：SPI 时钟频率与刷新率（STM32H563ZIT6 · R08-006） |
| [r08-stm32-h5-pinout-007.md](./r08-stm32-h5-pinout-007.md) | 引脚映射 | stm32-h5 | 音频接口与采集：I2S 位深与帧格式 | STM32H5 引脚映射速查表：I2S 位深与帧格式（STM32H503CBT6 · R08-007） |
| [r08-stm32-h5-periph-001.md](./r08-stm32-h5-periph-001.md) | 外设/寄存器 | stm32-h5 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32H5 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32H503CBT6 · R08-001） |
| [r08-stm32-h5-periph-002.md](./r08-stm32-h5-periph-002.md) | 外设/寄存器 | stm32-h5 | 显示接口与图形：小屏显示输出配置 | STM32H5 外设/寄存器速查表：小屏显示输出配置（STM32H562RGT6 · R08-002） |
| [r08-stm32-h5-periph-003.md](./r08-stm32-h5-periph-003.md) | 外设/寄存器 | stm32-h5 | 边缘 AI 推理与加速：推理时延测量 | STM32H5 外设/寄存器速查表：推理时延测量（Nucleo-H563ZI · R08-003） |
| [r08-stm32-h5-periph-004.md](./r08-stm32-h5-periph-004.md) | 外设/寄存器 | stm32-h5 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32H5 外设/寄存器速查表：字库与位图存储布局（STM32H533RET6 · R08-004） |
| [r08-stm32-h5-periph-005.md](./r08-stm32-h5-periph-005.md) | 外设/寄存器 | stm32-h5 | 音频接口与采集：数字麦克风 I2S 采集 | STM32H5 外设/寄存器速查表：数字麦克风 I2S 采集（STM32H563ZIT6 · R08-005） |
| [r08-stm32-h5-periph-006.md](./r08-stm32-h5-periph-006.md) | 外设/寄存器 | stm32-h5 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32H5 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32H503CBT6 · R08-006） |
| [r08-stm32-h5-periph-007.md](./r08-stm32-h5-periph-007.md) | 外设/寄存器 | stm32-h5 | 显示接口与图形：显示图层与窗口裁剪 | STM32H5 外设/寄存器速查表：显示图层与窗口裁剪（STM32H562RGT6 · R08-007） |
| [r08-stm32-h5-wiring-001.md](./r08-stm32-h5-wiring-001.md) | 模块接线 | stm32-h5 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32H5 模块接线速查表：CPU/TinyML 推理（STM32H562RGT6 · R08-001） |
| [r08-stm32-h5-wiring-002.md](./r08-stm32-h5-wiring-002.md) | 模块接线 | stm32-h5 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32H5 模块接线速查表：背光 PWM 调光频率（Nucleo-H563ZI · R08-002） |
| [r08-stm32-h5-wiring-003.md](./r08-stm32-h5-wiring-003.md) | 模块接线 | stm32-h5 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32H5 模块接线速查表：ADC 麦克风采样与偏置（STM32H533RET6 · R08-003） |
| [r08-stm32-h5-wiring-004.md](./r08-stm32-h5-wiring-004.md) | 模块接线 | stm32-h5 | 摄像头采集与接口：自动曝光与白平衡 | STM32H5 模块接线速查表：自动曝光与白平衡（STM32H563ZIT6 · R08-004） |
| [r08-stm32-h5-toolchain-001.md](./r08-stm32-h5-toolchain-001.md) | 工具链命令 | stm32-h5 | 音频接口与采集：音频采样率换算 | STM32H5 工具链命令速查表：音频采样率换算（Nucleo-H563ZI · R08-001） |
| [r08-stm32-h5-toolchain-002.md](./r08-stm32-h5-toolchain-002.md) | 工具链命令 | stm32-h5 | 摄像头采集与接口：摄像头供电与去耦 | STM32H5 工具链命令速查表：摄像头供电与去耦（STM32H533RET6 · R08-002） |
| [r08-stm32-h5-toolchain-003.md](./r08-stm32-h5-toolchain-003.md) | 工具链命令 | stm32-h5 | 显示接口与图形：显示电源上电时序 | STM32H5 工具链命令速查表：显示电源上电时序（STM32H563ZIT6 · R08-003） |
| [r08-stm32-h5-toolchain-004.md](./r08-stm32-h5-toolchain-004.md) | 工具链命令 | stm32-h5 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32H5 工具链命令速查表：关键词唤醒 KWS（STM32H503CBT6 · R08-004） |
| [r08-stm32-h5-toolchain-005.md](./r08-stm32-h5-toolchain-005.md) | 工具链命令 | stm32-h5 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32H5 工具链命令速查表：SPI 屏 DMA 刷新（STM32H562RGT6 · R08-005） |
| [r08-stm32-h5-error-001.md](./r08-stm32-h5-error-001.md) | 错误码 | stm32-h5 | 显示接口与图形：窗口叠加与透明色 | STM32H5 错误码速查表：窗口叠加与透明色（STM32H533RET6 · R08-001） |
| [r08-stm32-h5-error-002.md](./r08-stm32-h5-error-002.md) | 错误码 | stm32-h5 | 边缘 AI 推理与加速：内存带宽与推理 | STM32H5 错误码速查表：内存带宽与推理（STM32H563ZIT6 · R08-002） |
| [r08-stm32-h5-error-003.md](./r08-stm32-h5-error-003.md) | 错误码 | stm32-h5 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32H5 错误码速查表：RGB565 颜色格式转换（STM32H503CBT6 · R08-003） |
| [r08-stm32-h5-error-004.md](./r08-stm32-h5-error-004.md) | 错误码 | stm32-h5 | 音频接口与采集：音频回环测试方法 | STM32H5 错误码速查表：音频回环测试方法（STM32H562RGT6 · R08-004） |
| [r08-stm32-h5-api-001.md](./r08-stm32-h5-api-001.md) | API 对照 | stm32-h5 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32H5 API 对照速查表：OLED 对比度与偏压设置（STM32H563ZIT6 · R08-001） |
| [r08-stm32-h5-api-002.md](./r08-stm32-h5-api-002.md) | API 对照 | stm32-h5 | 音频接口与采集：麦克风增益与高通滤波 | STM32H5 API 对照速查表：麦克风增益与高通滤波（STM32H503CBT6 · R08-002） |
| [r08-stm32-h5-api-003.md](./r08-stm32-h5-api-003.md) | API 对照 | stm32-h5 | 摄像头采集与接口：摄像头时钟干扰 | STM32H5 API 对照速查表：摄像头时钟干扰（STM32H562RGT6 · R08-003） |
| [r08-stm32-h5-api-004.md](./r08-stm32-h5-api-004.md) | API 对照 | stm32-h5 | 显示接口与图形：图形显示管线 | STM32H5 API 对照速查表：图形显示管线（Nucleo-H563ZI · R08-004） |
| [r08-stm32-h5-api-005.md](./r08-stm32-h5-api-005.md) | API 对照 | stm32-h5 | 边缘 AI 推理与加速：推理功耗与散热 | STM32H5 API 对照速查表：推理功耗与散热（STM32H533RET6 · R08-005） |
| [r08-stm32-h5-porting-001.md](./r08-stm32-h5-porting-001.md) | 移植/验证 | stm32-h5 | 摄像头采集与接口：摄像头待机功耗 | STM32H5 移植/验证速查表：从 STM32L1 迁到 STM32H5——摄像头待机功耗（STM32L1 → STM32H5 · R08-001） |
| [r08-stm32-h5-porting-002.md](./r08-stm32-h5-porting-002.md) | 移植/验证 | stm32-h5 | 显示接口与图形：显示撕裂与刷新同步 | STM32H5 移植/验证速查表：从 STM32F3 迁到 STM32H5——显示撕裂与刷新同步（STM32F3 → STM32H5 · R08-002） |
| [r08-stm32-h5-porting-003.md](./r08-stm32-h5-porting-003.md) | 移植/验证 | stm32-h5 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32H5 移植/验证速查表：从 STM32F0 迁到 STM32H5——边缘模型存储与加载（STM32F0 → STM32H5 · R08-003） |
| [r08-stm32-h7-pinout-001.md](./r08-stm32-h7-pinout-001.md) | 引脚映射 | stm32-h7 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32H7 引脚映射速查表：SPI 屏片选与 DC 时序（STM32H743ZIT6 · R08-001） |
| [r08-stm32-h7-pinout-002.md](./r08-stm32-h7-pinout-002.md) | 引脚映射 | stm32-h7 | 音频接口与采集：I2S 主从时钟与采样率 | STM32H7 引脚映射速查表：I2S 主从时钟与采样率（STM32H750VBT6 · R08-002） |
| [r08-stm32-h7-pinout-003.md](./r08-stm32-h7-pinout-003.md) | 引脚映射 | stm32-h7 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32H7 引脚映射速查表：SPI/UART 摄像头模块时序（STM32H723ZGT6 · R08-003） |
| [r08-stm32-h7-pinout-004.md](./r08-stm32-h7-pinout-004.md) | 引脚映射 | stm32-h7 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32H7 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-H743ZI2 · R08-004） |
| [r08-stm32-h7-pinout-005.md](./r08-stm32-h7-pinout-005.md) | 引脚映射 | stm32-h7 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32H7 引脚映射速查表：TinyML 模型量化 int8（STM32H745ZIT6（双核） · R08-005） |
| [r08-stm32-h7-pinout-006.md](./r08-stm32-h7-pinout-006.md) | 引脚映射 | stm32-h7 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32H7 引脚映射速查表：SPI 时钟频率与刷新率（STM32H743ZIT6 · R08-006） |
| [r08-stm32-h7-pinout-007.md](./r08-stm32-h7-pinout-007.md) | 引脚映射 | stm32-h7 | 音频接口与采集：I2S 位深与帧格式 | STM32H7 引脚映射速查表：I2S 位深与帧格式（STM32H750VBT6 · R08-007） |
| [r08-stm32-h7-pinout-008.md](./r08-stm32-h7-pinout-008.md) | 引脚映射 | stm32-h7 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STM32H7 引脚映射速查表：摄像头串口链路 通道与速率（STM32H723ZGT6 · R08-008） |
| [r08-stm32-h7-pinout-009.md](./r08-stm32-h7-pinout-009.md) | 引脚映射 | stm32-h7 | 显示接口与图形：SPI 屏初始化与通道核对 | STM32H7 引脚映射速查表：SPI 屏初始化与通道核对（Nucleo-H743ZI2 · R08-009） |
| [r08-stm32-h7-pinout-010.md](./r08-stm32-h7-pinout-010.md) | 引脚映射 | stm32-h7 | 边缘 AI 推理与加速：模型算子与内存规划 | STM32H7 引脚映射速查表：模型算子与内存规划（STM32H745ZIT6（双核） · R08-010） |
| [r08-stm32-h7-pinout-011.md](./r08-stm32-h7-pinout-011.md) | 引脚映射 | stm32-h7 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | STM32H7 引脚映射速查表：I2C OLED 地址与页刷新（STM32H743ZIT6 · R08-011） |
| [r08-stm32-h7-periph-001.md](./r08-stm32-h7-periph-001.md) | 外设/寄存器 | stm32-h7 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32H7 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32H750VBT6 · R08-001） |
| [r08-stm32-h7-periph-002.md](./r08-stm32-h7-periph-002.md) | 外设/寄存器 | stm32-h7 | 显示接口与图形：小屏显示输出配置 | STM32H7 外设/寄存器速查表：小屏显示输出配置（STM32H723ZGT6 · R08-002） |
| [r08-stm32-h7-periph-003.md](./r08-stm32-h7-periph-003.md) | 外设/寄存器 | stm32-h7 | 边缘 AI 推理与加速：推理时延测量 | STM32H7 外设/寄存器速查表：推理时延测量（Nucleo-H743ZI2 · R08-003） |
| [r08-stm32-h7-periph-004.md](./r08-stm32-h7-periph-004.md) | 外设/寄存器 | stm32-h7 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32H7 外设/寄存器速查表：字库与位图存储布局（STM32H745ZIT6（双核） · R08-004） |
| [r08-stm32-h7-periph-005.md](./r08-stm32-h7-periph-005.md) | 外设/寄存器 | stm32-h7 | 音频接口与采集：数字麦克风 I2S 采集 | STM32H7 外设/寄存器速查表：数字麦克风 I2S 采集（STM32H743ZIT6 · R08-005） |
| [r08-stm32-h7-periph-006.md](./r08-stm32-h7-periph-006.md) | 外设/寄存器 | stm32-h7 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32H7 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32H750VBT6 · R08-006） |
| [r08-stm32-h7-periph-007.md](./r08-stm32-h7-periph-007.md) | 外设/寄存器 | stm32-h7 | 显示接口与图形：显示图层与窗口裁剪 | STM32H7 外设/寄存器速查表：显示图层与窗口裁剪（STM32H723ZGT6 · R08-007） |
| [r08-stm32-h7-periph-008.md](./r08-stm32-h7-periph-008.md) | 外设/寄存器 | stm32-h7 | 边缘 AI 推理与加速：摄像头推理流水线 | STM32H7 外设/寄存器速查表：摄像头推理流水线（Nucleo-H743ZI2 · R08-008） |
| [r08-stm32-h7-periph-009.md](./r08-stm32-h7-periph-009.md) | 外设/寄存器 | stm32-h7 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STM32H7 外设/寄存器速查表：LVGL 缓冲与刷新区域（STM32H745ZIT6（双核） · R08-009） |
| [r08-stm32-h7-periph-010.md](./r08-stm32-h7-periph-010.md) | 外设/寄存器 | stm32-h7 | 音频接口与采集：SAI 与 I2S 接口差异 | STM32H7 外设/寄存器速查表：SAI 与 I2S 接口差异（STM32H743ZIT6 · R08-010） |
| [r08-stm32-h7-periph-011.md](./r08-stm32-h7-periph-011.md) | 外设/寄存器 | stm32-h7 | 摄像头采集与接口：JPEG 帧获取与解码 | STM32H7 外设/寄存器速查表：JPEG 帧获取与解码（STM32H750VBT6 · R08-011） |
| [r08-stm32-h7-wiring-001.md](./r08-stm32-h7-wiring-001.md) | 模块接线 | stm32-h7 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32H7 模块接线速查表：CPU/TinyML 推理（STM32H723ZGT6 · R08-001） |
| [r08-stm32-h7-wiring-002.md](./r08-stm32-h7-wiring-002.md) | 模块接线 | stm32-h7 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32H7 模块接线速查表：背光 PWM 调光频率（Nucleo-H743ZI2 · R08-002） |
| [r08-stm32-h7-wiring-003.md](./r08-stm32-h7-wiring-003.md) | 模块接线 | stm32-h7 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32H7 模块接线速查表：ADC 麦克风采样与偏置（STM32H745ZIT6（双核） · R08-003） |
| [r08-stm32-h7-wiring-004.md](./r08-stm32-h7-wiring-004.md) | 模块接线 | stm32-h7 | 摄像头采集与接口：自动曝光与白平衡 | STM32H7 模块接线速查表：自动曝光与白平衡（STM32H743ZIT6 · R08-004） |
| [r08-stm32-h7-wiring-005.md](./r08-stm32-h7-wiring-005.md) | 模块接线 | stm32-h7 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STM32H7 模块接线速查表：帧缓冲双缓冲与撕裂（STM32H750VBT6 · R08-005） |
| [r08-stm32-h7-wiring-006.md](./r08-stm32-h7-wiring-006.md) | 模块接线 | stm32-h7 | 边缘 AI 推理与加速：模型转换与校准集 | STM32H7 模块接线速查表：模型转换与校准集（STM32H723ZGT6 · R08-006） |
| [r08-stm32-h7-toolchain-001.md](./r08-stm32-h7-toolchain-001.md) | 工具链命令 | stm32-h7 | 音频接口与采集：音频采样率换算 | STM32H7 工具链命令速查表：音频采样率换算（Nucleo-H743ZI2 · R08-001） |
| [r08-stm32-h7-toolchain-002.md](./r08-stm32-h7-toolchain-002.md) | 工具链命令 | stm32-h7 | 摄像头采集与接口：摄像头供电与去耦 | STM32H7 工具链命令速查表：摄像头供电与去耦（STM32H745ZIT6（双核） · R08-002） |
| [r08-stm32-h7-toolchain-003.md](./r08-stm32-h7-toolchain-003.md) | 工具链命令 | stm32-h7 | 显示接口与图形：显示电源上电时序 | STM32H7 工具链命令速查表：显示电源上电时序（STM32H743ZIT6 · R08-003） |
| [r08-stm32-h7-toolchain-004.md](./r08-stm32-h7-toolchain-004.md) | 工具链命令 | stm32-h7 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32H7 工具链命令速查表：关键词唤醒 KWS（STM32H750VBT6 · R08-004） |
| [r08-stm32-h7-toolchain-005.md](./r08-stm32-h7-toolchain-005.md) | 工具链命令 | stm32-h7 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32H7 工具链命令速查表：SPI 屏 DMA 刷新（STM32H723ZGT6 · R08-005） |
| [r08-stm32-h7-toolchain-006.md](./r08-stm32-h7-toolchain-006.md) | 工具链命令 | stm32-h7 | 音频接口与采集：音频缓冲欠载处理 | STM32H7 工具链命令速查表：音频缓冲欠载处理（Nucleo-H743ZI2 · R08-006） |
| [r08-stm32-h7-toolchain-007.md](./r08-stm32-h7-toolchain-007.md) | 工具链命令 | stm32-h7 | 摄像头采集与接口：排线长度与信号完整性 | STM32H7 工具链命令速查表：排线长度与信号完整性（STM32H745ZIT6（双核） · R08-007） |
| [r08-stm32-h7-toolchain-008.md](./r08-stm32-h7-toolchain-008.md) | 工具链命令 | stm32-h7 | 显示接口与图形：屏初始化命令序列 | STM32H7 工具链命令速查表：屏初始化命令序列（STM32H743ZIT6 · R08-008） |
| [r08-stm32-h7-error-001.md](./r08-stm32-h7-error-001.md) | 错误码 | stm32-h7 | 显示接口与图形：窗口叠加与透明色 | STM32H7 错误码速查表：窗口叠加与透明色（STM32H745ZIT6（双核） · R08-001） |
| [r08-stm32-h7-error-002.md](./r08-stm32-h7-error-002.md) | 错误码 | stm32-h7 | 边缘 AI 推理与加速：内存带宽与推理 | STM32H7 错误码速查表：内存带宽与推理（STM32H743ZIT6 · R08-002） |
| [r08-stm32-h7-error-003.md](./r08-stm32-h7-error-003.md) | 错误码 | stm32-h7 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32H7 错误码速查表：RGB565 颜色格式转换（STM32H750VBT6 · R08-003） |
| [r08-stm32-h7-error-004.md](./r08-stm32-h7-error-004.md) | 错误码 | stm32-h7 | 音频接口与采集：音频回环测试方法 | STM32H7 错误码速查表：音频回环测试方法（STM32H723ZGT6 · R08-004） |
| [r08-stm32-h7-error-005.md](./r08-stm32-h7-error-005.md) | 错误码 | stm32-h7 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32H7 错误码速查表：摄像头帧丢弃排查（Nucleo-H743ZI2 · R08-005） |
| [r08-stm32-h7-error-006.md](./r08-stm32-h7-error-006.md) | 错误码 | stm32-h7 | 显示接口与图形：显示色彩格式与色深 | STM32H7 错误码速查表：显示色彩格式与色深（STM32H745ZIT6（双核） · R08-006） |
| [r08-stm32-h7-error-007.md](./r08-stm32-h7-error-007.md) | 错误码 | stm32-h7 | 边缘 AI 推理与加速：双缓冲采集推理 | STM32H7 错误码速查表：双缓冲采集推理（STM32H743ZIT6 · R08-007） |
| [r08-stm32-h7-api-001.md](./r08-stm32-h7-api-001.md) | API 对照 | stm32-h7 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32H7 API 对照速查表：OLED 对比度与偏压设置（STM32H743ZIT6 · R08-001） |
| [r08-stm32-h7-api-002.md](./r08-stm32-h7-api-002.md) | API 对照 | stm32-h7 | 音频接口与采集：麦克风增益与高通滤波 | STM32H7 API 对照速查表：麦克风增益与高通滤波（STM32H750VBT6 · R08-002） |
| [r08-stm32-h7-api-003.md](./r08-stm32-h7-api-003.md) | API 对照 | stm32-h7 | 摄像头采集与接口：摄像头时钟干扰 | STM32H7 API 对照速查表：摄像头时钟干扰（STM32H723ZGT6 · R08-003） |
| [r08-stm32-h7-api-004.md](./r08-stm32-h7-api-004.md) | API 对照 | stm32-h7 | 显示接口与图形：图形显示管线 | STM32H7 API 对照速查表：图形显示管线（Nucleo-H743ZI2 · R08-004） |
| [r08-stm32-h7-api-005.md](./r08-stm32-h7-api-005.md) | API 对照 | stm32-h7 | 边缘 AI 推理与加速：推理功耗与散热 | STM32H7 API 对照速查表：推理功耗与散热（STM32H745ZIT6（双核） · R08-005） |
| [r08-stm32-h7-api-006.md](./r08-stm32-h7-api-006.md) | API 对照 | stm32-h7 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | STM32H7 API 对照速查表：TFT 复位与上电时序（STM32H743ZIT6 · R08-006） |
| [r08-stm32-h7-api-007.md](./r08-stm32-h7-api-007.md) | API 对照 | stm32-h7 | 音频接口与采集：麦克风偏置与隔直电容 | STM32H7 API 对照速查表：麦克风偏置与隔直电容（STM32H750VBT6 · R08-007） |
| [r08-stm32-h7-porting-001.md](./r08-stm32-h7-porting-001.md) | 移植/验证 | stm32-h7 | 摄像头采集与接口：摄像头待机功耗 | STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——摄像头待机功耗（STM32H5 → STM32H7 · R08-001） |
| [r08-stm32-h7-porting-002.md](./r08-stm32-h7-porting-002.md) | 移植/验证 | stm32-h7 | 显示接口与图形：显示撕裂与刷新同步 | STM32H7 移植/验证速查表：从 STM32L1 迁到 STM32H7——显示撕裂与刷新同步（STM32L1 → STM32H7 · R08-002） |
| [r08-stm32-h7-porting-003.md](./r08-stm32-h7-porting-003.md) | 移植/验证 | stm32-h7 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32H7 移植/验证速查表：从 STM32F2 迁到 STM32H7——边缘模型存储与加载（STM32F2 → STM32H7 · R08-003） |
| [r08-stm32-h7-porting-004.md](./r08-stm32-h7-porting-004.md) | 移植/验证 | stm32-h7 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STM32H7 移植/验证速查表：从 STM32F3 迁到 STM32H7——低功耗显示刷新策略（STM32F3 → STM32H7 · R08-004） |
| [r08-stm32-h7-porting-005.md](./r08-stm32-h7-porting-005.md) | 移植/验证 | stm32-h7 | 音频接口与采集：音频 THD 测量 | STM32H7 移植/验证速查表：从 STM32U0 迁到 STM32H7——音频 THD 测量（STM32U0 → STM32H7 · R08-005） |
| [r08-stm32-l0-pinout-001.md](./r08-stm32-l0-pinout-001.md) | 引脚映射 | stm32-l0 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32L0 引脚映射速查表：SPI 屏片选与 DC 时序（STM32L053R8T6 · R08-001） |
| [r08-stm32-l0-pinout-002.md](./r08-stm32-l0-pinout-002.md) | 引脚映射 | stm32-l0 | 音频接口与采集：I2S 主从时钟与采样率 | STM32L0 引脚映射速查表：I2S 主从时钟与采样率（STM32L073RZT6 · R08-002） |
| [r08-stm32-l0-pinout-003.md](./r08-stm32-l0-pinout-003.md) | 引脚映射 | stm32-l0 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32L0 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L010F4P6 · R08-003） |
| [r08-stm32-l0-pinout-004.md](./r08-stm32-l0-pinout-004.md) | 引脚映射 | stm32-l0 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32L0 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-L053R8 · R08-004） |
| [r08-stm32-l0-pinout-005.md](./r08-stm32-l0-pinout-005.md) | 引脚映射 | stm32-l0 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32L0 引脚映射速查表：TinyML 模型量化 int8（STM32L031K6T6 · R08-005） |
| [r08-stm32-l0-pinout-006.md](./r08-stm32-l0-pinout-006.md) | 引脚映射 | stm32-l0 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32L0 引脚映射速查表：SPI 时钟频率与刷新率（STM32L053R8T6 · R08-006） |
| [r08-stm32-l0-periph-001.md](./r08-stm32-l0-periph-001.md) | 外设/寄存器 | stm32-l0 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32L0 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32L073RZT6 · R08-001） |
| [r08-stm32-l0-periph-002.md](./r08-stm32-l0-periph-002.md) | 外设/寄存器 | stm32-l0 | 显示接口与图形：小屏显示输出配置 | STM32L0 外设/寄存器速查表：小屏显示输出配置（STM32L010F4P6 · R08-002） |
| [r08-stm32-l0-periph-003.md](./r08-stm32-l0-periph-003.md) | 外设/寄存器 | stm32-l0 | 边缘 AI 推理与加速：推理时延测量 | STM32L0 外设/寄存器速查表：推理时延测量（Nucleo-L053R8 · R08-003） |
| [r08-stm32-l0-periph-004.md](./r08-stm32-l0-periph-004.md) | 外设/寄存器 | stm32-l0 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32L0 外设/寄存器速查表：字库与位图存储布局（STM32L031K6T6 · R08-004） |
| [r08-stm32-l0-periph-005.md](./r08-stm32-l0-periph-005.md) | 外设/寄存器 | stm32-l0 | 音频接口与采集：数字麦克风 I2S 采集 | STM32L0 外设/寄存器速查表：数字麦克风 I2S 采集（STM32L053R8T6 · R08-005） |
| [r08-stm32-l0-periph-006.md](./r08-stm32-l0-periph-006.md) | 外设/寄存器 | stm32-l0 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32L0 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32L073RZT6 · R08-006） |
| [r08-stm32-l0-wiring-001.md](./r08-stm32-l0-wiring-001.md) | 模块接线 | stm32-l0 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32L0 模块接线速查表：CPU/TinyML 推理（STM32L010F4P6 · R08-001） |
| [r08-stm32-l0-wiring-002.md](./r08-stm32-l0-wiring-002.md) | 模块接线 | stm32-l0 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32L0 模块接线速查表：背光 PWM 调光频率（Nucleo-L053R8 · R08-002） |
| [r08-stm32-l0-wiring-003.md](./r08-stm32-l0-wiring-003.md) | 模块接线 | stm32-l0 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32L0 模块接线速查表：ADC 麦克风采样与偏置（STM32L031K6T6 · R08-003） |
| [r08-stm32-l0-toolchain-001.md](./r08-stm32-l0-toolchain-001.md) | 工具链命令 | stm32-l0 | 音频接口与采集：音频采样率换算 | STM32L0 工具链命令速查表：音频采样率换算（Nucleo-L053R8 · R08-001） |
| [r08-stm32-l0-toolchain-002.md](./r08-stm32-l0-toolchain-002.md) | 工具链命令 | stm32-l0 | 摄像头采集与接口：摄像头供电与去耦 | STM32L0 工具链命令速查表：摄像头供电与去耦（STM32L031K6T6 · R08-002） |
| [r08-stm32-l0-toolchain-003.md](./r08-stm32-l0-toolchain-003.md) | 工具链命令 | stm32-l0 | 显示接口与图形：显示电源上电时序 | STM32L0 工具链命令速查表：显示电源上电时序（STM32L053R8T6 · R08-003） |
| [r08-stm32-l0-toolchain-004.md](./r08-stm32-l0-toolchain-004.md) | 工具链命令 | stm32-l0 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32L0 工具链命令速查表：关键词唤醒 KWS（STM32L073RZT6 · R08-004） |
| [r08-stm32-l0-error-001.md](./r08-stm32-l0-error-001.md) | 错误码 | stm32-l0 | 显示接口与图形：窗口叠加与透明色 | STM32L0 错误码速查表：窗口叠加与透明色（STM32L031K6T6 · R08-001） |
| [r08-stm32-l0-error-002.md](./r08-stm32-l0-error-002.md) | 错误码 | stm32-l0 | 边缘 AI 推理与加速：内存带宽与推理 | STM32L0 错误码速查表：内存带宽与推理（STM32L053R8T6 · R08-002） |
| [r08-stm32-l0-error-003.md](./r08-stm32-l0-error-003.md) | 错误码 | stm32-l0 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32L0 错误码速查表：RGB565 颜色格式转换（STM32L073RZT6 · R08-003） |
| [r08-stm32-l0-error-004.md](./r08-stm32-l0-error-004.md) | 错误码 | stm32-l0 | 音频接口与采集：音频回环测试方法 | STM32L0 错误码速查表：音频回环测试方法（STM32L010F4P6 · R08-004） |
| [r08-stm32-l0-api-001.md](./r08-stm32-l0-api-001.md) | API 对照 | stm32-l0 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32L0 API 对照速查表：OLED 对比度与偏压设置（STM32L053R8T6 · R08-001） |
| [r08-stm32-l0-api-002.md](./r08-stm32-l0-api-002.md) | API 对照 | stm32-l0 | 音频接口与采集：麦克风增益与高通滤波 | STM32L0 API 对照速查表：麦克风增益与高通滤波（STM32L073RZT6 · R08-002） |
| [r08-stm32-l0-api-003.md](./r08-stm32-l0-api-003.md) | API 对照 | stm32-l0 | 摄像头采集与接口：摄像头时钟干扰 | STM32L0 API 对照速查表：摄像头时钟干扰（STM32L010F4P6 · R08-003） |
| [r08-stm32-l0-api-004.md](./r08-stm32-l0-api-004.md) | API 对照 | stm32-l0 | 显示接口与图形：图形显示管线 | STM32L0 API 对照速查表：图形显示管线（Nucleo-L053R8 · R08-004） |
| [r08-stm32-l0-porting-001.md](./r08-stm32-l0-porting-001.md) | 移植/验证 | stm32-l0 | 摄像头采集与接口：摄像头待机功耗 | STM32L0 移植/验证速查表：从 STM32H7 迁到 STM32L0——摄像头待机功耗（STM32H7 → STM32L0 · R08-001） |
| [r08-stm32-l0-porting-002.md](./r08-stm32-l0-porting-002.md) | 移植/验证 | stm32-l0 | 显示接口与图形：显示撕裂与刷新同步 | STM32L0 移植/验证速查表：从 STM32F1 迁到 STM32L0——显示撕裂与刷新同步（STM32F1 → STM32L0 · R08-002） |
| [r08-stm32-l0-porting-003.md](./r08-stm32-l0-porting-003.md) | 移植/验证 | stm32-l0 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32L0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32L0——边缘模型存储与加载（STM32L4/L4+ → STM32L0 · R08-003） |
| [r08-stm32-l1-pinout-001.md](./r08-stm32-l1-pinout-001.md) | 引脚映射 | stm32-l1 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32L1 引脚映射速查表：SPI 屏片选与 DC 时序（STM32L151C8T6 · R08-001） |
| [r08-stm32-l1-pinout-002.md](./r08-stm32-l1-pinout-002.md) | 引脚映射 | stm32-l1 | 音频接口与采集：I2S 主从时钟与采样率 | STM32L1 引脚映射速查表：I2S 主从时钟与采样率（STM32L152RBT6 · R08-002） |
| [r08-stm32-l1-pinout-003.md](./r08-stm32-l1-pinout-003.md) | 引脚映射 | stm32-l1 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32L1 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L152RET6 · R08-003） |
| [r08-stm32-l1-pinout-004.md](./r08-stm32-l1-pinout-004.md) | 引脚映射 | stm32-l1 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32L1 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-L152RE · R08-004） |
| [r08-stm32-l1-pinout-005.md](./r08-stm32-l1-pinout-005.md) | 引脚映射 | stm32-l1 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32L1 引脚映射速查表：TinyML 模型量化 int8（STM32L151RCT6 · R08-005） |
| [r08-stm32-l1-pinout-006.md](./r08-stm32-l1-pinout-006.md) | 引脚映射 | stm32-l1 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32L1 引脚映射速查表：SPI 时钟频率与刷新率（STM32L151C8T6 · R08-006） |
| [r08-stm32-l1-pinout-007.md](./r08-stm32-l1-pinout-007.md) | 引脚映射 | stm32-l1 | 音频接口与采集：I2S 位深与帧格式 | STM32L1 引脚映射速查表：I2S 位深与帧格式（STM32L152RBT6 · R08-007） |
| [r08-stm32-l1-periph-001.md](./r08-stm32-l1-periph-001.md) | 外设/寄存器 | stm32-l1 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32L1 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32L152RBT6 · R08-001） |
| [r08-stm32-l1-periph-002.md](./r08-stm32-l1-periph-002.md) | 外设/寄存器 | stm32-l1 | 显示接口与图形：小屏显示输出配置 | STM32L1 外设/寄存器速查表：小屏显示输出配置（STM32L152RET6 · R08-002） |
| [r08-stm32-l1-periph-003.md](./r08-stm32-l1-periph-003.md) | 外设/寄存器 | stm32-l1 | 边缘 AI 推理与加速：推理时延测量 | STM32L1 外设/寄存器速查表：推理时延测量（Nucleo-L152RE · R08-003） |
| [r08-stm32-l1-periph-004.md](./r08-stm32-l1-periph-004.md) | 外设/寄存器 | stm32-l1 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32L1 外设/寄存器速查表：字库与位图存储布局（STM32L151RCT6 · R08-004） |
| [r08-stm32-l1-periph-005.md](./r08-stm32-l1-periph-005.md) | 外设/寄存器 | stm32-l1 | 音频接口与采集：数字麦克风 I2S 采集 | STM32L1 外设/寄存器速查表：数字麦克风 I2S 采集（STM32L151C8T6 · R08-005） |
| [r08-stm32-l1-periph-006.md](./r08-stm32-l1-periph-006.md) | 外设/寄存器 | stm32-l1 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32L1 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32L152RBT6 · R08-006） |
| [r08-stm32-l1-periph-007.md](./r08-stm32-l1-periph-007.md) | 外设/寄存器 | stm32-l1 | 显示接口与图形：显示图层与窗口裁剪 | STM32L1 外设/寄存器速查表：显示图层与窗口裁剪（STM32L152RET6 · R08-007） |
| [r08-stm32-l1-wiring-001.md](./r08-stm32-l1-wiring-001.md) | 模块接线 | stm32-l1 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32L1 模块接线速查表：CPU/TinyML 推理（STM32L152RET6 · R08-001） |
| [r08-stm32-l1-wiring-002.md](./r08-stm32-l1-wiring-002.md) | 模块接线 | stm32-l1 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32L1 模块接线速查表：背光 PWM 调光频率（Nucleo-L152RE · R08-002） |
| [r08-stm32-l1-wiring-003.md](./r08-stm32-l1-wiring-003.md) | 模块接线 | stm32-l1 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32L1 模块接线速查表：ADC 麦克风采样与偏置（STM32L151RCT6 · R08-003） |
| [r08-stm32-l1-wiring-004.md](./r08-stm32-l1-wiring-004.md) | 模块接线 | stm32-l1 | 摄像头采集与接口：自动曝光与白平衡 | STM32L1 模块接线速查表：自动曝光与白平衡（STM32L151C8T6 · R08-004） |
| [r08-stm32-l1-toolchain-001.md](./r08-stm32-l1-toolchain-001.md) | 工具链命令 | stm32-l1 | 音频接口与采集：音频采样率换算 | STM32L1 工具链命令速查表：音频采样率换算（Nucleo-L152RE · R08-001） |
| [r08-stm32-l1-toolchain-002.md](./r08-stm32-l1-toolchain-002.md) | 工具链命令 | stm32-l1 | 摄像头采集与接口：摄像头供电与去耦 | STM32L1 工具链命令速查表：摄像头供电与去耦（STM32L151RCT6 · R08-002） |
| [r08-stm32-l1-toolchain-003.md](./r08-stm32-l1-toolchain-003.md) | 工具链命令 | stm32-l1 | 显示接口与图形：显示电源上电时序 | STM32L1 工具链命令速查表：显示电源上电时序（STM32L151C8T6 · R08-003） |
| [r08-stm32-l1-toolchain-004.md](./r08-stm32-l1-toolchain-004.md) | 工具链命令 | stm32-l1 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32L1 工具链命令速查表：关键词唤醒 KWS（STM32L152RBT6 · R08-004） |
| [r08-stm32-l1-toolchain-005.md](./r08-stm32-l1-toolchain-005.md) | 工具链命令 | stm32-l1 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32L1 工具链命令速查表：SPI 屏 DMA 刷新（STM32L152RET6 · R08-005） |
| [r08-stm32-l1-error-001.md](./r08-stm32-l1-error-001.md) | 错误码 | stm32-l1 | 显示接口与图形：窗口叠加与透明色 | STM32L1 错误码速查表：窗口叠加与透明色（STM32L151RCT6 · R08-001） |
| [r08-stm32-l1-error-002.md](./r08-stm32-l1-error-002.md) | 错误码 | stm32-l1 | 边缘 AI 推理与加速：内存带宽与推理 | STM32L1 错误码速查表：内存带宽与推理（STM32L151C8T6 · R08-002） |
| [r08-stm32-l1-error-003.md](./r08-stm32-l1-error-003.md) | 错误码 | stm32-l1 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32L1 错误码速查表：RGB565 颜色格式转换（STM32L152RBT6 · R08-003） |
| [r08-stm32-l1-error-004.md](./r08-stm32-l1-error-004.md) | 错误码 | stm32-l1 | 音频接口与采集：音频回环测试方法 | STM32L1 错误码速查表：音频回环测试方法（STM32L152RET6 · R08-004） |
| [r08-stm32-l1-error-005.md](./r08-stm32-l1-error-005.md) | 错误码 | stm32-l1 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32L1 错误码速查表：摄像头帧丢弃排查（Nucleo-L152RE · R08-005） |
| [r08-stm32-l1-api-001.md](./r08-stm32-l1-api-001.md) | API 对照 | stm32-l1 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32L1 API 对照速查表：OLED 对比度与偏压设置（STM32L151C8T6 · R08-001） |
| [r08-stm32-l1-api-002.md](./r08-stm32-l1-api-002.md) | API 对照 | stm32-l1 | 音频接口与采集：麦克风增益与高通滤波 | STM32L1 API 对照速查表：麦克风增益与高通滤波（STM32L152RBT6 · R08-002） |
| [r08-stm32-l1-api-003.md](./r08-stm32-l1-api-003.md) | API 对照 | stm32-l1 | 摄像头采集与接口：摄像头时钟干扰 | STM32L1 API 对照速查表：摄像头时钟干扰（STM32L152RET6 · R08-003） |
| [r08-stm32-l1-api-004.md](./r08-stm32-l1-api-004.md) | API 对照 | stm32-l1 | 显示接口与图形：图形显示管线 | STM32L1 API 对照速查表：图形显示管线（Nucleo-L152RE · R08-004） |
| [r08-stm32-l1-porting-001.md](./r08-stm32-l1-porting-001.md) | 移植/验证 | stm32-l1 | 摄像头采集与接口：摄像头待机功耗 | STM32L1 移植/验证速查表：从 STM32L0 迁到 STM32L1——摄像头待机功耗（STM32L0 → STM32L1 · R08-001） |
| [r08-stm32-l1-porting-002.md](./r08-stm32-l1-porting-002.md) | 移植/验证 | stm32-l1 | 显示接口与图形：显示撕裂与刷新同步 | STM32L1 移植/验证速查表：从 STM32U0 迁到 STM32L1——显示撕裂与刷新同步（STM32U0 → STM32L1 · R08-002） |
| [r08-stm32-l1-porting-003.md](./r08-stm32-l1-porting-003.md) | 移植/验证 | stm32-l1 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32L1 移植/验证速查表：从 STM32L0 迁到 STM32L1——边缘模型存储与加载（STM32L0 → STM32L1 · R08-003） |
| [r08-stm32-l4-pinout-001.md](./r08-stm32-l4-pinout-001.md) | 引脚映射 | stm32-l4 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32L4/L4+ 引脚映射速查表：SPI 屏片选与 DC 时序（STM32L476RGT6 · R08-001） |
| [r08-stm32-l4-pinout-002.md](./r08-stm32-l4-pinout-002.md) | 引脚映射 | stm32-l4 | 音频接口与采集：I2S 主从时钟与采样率 | STM32L4/L4+ 引脚映射速查表：I2S 主从时钟与采样率（STM32L476VGT6 · R08-002） |
| [r08-stm32-l4-pinout-003.md](./r08-stm32-l4-pinout-003.md) | 引脚映射 | stm32-l4 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32L4/L4+ 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L431RCT6 · R08-003） |
| [r08-stm32-l4-pinout-004.md](./r08-stm32-l4-pinout-004.md) | 引脚映射 | stm32-l4 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32L4/L4+ 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-L476RG · R08-004） |
| [r08-stm32-l4-pinout-005.md](./r08-stm32-l4-pinout-005.md) | 引脚映射 | stm32-l4 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32L4/L4+ 引脚映射速查表：TinyML 模型量化 int8（STM32L4R5ZI（L4+） · R08-005） |
| [r08-stm32-l4-pinout-006.md](./r08-stm32-l4-pinout-006.md) | 引脚映射 | stm32-l4 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32L4/L4+ 引脚映射速查表：SPI 时钟频率与刷新率（STM32L476RGT6 · R08-006） |
| [r08-stm32-l4-pinout-007.md](./r08-stm32-l4-pinout-007.md) | 引脚映射 | stm32-l4 | 音频接口与采集：I2S 位深与帧格式 | STM32L4/L4+ 引脚映射速查表：I2S 位深与帧格式（STM32L476VGT6 · R08-007） |
| [r08-stm32-l4-pinout-008.md](./r08-stm32-l4-pinout-008.md) | 引脚映射 | stm32-l4 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STM32L4/L4+ 引脚映射速查表：摄像头串口链路 通道与速率（STM32L431RCT6 · R08-008） |
| [r08-stm32-l4-pinout-009.md](./r08-stm32-l4-pinout-009.md) | 引脚映射 | stm32-l4 | 显示接口与图形：SPI 屏初始化与通道核对 | STM32L4/L4+ 引脚映射速查表：SPI 屏初始化与通道核对（Nucleo-L476RG · R08-009） |
| [r08-stm32-l4-periph-001.md](./r08-stm32-l4-periph-001.md) | 外设/寄存器 | stm32-l4 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32L4/L4+ 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32L476VGT6 · R08-001） |
| [r08-stm32-l4-periph-002.md](./r08-stm32-l4-periph-002.md) | 外设/寄存器 | stm32-l4 | 显示接口与图形：小屏显示输出配置 | STM32L4/L4+ 外设/寄存器速查表：小屏显示输出配置（STM32L431RCT6 · R08-002） |
| [r08-stm32-l4-periph-003.md](./r08-stm32-l4-periph-003.md) | 外设/寄存器 | stm32-l4 | 边缘 AI 推理与加速：推理时延测量 | STM32L4/L4+ 外设/寄存器速查表：推理时延测量（Nucleo-L476RG · R08-003） |
| [r08-stm32-l4-periph-004.md](./r08-stm32-l4-periph-004.md) | 外设/寄存器 | stm32-l4 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32L4/L4+ 外设/寄存器速查表：字库与位图存储布局（STM32L4R5ZI（L4+） · R08-004） |
| [r08-stm32-l4-periph-005.md](./r08-stm32-l4-periph-005.md) | 外设/寄存器 | stm32-l4 | 音频接口与采集：数字麦克风 I2S 采集 | STM32L4/L4+ 外设/寄存器速查表：数字麦克风 I2S 采集（STM32L476RGT6 · R08-005） |
| [r08-stm32-l4-periph-006.md](./r08-stm32-l4-periph-006.md) | 外设/寄存器 | stm32-l4 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32L4/L4+ 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32L476VGT6 · R08-006） |
| [r08-stm32-l4-periph-007.md](./r08-stm32-l4-periph-007.md) | 外设/寄存器 | stm32-l4 | 显示接口与图形：显示图层与窗口裁剪 | STM32L4/L4+ 外设/寄存器速查表：显示图层与窗口裁剪（STM32L431RCT6 · R08-007） |
| [r08-stm32-l4-periph-008.md](./r08-stm32-l4-periph-008.md) | 外设/寄存器 | stm32-l4 | 边缘 AI 推理与加速：摄像头推理流水线 | STM32L4/L4+ 外设/寄存器速查表：摄像头推理流水线（Nucleo-L476RG · R08-008） |
| [r08-stm32-l4-periph-009.md](./r08-stm32-l4-periph-009.md) | 外设/寄存器 | stm32-l4 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STM32L4/L4+ 外设/寄存器速查表：LVGL 缓冲与刷新区域（STM32L4R5ZI（L4+） · R08-009） |
| [r08-stm32-l4-wiring-001.md](./r08-stm32-l4-wiring-001.md) | 模块接线 | stm32-l4 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32L4/L4+ 模块接线速查表：CPU/TinyML 推理（STM32L431RCT6 · R08-001） |
| [r08-stm32-l4-wiring-002.md](./r08-stm32-l4-wiring-002.md) | 模块接线 | stm32-l4 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32L4/L4+ 模块接线速查表：背光 PWM 调光频率（Nucleo-L476RG · R08-002） |
| [r08-stm32-l4-wiring-003.md](./r08-stm32-l4-wiring-003.md) | 模块接线 | stm32-l4 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32L4/L4+ 模块接线速查表：ADC 麦克风采样与偏置（STM32L4R5ZI（L4+） · R08-003） |
| [r08-stm32-l4-wiring-004.md](./r08-stm32-l4-wiring-004.md) | 模块接线 | stm32-l4 | 摄像头采集与接口：自动曝光与白平衡 | STM32L4/L4+ 模块接线速查表：自动曝光与白平衡（STM32L476RGT6 · R08-004） |
| [r08-stm32-l4-wiring-005.md](./r08-stm32-l4-wiring-005.md) | 模块接线 | stm32-l4 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STM32L4/L4+ 模块接线速查表：帧缓冲双缓冲与撕裂（STM32L476VGT6 · R08-005） |
| [r08-stm32-l4-toolchain-001.md](./r08-stm32-l4-toolchain-001.md) | 工具链命令 | stm32-l4 | 音频接口与采集：音频采样率换算 | STM32L4/L4+ 工具链命令速查表：音频采样率换算（Nucleo-L476RG · R08-001） |
| [r08-stm32-l4-toolchain-002.md](./r08-stm32-l4-toolchain-002.md) | 工具链命令 | stm32-l4 | 摄像头采集与接口：摄像头供电与去耦 | STM32L4/L4+ 工具链命令速查表：摄像头供电与去耦（STM32L4R5ZI（L4+） · R08-002） |
| [r08-stm32-l4-toolchain-003.md](./r08-stm32-l4-toolchain-003.md) | 工具链命令 | stm32-l4 | 显示接口与图形：显示电源上电时序 | STM32L4/L4+ 工具链命令速查表：显示电源上电时序（STM32L476RGT6 · R08-003） |
| [r08-stm32-l4-toolchain-004.md](./r08-stm32-l4-toolchain-004.md) | 工具链命令 | stm32-l4 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32L4/L4+ 工具链命令速查表：关键词唤醒 KWS（STM32L476VGT6 · R08-004） |
| [r08-stm32-l4-toolchain-005.md](./r08-stm32-l4-toolchain-005.md) | 工具链命令 | stm32-l4 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32L4/L4+ 工具链命令速查表：SPI 屏 DMA 刷新（STM32L431RCT6 · R08-005） |
| [r08-stm32-l4-toolchain-006.md](./r08-stm32-l4-toolchain-006.md) | 工具链命令 | stm32-l4 | 音频接口与采集：音频缓冲欠载处理 | STM32L4/L4+ 工具链命令速查表：音频缓冲欠载处理（Nucleo-L476RG · R08-006） |
| [r08-stm32-l4-error-001.md](./r08-stm32-l4-error-001.md) | 错误码 | stm32-l4 | 显示接口与图形：窗口叠加与透明色 | STM32L4/L4+ 错误码速查表：窗口叠加与透明色（STM32L4R5ZI（L4+） · R08-001） |
| [r08-stm32-l4-error-002.md](./r08-stm32-l4-error-002.md) | 错误码 | stm32-l4 | 边缘 AI 推理与加速：内存带宽与推理 | STM32L4/L4+ 错误码速查表：内存带宽与推理（STM32L476RGT6 · R08-002） |
| [r08-stm32-l4-error-003.md](./r08-stm32-l4-error-003.md) | 错误码 | stm32-l4 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32L4/L4+ 错误码速查表：RGB565 颜色格式转换（STM32L476VGT6 · R08-003） |
| [r08-stm32-l4-error-004.md](./r08-stm32-l4-error-004.md) | 错误码 | stm32-l4 | 音频接口与采集：音频回环测试方法 | STM32L4/L4+ 错误码速查表：音频回环测试方法（STM32L431RCT6 · R08-004） |
| [r08-stm32-l4-error-005.md](./r08-stm32-l4-error-005.md) | 错误码 | stm32-l4 | 摄像头采集与接口：摄像头帧丢弃排查 | STM32L4/L4+ 错误码速查表：摄像头帧丢弃排查（Nucleo-L476RG · R08-005） |
| [r08-stm32-l4-error-006.md](./r08-stm32-l4-error-006.md) | 错误码 | stm32-l4 | 显示接口与图形：显示色彩格式与色深 | STM32L4/L4+ 错误码速查表：显示色彩格式与色深（STM32L4R5ZI（L4+） · R08-006） |
| [r08-stm32-l4-api-001.md](./r08-stm32-l4-api-001.md) | API 对照 | stm32-l4 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32L4/L4+ API 对照速查表：OLED 对比度与偏压设置（STM32L476RGT6 · R08-001） |
| [r08-stm32-l4-api-002.md](./r08-stm32-l4-api-002.md) | API 对照 | stm32-l4 | 音频接口与采集：麦克风增益与高通滤波 | STM32L4/L4+ API 对照速查表：麦克风增益与高通滤波（STM32L476VGT6 · R08-002） |
| [r08-stm32-l4-api-003.md](./r08-stm32-l4-api-003.md) | API 对照 | stm32-l4 | 摄像头采集与接口：摄像头时钟干扰 | STM32L4/L4+ API 对照速查表：摄像头时钟干扰（STM32L431RCT6 · R08-003） |
| [r08-stm32-l4-api-004.md](./r08-stm32-l4-api-004.md) | API 对照 | stm32-l4 | 显示接口与图形：图形显示管线 | STM32L4/L4+ API 对照速查表：图形显示管线（Nucleo-L476RG · R08-004） |
| [r08-stm32-l4-api-005.md](./r08-stm32-l4-api-005.md) | API 对照 | stm32-l4 | 边缘 AI 推理与加速：推理功耗与散热 | STM32L4/L4+ API 对照速查表：推理功耗与散热（STM32L4R5ZI（L4+） · R08-005） |
| [r08-stm32-l4-api-006.md](./r08-stm32-l4-api-006.md) | API 对照 | stm32-l4 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | STM32L4/L4+ API 对照速查表：TFT 复位与上电时序（STM32L476RGT6 · R08-006） |
| [r08-stm32-l4-porting-001.md](./r08-stm32-l4-porting-001.md) | 移植/验证 | stm32-l4 | 摄像头采集与接口：摄像头待机功耗 | STM32L4/L4+ 移植/验证速查表：从 STM32F7 迁到 STM32L4/L4+——摄像头待机功耗（STM32F7 → STM32L4/L4+ · R08-001） |
| [r08-stm32-l4-porting-002.md](./r08-stm32-l4-porting-002.md) | 移植/验证 | stm32-l4 | 显示接口与图形：显示撕裂与刷新同步 | STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——显示撕裂与刷新同步（STM32G0 → STM32L4/L4+ · R08-002） |
| [r08-stm32-l4-porting-003.md](./r08-stm32-l4-porting-003.md) | 移植/验证 | stm32-l4 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32L4/L4+ 移植/验证速查表：从 STM32L5 迁到 STM32L4/L4+——边缘模型存储与加载（STM32L5 → STM32L4/L4+ · R08-003） |
| [r08-stm32-l4-porting-004.md](./r08-stm32-l4-porting-004.md) | 移植/验证 | stm32-l4 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STM32L4/L4+ 移植/验证速查表：从 STM32F3 迁到 STM32L4/L4+——低功耗显示刷新策略（STM32F3 → STM32L4/L4+ · R08-004） |
| [r08-stm32-l5-pinout-001.md](./r08-stm32-l5-pinout-001.md) | 引脚映射 | stm32-l5 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32L5 引脚映射速查表：SPI 屏片选与 DC 时序（STM32L552ZET6 · R08-001） |
| [r08-stm32-l5-pinout-002.md](./r08-stm32-l5-pinout-002.md) | 引脚映射 | stm32-l5 | 音频接口与采集：I2S 主从时钟与采样率 | STM32L5 引脚映射速查表：I2S 主从时钟与采样率（STM32L562QEI6 · R08-002） |
| [r08-stm32-l5-pinout-003.md](./r08-stm32-l5-pinout-003.md) | 引脚映射 | stm32-l5 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32L5 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L552CET6 · R08-003） |
| [r08-stm32-l5-pinout-004.md](./r08-stm32-l5-pinout-004.md) | 引脚映射 | stm32-l5 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32L5 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-L552ZE-Q · R08-004） |
| [r08-stm32-l5-pinout-005.md](./r08-stm32-l5-pinout-005.md) | 引脚映射 | stm32-l5 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32L5 引脚映射速查表：TinyML 模型量化 int8（STM32L562RET6 · R08-005） |
| [r08-stm32-l5-pinout-006.md](./r08-stm32-l5-pinout-006.md) | 引脚映射 | stm32-l5 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32L5 引脚映射速查表：SPI 时钟频率与刷新率（STM32L552ZET6 · R08-006） |
| [r08-stm32-l5-periph-001.md](./r08-stm32-l5-periph-001.md) | 外设/寄存器 | stm32-l5 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32L5 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32L562QEI6 · R08-001） |
| [r08-stm32-l5-periph-002.md](./r08-stm32-l5-periph-002.md) | 外设/寄存器 | stm32-l5 | 显示接口与图形：小屏显示输出配置 | STM32L5 外设/寄存器速查表：小屏显示输出配置（STM32L552CET6 · R08-002） |
| [r08-stm32-l5-periph-003.md](./r08-stm32-l5-periph-003.md) | 外设/寄存器 | stm32-l5 | 边缘 AI 推理与加速：推理时延测量 | STM32L5 外设/寄存器速查表：推理时延测量（Nucleo-L552ZE-Q · R08-003） |
| [r08-stm32-l5-periph-004.md](./r08-stm32-l5-periph-004.md) | 外设/寄存器 | stm32-l5 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32L5 外设/寄存器速查表：字库与位图存储布局（STM32L562RET6 · R08-004） |
| [r08-stm32-l5-periph-005.md](./r08-stm32-l5-periph-005.md) | 外设/寄存器 | stm32-l5 | 音频接口与采集：数字麦克风 I2S 采集 | STM32L5 外设/寄存器速查表：数字麦克风 I2S 采集（STM32L552ZET6 · R08-005） |
| [r08-stm32-l5-periph-006.md](./r08-stm32-l5-periph-006.md) | 外设/寄存器 | stm32-l5 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32L5 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32L562QEI6 · R08-006） |
| [r08-stm32-l5-wiring-001.md](./r08-stm32-l5-wiring-001.md) | 模块接线 | stm32-l5 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32L5 模块接线速查表：CPU/TinyML 推理（STM32L552CET6 · R08-001） |
| [r08-stm32-l5-wiring-002.md](./r08-stm32-l5-wiring-002.md) | 模块接线 | stm32-l5 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32L5 模块接线速查表：背光 PWM 调光频率（Nucleo-L552ZE-Q · R08-002） |
| [r08-stm32-l5-wiring-003.md](./r08-stm32-l5-wiring-003.md) | 模块接线 | stm32-l5 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32L5 模块接线速查表：ADC 麦克风采样与偏置（STM32L562RET6 · R08-003） |
| [r08-stm32-l5-toolchain-001.md](./r08-stm32-l5-toolchain-001.md) | 工具链命令 | stm32-l5 | 音频接口与采集：音频采样率换算 | STM32L5 工具链命令速查表：音频采样率换算（Nucleo-L552ZE-Q · R08-001） |
| [r08-stm32-l5-toolchain-002.md](./r08-stm32-l5-toolchain-002.md) | 工具链命令 | stm32-l5 | 摄像头采集与接口：摄像头供电与去耦 | STM32L5 工具链命令速查表：摄像头供电与去耦（STM32L562RET6 · R08-002） |
| [r08-stm32-l5-toolchain-003.md](./r08-stm32-l5-toolchain-003.md) | 工具链命令 | stm32-l5 | 显示接口与图形：显示电源上电时序 | STM32L5 工具链命令速查表：显示电源上电时序（STM32L552ZET6 · R08-003） |
| [r08-stm32-l5-toolchain-004.md](./r08-stm32-l5-toolchain-004.md) | 工具链命令 | stm32-l5 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32L5 工具链命令速查表：关键词唤醒 KWS（STM32L562QEI6 · R08-004） |
| [r08-stm32-l5-error-001.md](./r08-stm32-l5-error-001.md) | 错误码 | stm32-l5 | 显示接口与图形：窗口叠加与透明色 | STM32L5 错误码速查表：窗口叠加与透明色（STM32L562RET6 · R08-001） |
| [r08-stm32-l5-error-002.md](./r08-stm32-l5-error-002.md) | 错误码 | stm32-l5 | 边缘 AI 推理与加速：内存带宽与推理 | STM32L5 错误码速查表：内存带宽与推理（STM32L552ZET6 · R08-002） |
| [r08-stm32-l5-error-003.md](./r08-stm32-l5-error-003.md) | 错误码 | stm32-l5 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32L5 错误码速查表：RGB565 颜色格式转换（STM32L562QEI6 · R08-003） |
| [r08-stm32-l5-error-004.md](./r08-stm32-l5-error-004.md) | 错误码 | stm32-l5 | 音频接口与采集：音频回环测试方法 | STM32L5 错误码速查表：音频回环测试方法（STM32L552CET6 · R08-004） |
| [r08-stm32-l5-api-001.md](./r08-stm32-l5-api-001.md) | API 对照 | stm32-l5 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32L5 API 对照速查表：OLED 对比度与偏压设置（STM32L552ZET6 · R08-001） |
| [r08-stm32-l5-api-002.md](./r08-stm32-l5-api-002.md) | API 对照 | stm32-l5 | 音频接口与采集：麦克风增益与高通滤波 | STM32L5 API 对照速查表：麦克风增益与高通滤波（STM32L562QEI6 · R08-002） |
| [r08-stm32-l5-api-003.md](./r08-stm32-l5-api-003.md) | API 对照 | stm32-l5 | 摄像头采集与接口：摄像头时钟干扰 | STM32L5 API 对照速查表：摄像头时钟干扰（STM32L552CET6 · R08-003） |
| [r08-stm32-l5-api-004.md](./r08-stm32-l5-api-004.md) | API 对照 | stm32-l5 | 显示接口与图形：图形显示管线 | STM32L5 API 对照速查表：图形显示管线（Nucleo-L552ZE-Q · R08-004） |
| [r08-stm32-l5-porting-001.md](./r08-stm32-l5-porting-001.md) | 移植/验证 | stm32-l5 | 摄像头采集与接口：摄像头待机功耗 | STM32L5 移植/验证速查表：从 STM32U0 迁到 STM32L5——摄像头待机功耗（STM32U0 → STM32L5 · R08-001） |
| [r08-stm32-l5-porting-002.md](./r08-stm32-l5-porting-002.md) | 移植/验证 | stm32-l5 | 显示接口与图形：显示撕裂与刷新同步 | STM32L5 移植/验证速查表：从 STM32F0 迁到 STM32L5——显示撕裂与刷新同步（STM32F0 → STM32L5 · R08-002） |
| [r08-stm32-l5-porting-003.md](./r08-stm32-l5-porting-003.md) | 移植/验证 | stm32-l5 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32L5 移植/验证速查表：从 STM32F1 迁到 STM32L5——边缘模型存储与加载（STM32F1 → STM32L5 · R08-003） |
| [r08-stm32-mp1-pinout-001.md](./r08-stm32-mp1-pinout-001.md) | 引脚映射 | stm32-mp1 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32MP1 引脚映射速查表：SPI 屏片选与 DC 时序（STM32MP157A-DK1 · R08-001） |
| [r08-stm32-mp1-pinout-002.md](./r08-stm32-mp1-pinout-002.md) | 引脚映射 | stm32-mp1 | 音频接口与采集：I2S 主从时钟与采样率 | STM32MP1 引脚映射速查表：I2S 主从时钟与采样率（STM32MP157C-DK2 · R08-002） |
| [r08-stm32-mp1-pinout-003.md](./r08-stm32-mp1-pinout-003.md) | 引脚映射 | stm32-mp1 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32MP1 引脚映射速查表：SPI/UART 摄像头模块时序（STM32MP157F-DK2 · R08-003） |
| [r08-stm32-mp1-pinout-004.md](./r08-stm32-mp1-pinout-004.md) | 引脚映射 | stm32-mp1 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32MP1 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32MP135F-DK · R08-004） |
| [r08-stm32-mp1-pinout-005.md](./r08-stm32-mp1-pinout-005.md) | 引脚映射 | stm32-mp1 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32MP1 引脚映射速查表：TinyML 模型量化 int8（STM32MP157AAC · R08-005） |
| [r08-stm32-mp1-periph-001.md](./r08-stm32-mp1-periph-001.md) | 外设/寄存器 | stm32-mp1 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32MP1 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32MP157C-DK2 · R08-001） |
| [r08-stm32-mp1-periph-002.md](./r08-stm32-mp1-periph-002.md) | 外设/寄存器 | stm32-mp1 | 显示接口与图形：小屏显示输出配置 | STM32MP1 外设/寄存器速查表：小屏显示输出配置（STM32MP157F-DK2 · R08-002） |
| [r08-stm32-mp1-periph-003.md](./r08-stm32-mp1-periph-003.md) | 外设/寄存器 | stm32-mp1 | 边缘 AI 推理与加速：推理时延测量 | STM32MP1 外设/寄存器速查表：推理时延测量（STM32MP135F-DK · R08-003） |
| [r08-stm32-mp1-periph-004.md](./r08-stm32-mp1-periph-004.md) | 外设/寄存器 | stm32-mp1 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32MP1 外设/寄存器速查表：字库与位图存储布局（STM32MP157AAC · R08-004） |
| [r08-stm32-mp1-periph-005.md](./r08-stm32-mp1-periph-005.md) | 外设/寄存器 | stm32-mp1 | 音频接口与采集：数字麦克风 I2S 采集 | STM32MP1 外设/寄存器速查表：数字麦克风 I2S 采集（STM32MP157A-DK1 · R08-005） |
| [r08-stm32-mp1-wiring-001.md](./r08-stm32-mp1-wiring-001.md) | 模块接线 | stm32-mp1 | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | STM32MP1 模块接线速查表：GPU 推理与 GPU 推理运行时（STM32MP157F-DK2 · R08-001） |
| [r08-stm32-mp1-wiring-002.md](./r08-stm32-mp1-wiring-002.md) | 模块接线 | stm32-mp1 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32MP1 模块接线速查表：背光 PWM 调光频率（STM32MP135F-DK · R08-002） |
| [r08-stm32-mp1-wiring-003.md](./r08-stm32-mp1-wiring-003.md) | 模块接线 | stm32-mp1 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32MP1 模块接线速查表：ADC 麦克风采样与偏置（STM32MP157AAC · R08-003） |
| [r08-stm32-mp1-toolchain-001.md](./r08-stm32-mp1-toolchain-001.md) | 工具链命令 | stm32-mp1 | 音频接口与采集：音频采样率换算 | STM32MP1 工具链命令速查表：音频采样率换算（STM32MP135F-DK · R08-001） |
| [r08-stm32-mp1-toolchain-002.md](./r08-stm32-mp1-toolchain-002.md) | 工具链命令 | stm32-mp1 | 摄像头采集与接口：摄像头供电与去耦 | STM32MP1 工具链命令速查表：摄像头供电与去耦（STM32MP157AAC · R08-002） |
| [r08-stm32-mp1-toolchain-003.md](./r08-stm32-mp1-toolchain-003.md) | 工具链命令 | stm32-mp1 | 显示接口与图形：显示电源上电时序 | STM32MP1 工具链命令速查表：显示电源上电时序（STM32MP157A-DK1 · R08-003） |
| [r08-stm32-mp1-toolchain-004.md](./r08-stm32-mp1-toolchain-004.md) | 工具链命令 | stm32-mp1 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32MP1 工具链命令速查表：关键词唤醒 KWS（STM32MP157C-DK2 · R08-004） |
| [r08-stm32-mp1-error-001.md](./r08-stm32-mp1-error-001.md) | 错误码 | stm32-mp1 | 显示接口与图形：窗口叠加与透明色 | STM32MP1 错误码速查表：窗口叠加与透明色（STM32MP157AAC · R08-001） |
| [r08-stm32-mp1-error-002.md](./r08-stm32-mp1-error-002.md) | 错误码 | stm32-mp1 | 边缘 AI 推理与加速：内存带宽与推理 | STM32MP1 错误码速查表：内存带宽与推理（STM32MP157A-DK1 · R08-002） |
| [r08-stm32-mp1-error-003.md](./r08-stm32-mp1-error-003.md) | 错误码 | stm32-mp1 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32MP1 错误码速查表：RGB565 颜色格式转换（STM32MP157C-DK2 · R08-003） |
| [r08-stm32-mp1-api-001.md](./r08-stm32-mp1-api-001.md) | API 对照 | stm32-mp1 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32MP1 API 对照速查表：OLED 对比度与偏压设置（STM32MP157A-DK1 · R08-001） |
| [r08-stm32-mp1-api-002.md](./r08-stm32-mp1-api-002.md) | API 对照 | stm32-mp1 | 音频接口与采集：麦克风增益与高通滤波 | STM32MP1 API 对照速查表：麦克风增益与高通滤波（STM32MP157C-DK2 · R08-002） |
| [r08-stm32-mp1-api-003.md](./r08-stm32-mp1-api-003.md) | API 对照 | stm32-mp1 | 摄像头采集与接口：摄像头时钟干扰 | STM32MP1 API 对照速查表：摄像头时钟干扰（STM32MP157F-DK2 · R08-003） |
| [r08-stm32-mp1-porting-001.md](./r08-stm32-mp1-porting-001.md) | 移植/验证 | stm32-mp1 | 摄像头采集与接口：摄像头待机功耗 | STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——摄像头待机功耗（STM32L5 → STM32MP1 · R08-001） |
| [r08-stm32-mp1-porting-002.md](./r08-stm32-mp1-porting-002.md) | 移植/验证 | stm32-mp1 | 显示接口与图形：显示撕裂与刷新同步 | STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——显示撕裂与刷新同步（STM32F2 → STM32MP1 · R08-002） |
| [r08-stm32-u0-u5-pinout-001.md](./r08-stm32-u0-u5-pinout-001.md) | 引脚映射 | stm32-u0-u5 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32U0 引脚映射速查表：SPI 屏片选与 DC 时序（STM32U083RCT6 · R08-001） |
| [r08-stm32-u0-u5-pinout-002.md](./r08-stm32-u0-u5-pinout-002.md) | 引脚映射 | stm32-u0-u5 | 音频接口与采集：I2S 主从时钟与采样率 | STM32U5 引脚映射速查表：I2S 主从时钟与采样率（STM32U545CET6 · R08-002） |
| [r08-stm32-u0-u5-pinout-003.md](./r08-stm32-u0-u5-pinout-003.md) | 引脚映射 | stm32-u0-u5 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32U5 引脚映射速查表：SPI/UART 摄像头模块时序（STM32U575ZIT6 · R08-003） |
| [r08-stm32-u0-u5-pinout-004.md](./r08-stm32-u0-u5-pinout-004.md) | 引脚映射 | stm32-u0-u5 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32U5 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32U599J-DK · R08-004） |
| [r08-stm32-u0-u5-pinout-005.md](./r08-stm32-u0-u5-pinout-005.md) | 引脚映射 | stm32-u0-u5 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32U5 引脚映射速查表：TinyML 模型量化 int8（Nucleo-U575ZI-Q · R08-005） |
| [r08-stm32-u0-u5-pinout-006.md](./r08-stm32-u0-u5-pinout-006.md) | 引脚映射 | stm32-u0-u5 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32U0 引脚映射速查表：SPI 时钟频率与刷新率（STM32U083RCT6 · R08-006） |
| [r08-stm32-u0-u5-pinout-007.md](./r08-stm32-u0-u5-pinout-007.md) | 引脚映射 | stm32-u0-u5 | 音频接口与采集：I2S 位深与帧格式 | STM32U5 引脚映射速查表：I2S 位深与帧格式（STM32U545CET6 · R08-007） |
| [r08-stm32-u0-u5-periph-001.md](./r08-stm32-u0-u5-periph-001.md) | 外设/寄存器 | stm32-u0-u5 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32U5 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32U545CET6 · R08-001） |
| [r08-stm32-u0-u5-periph-002.md](./r08-stm32-u0-u5-periph-002.md) | 外设/寄存器 | stm32-u0-u5 | 显示接口与图形：小屏显示输出配置 | STM32U5 外设/寄存器速查表：小屏显示输出配置（STM32U575ZIT6 · R08-002） |
| [r08-stm32-u0-u5-periph-003.md](./r08-stm32-u0-u5-periph-003.md) | 外设/寄存器 | stm32-u0-u5 | 边缘 AI 推理与加速：推理时延测量 | STM32U5 外设/寄存器速查表：推理时延测量（STM32U599J-DK · R08-003） |
| [r08-stm32-u0-u5-periph-004.md](./r08-stm32-u0-u5-periph-004.md) | 外设/寄存器 | stm32-u0-u5 | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32U5 外设/寄存器速查表：字库与位图存储布局（Nucleo-U575ZI-Q · R08-004） |
| [r08-stm32-u0-u5-periph-005.md](./r08-stm32-u0-u5-periph-005.md) | 外设/寄存器 | stm32-u0-u5 | 音频接口与采集：数字麦克风 I2S 采集 | STM32U0 外设/寄存器速查表：数字麦克风 I2S 采集（STM32U083RCT6 · R08-005） |
| [r08-stm32-u0-u5-periph-006.md](./r08-stm32-u0-u5-periph-006.md) | 外设/寄存器 | stm32-u0-u5 | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32U5 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32U545CET6 · R08-006） |
| [r08-stm32-u0-u5-periph-007.md](./r08-stm32-u0-u5-periph-007.md) | 外设/寄存器 | stm32-u0-u5 | 显示接口与图形：显示图层与窗口裁剪 | STM32U5 外设/寄存器速查表：显示图层与窗口裁剪（STM32U575ZIT6 · R08-007） |
| [r08-stm32-u0-u5-wiring-001.md](./r08-stm32-u0-u5-wiring-001.md) | 模块接线 | stm32-u0-u5 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32U5 模块接线速查表：CPU/TinyML 推理（STM32U575ZIT6 · R08-001） |
| [r08-stm32-u0-u5-wiring-002.md](./r08-stm32-u0-u5-wiring-002.md) | 模块接线 | stm32-u0-u5 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32U5 模块接线速查表：背光 PWM 调光频率（STM32U599J-DK · R08-002） |
| [r08-stm32-u0-u5-wiring-003.md](./r08-stm32-u0-u5-wiring-003.md) | 模块接线 | stm32-u0-u5 | 音频接口与采集：ADC 麦克风采样与偏置 | STM32U5 模块接线速查表：ADC 麦克风采样与偏置（Nucleo-U575ZI-Q · R08-003） |
| [r08-stm32-u0-u5-wiring-004.md](./r08-stm32-u0-u5-wiring-004.md) | 模块接线 | stm32-u0-u5 | 摄像头采集与接口：自动曝光与白平衡 | STM32U0 模块接线速查表：自动曝光与白平衡（STM32U083RCT6 · R08-004） |
| [r08-stm32-u0-u5-toolchain-001.md](./r08-stm32-u0-u5-toolchain-001.md) | 工具链命令 | stm32-u0-u5 | 音频接口与采集：音频采样率换算 | STM32U5 工具链命令速查表：音频采样率换算（STM32U599J-DK · R08-001） |
| [r08-stm32-u0-u5-toolchain-002.md](./r08-stm32-u0-u5-toolchain-002.md) | 工具链命令 | stm32-u0-u5 | 摄像头采集与接口：摄像头供电与去耦 | STM32U5 工具链命令速查表：摄像头供电与去耦（Nucleo-U575ZI-Q · R08-002） |
| [r08-stm32-u0-u5-toolchain-003.md](./r08-stm32-u0-u5-toolchain-003.md) | 工具链命令 | stm32-u0-u5 | 显示接口与图形：显示电源上电时序 | STM32U0 工具链命令速查表：显示电源上电时序（STM32U083RCT6 · R08-003） |
| [r08-stm32-u0-u5-toolchain-004.md](./r08-stm32-u0-u5-toolchain-004.md) | 工具链命令 | stm32-u0-u5 | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32U5 工具链命令速查表：关键词唤醒 KWS（STM32U545CET6 · R08-004） |
| [r08-stm32-u0-u5-toolchain-005.md](./r08-stm32-u0-u5-toolchain-005.md) | 工具链命令 | stm32-u0-u5 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32U5 工具链命令速查表：SPI 屏 DMA 刷新（STM32U575ZIT6 · R08-005） |
| [r08-stm32-u0-u5-error-001.md](./r08-stm32-u0-u5-error-001.md) | 错误码 | stm32-u0-u5 | 显示接口与图形：窗口叠加与透明色 | STM32U5 错误码速查表：窗口叠加与透明色（Nucleo-U575ZI-Q · R08-001） |
| [r08-stm32-u0-u5-error-002.md](./r08-stm32-u0-u5-error-002.md) | 错误码 | stm32-u0-u5 | 边缘 AI 推理与加速：内存带宽与推理 | STM32U0 错误码速查表：内存带宽与推理（STM32U083RCT6 · R08-002） |
| [r08-stm32-u0-u5-error-003.md](./r08-stm32-u0-u5-error-003.md) | 错误码 | stm32-u0-u5 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32U5 错误码速查表：RGB565 颜色格式转换（STM32U545CET6 · R08-003） |
| [r08-stm32-u0-u5-error-004.md](./r08-stm32-u0-u5-error-004.md) | 错误码 | stm32-u0-u5 | 音频接口与采集：音频回环测试方法 | STM32U5 错误码速查表：音频回环测试方法（STM32U575ZIT6 · R08-004） |
| [r08-stm32-u0-u5-api-001.md](./r08-stm32-u0-u5-api-001.md) | API 对照 | stm32-u0-u5 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32U0 API 对照速查表：OLED 对比度与偏压设置（STM32U083RCT6 · R08-001） |
| [r08-stm32-u0-u5-api-002.md](./r08-stm32-u0-u5-api-002.md) | API 对照 | stm32-u0-u5 | 音频接口与采集：麦克风增益与高通滤波 | STM32U5 API 对照速查表：麦克风增益与高通滤波（STM32U545CET6 · R08-002） |
| [r08-stm32-u0-u5-api-003.md](./r08-stm32-u0-u5-api-003.md) | API 对照 | stm32-u0-u5 | 摄像头采集与接口：摄像头时钟干扰 | STM32U5 API 对照速查表：摄像头时钟干扰（STM32U575ZIT6 · R08-003） |
| [r08-stm32-u0-u5-api-004.md](./r08-stm32-u0-u5-api-004.md) | API 对照 | stm32-u0-u5 | 显示接口与图形：图形显示管线 | STM32U5 API 对照速查表：图形显示管线（STM32U599J-DK · R08-004） |
| [r08-stm32-u0-u5-api-005.md](./r08-stm32-u0-u5-api-005.md) | API 对照 | stm32-u0-u5 | 边缘 AI 推理与加速：推理功耗与散热 | STM32U5 API 对照速查表：推理功耗与散热（Nucleo-U575ZI-Q · R08-005） |
| [r08-stm32-u0-u5-porting-001.md](./r08-stm32-u0-u5-porting-001.md) | 移植/验证 | stm32-u0-u5 | 摄像头采集与接口：摄像头待机功耗 | STM32U5 移植/验证速查表：从 STM32L5 迁到 STM32U5——摄像头待机功耗（STM32L5 → STM32U5 · R08-001） |
| [r08-stm32-u0-u5-porting-002.md](./r08-stm32-u0-u5-porting-002.md) | 移植/验证 | stm32-u0-u5 | 显示接口与图形：显示撕裂与刷新同步 | STM32U5 移植/验证速查表：从 STM32L5 迁到 STM32U5——显示撕裂与刷新同步（STM32L5 → STM32U5 · R08-002） |
| [r08-stm32-u0-u5-porting-003.md](./r08-stm32-u0-u5-porting-003.md) | 移植/验证 | stm32-u0-u5 | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32U5 移植/验证速查表：从 STM32F0 迁到 STM32U5——边缘模型存储与加载（STM32F0 → STM32U5 · R08-003） |
| [r08-stm32-wb-wl-pinout-001.md](./r08-stm32-wb-wl-pinout-001.md) | 引脚映射 | stm32-wb-wl | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STM32WB 引脚映射速查表：SPI 屏片选与 DC 时序（STM32WB55RGV6 · R08-001） |
| [r08-stm32-wb-wl-pinout-002.md](./r08-stm32-wb-wl-pinout-002.md) | 引脚映射 | stm32-wb-wl | 音频接口与采集：I2S 主从时钟与采样率 | STM32WB 引脚映射速查表：I2S 主从时钟与采样率（STM32WB55CGU6 · R08-002） |
| [r08-stm32-wb-wl-pinout-003.md](./r08-stm32-wb-wl-pinout-003.md) | 引脚映射 | stm32-wb-wl | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STM32WB 引脚映射速查表：SPI/UART 摄像头模块时序（Nucleo-WB55RG · R08-003） |
| [r08-stm32-wb-wl-pinout-004.md](./r08-stm32-wb-wl-pinout-004.md) | 引脚映射 | stm32-wb-wl | 显示接口与图形：小尺寸 SPI 屏行场同步 | STM32WL 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32WL55JCI6 · R08-004） |
| [r08-stm32-wb-wl-pinout-005.md](./r08-stm32-wb-wl-pinout-005.md) | 引脚映射 | stm32-wb-wl | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STM32WL 引脚映射速查表：TinyML 模型量化 int8（STM32WL55JCI7 · R08-005） |
| [r08-stm32-wb-wl-pinout-006.md](./r08-stm32-wb-wl-pinout-006.md) | 引脚映射 | stm32-wb-wl | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STM32WB 引脚映射速查表：SPI 时钟频率与刷新率（STM32WB55RGV6 · R08-006） |
| [r08-stm32-wb-wl-pinout-007.md](./r08-stm32-wb-wl-pinout-007.md) | 引脚映射 | stm32-wb-wl | 音频接口与采集：I2S 位深与帧格式 | STM32WB 引脚映射速查表：I2S 位深与帧格式（STM32WB55CGU6 · R08-007） |
| [r08-stm32-wb-wl-periph-001.md](./r08-stm32-wb-wl-periph-001.md) | 外设/寄存器 | stm32-wb-wl | 摄像头采集与接口：摄像头模块时钟与帧同步 | STM32WB 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32WB55CGU6 · R08-001） |
| [r08-stm32-wb-wl-periph-002.md](./r08-stm32-wb-wl-periph-002.md) | 外设/寄存器 | stm32-wb-wl | 显示接口与图形：小屏显示输出配置 | STM32WB 外设/寄存器速查表：小屏显示输出配置（Nucleo-WB55RG · R08-002） |
| [r08-stm32-wb-wl-periph-003.md](./r08-stm32-wb-wl-periph-003.md) | 外设/寄存器 | stm32-wb-wl | 边缘 AI 推理与加速：推理时延测量 | STM32WL 外设/寄存器速查表：推理时延测量（STM32WL55JCI6 · R08-003） |
| [r08-stm32-wb-wl-periph-004.md](./r08-stm32-wb-wl-periph-004.md) | 外设/寄存器 | stm32-wb-wl | SPI/I2C 屏与触摸：字库与位图存储布局 | STM32WL 外设/寄存器速查表：字库与位图存储布局（STM32WL55JCI7 · R08-004） |
| [r08-stm32-wb-wl-periph-005.md](./r08-stm32-wb-wl-periph-005.md) | 外设/寄存器 | stm32-wb-wl | 音频接口与采集：数字麦克风 I2S 采集 | STM32WB 外设/寄存器速查表：数字麦克风 I2S 采集（STM32WB55RGV6 · R08-005） |
| [r08-stm32-wb-wl-periph-006.md](./r08-stm32-wb-wl-periph-006.md) | 外设/寄存器 | stm32-wb-wl | 摄像头采集与接口：帧缓冲与 DMA 采集 | STM32WB 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32WB55CGU6 · R08-006） |
| [r08-stm32-wb-wl-periph-007.md](./r08-stm32-wb-wl-periph-007.md) | 外设/寄存器 | stm32-wb-wl | 显示接口与图形：显示图层与窗口裁剪 | STM32WB 外设/寄存器速查表：显示图层与窗口裁剪（Nucleo-WB55RG · R08-007） |
| [r08-stm32-wb-wl-wiring-001.md](./r08-stm32-wb-wl-wiring-001.md) | 模块接线 | stm32-wb-wl | 边缘 AI 推理与加速：CPU/TinyML 推理 | STM32WB 模块接线速查表：CPU/TinyML 推理（Nucleo-WB55RG · R08-001） |
| [r08-stm32-wb-wl-wiring-002.md](./r08-stm32-wb-wl-wiring-002.md) | 模块接线 | stm32-wb-wl | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STM32WL 模块接线速查表：背光 PWM 调光频率（STM32WL55JCI6 · R08-002） |
| [r08-stm32-wb-wl-wiring-003.md](./r08-stm32-wb-wl-wiring-003.md) | 模块接线 | stm32-wb-wl | 音频接口与采集：ADC 麦克风采样与偏置 | STM32WL 模块接线速查表：ADC 麦克风采样与偏置（STM32WL55JCI7 · R08-003） |
| [r08-stm32-wb-wl-wiring-004.md](./r08-stm32-wb-wl-wiring-004.md) | 模块接线 | stm32-wb-wl | 摄像头采集与接口：自动曝光与白平衡 | STM32WB 模块接线速查表：自动曝光与白平衡（STM32WB55RGV6 · R08-004） |
| [r08-stm32-wb-wl-toolchain-001.md](./r08-stm32-wb-wl-toolchain-001.md) | 工具链命令 | stm32-wb-wl | 音频接口与采集：音频采样率换算 | STM32WL 工具链命令速查表：音频采样率换算（STM32WL55JCI6 · R08-001） |
| [r08-stm32-wb-wl-toolchain-002.md](./r08-stm32-wb-wl-toolchain-002.md) | 工具链命令 | stm32-wb-wl | 摄像头采集与接口：摄像头供电与去耦 | STM32WL 工具链命令速查表：摄像头供电与去耦（STM32WL55JCI7 · R08-002） |
| [r08-stm32-wb-wl-toolchain-003.md](./r08-stm32-wb-wl-toolchain-003.md) | 工具链命令 | stm32-wb-wl | 显示接口与图形：显示电源上电时序 | STM32WB 工具链命令速查表：显示电源上电时序（STM32WB55RGV6 · R08-003） |
| [r08-stm32-wb-wl-toolchain-004.md](./r08-stm32-wb-wl-toolchain-004.md) | 工具链命令 | stm32-wb-wl | 边缘 AI 推理与加速：关键词唤醒 KWS | STM32WB 工具链命令速查表：关键词唤醒 KWS（STM32WB55CGU6 · R08-004） |
| [r08-stm32-wb-wl-toolchain-005.md](./r08-stm32-wb-wl-toolchain-005.md) | 工具链命令 | stm32-wb-wl | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | STM32WB 工具链命令速查表：SPI 屏 DMA 刷新（Nucleo-WB55RG · R08-005） |
| [r08-stm32-wb-wl-toolchain-006.md](./r08-stm32-wb-wl-toolchain-006.md) | 工具链命令 | stm32-wb-wl | 音频接口与采集：音频缓冲欠载处理 | STM32WL 工具链命令速查表：音频缓冲欠载处理（STM32WL55JCI6 · R08-006） |
| [r08-stm32-wb-wl-error-001.md](./r08-stm32-wb-wl-error-001.md) | 错误码 | stm32-wb-wl | 显示接口与图形：窗口叠加与透明色 | STM32WL 错误码速查表：窗口叠加与透明色（STM32WL55JCI7 · R08-001） |
| [r08-stm32-wb-wl-error-002.md](./r08-stm32-wb-wl-error-002.md) | 错误码 | stm32-wb-wl | 边缘 AI 推理与加速：内存带宽与推理 | STM32WB 错误码速查表：内存带宽与推理（STM32WB55RGV6 · R08-002） |
| [r08-stm32-wb-wl-error-003.md](./r08-stm32-wb-wl-error-003.md) | 错误码 | stm32-wb-wl | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STM32WB 错误码速查表：RGB565 颜色格式转换（STM32WB55CGU6 · R08-003） |
| [r08-stm32-wb-wl-error-004.md](./r08-stm32-wb-wl-error-004.md) | 错误码 | stm32-wb-wl | 音频接口与采集：音频回环测试方法 | STM32WB 错误码速查表：音频回环测试方法（Nucleo-WB55RG · R08-004） |
| [r08-stm32-wb-wl-api-001.md](./r08-stm32-wb-wl-api-001.md) | API 对照 | stm32-wb-wl | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STM32WB API 对照速查表：OLED 对比度与偏压设置（STM32WB55RGV6 · R08-001） |
| [r08-stm32-wb-wl-api-002.md](./r08-stm32-wb-wl-api-002.md) | API 对照 | stm32-wb-wl | 音频接口与采集：麦克风增益与高通滤波 | STM32WB API 对照速查表：麦克风增益与高通滤波（STM32WB55CGU6 · R08-002） |
| [r08-stm32-wb-wl-api-003.md](./r08-stm32-wb-wl-api-003.md) | API 对照 | stm32-wb-wl | 摄像头采集与接口：摄像头时钟干扰 | STM32WB API 对照速查表：摄像头时钟干扰（Nucleo-WB55RG · R08-003） |
| [r08-stm32-wb-wl-api-004.md](./r08-stm32-wb-wl-api-004.md) | API 对照 | stm32-wb-wl | 显示接口与图形：图形显示管线 | STM32WL API 对照速查表：图形显示管线（STM32WL55JCI6 · R08-004） |
| [r08-stm32-wb-wl-porting-001.md](./r08-stm32-wb-wl-porting-001.md) | 移植/验证 | stm32-wb-wl | 摄像头采集与接口：摄像头待机功耗 | STM32WB 移植/验证速查表：从 STM32F7 迁到 STM32WB——摄像头待机功耗（STM32F7 → STM32WB · R08-001） |
| [r08-stm32-wb-wl-porting-002.md](./r08-stm32-wb-wl-porting-002.md) | 移植/验证 | stm32-wb-wl | 显示接口与图形：显示撕裂与刷新同步 | STM32WB 移植/验证速查表：从 STM32F3 迁到 STM32WB——显示撕裂与刷新同步（STM32F3 → STM32WB · R08-002） |
| [r08-stm32-wb-wl-porting-003.md](./r08-stm32-wb-wl-porting-003.md) | 移植/验证 | stm32-wb-wl | 边缘 AI 推理与加速：边缘模型存储与加载 | STM32WL 移植/验证速查表：从 STM32F7 迁到 STM32WL——边缘模型存储与加载（STM32F7 → STM32WL · R08-003） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
