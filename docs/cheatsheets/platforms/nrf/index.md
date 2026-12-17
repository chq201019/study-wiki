---
title: "nRF52/53/54 硬件速查表（R01）"
sidebar_label: "nRF52/53/54"
---

# nRF52/53/54 硬件速查表（R01）

> 本组共 250 张速查表，覆盖 4 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| nrf52（nRF52） | 130 | 引脚映射 27、外设/寄存器 26、模块接线 13、工具链命令 21、错误码 15、API 对照 15、移植/验证 13 |
| nrf53（nRF5340） | 50 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |
| nrf54（nRF54） | 40 | 引脚映射 8、外设/寄存器 8、模块接线 4、工具链命令 6、错误码 5、API 对照 5、移植/验证 4 |
| nrf-cross（nRF52/53/54 跨系列） | 30 | 引脚映射 5、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 4、移植/验证 3 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-nrf-cross-api-001.md](./r01-nrf-cross-api-001.md) | API 对照 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 API 对照速查表：UART 收发（nRF52840 vs nRF5340 vs nRF54L15 · R01-001） |
| [r01-nrf-cross-api-002.md](./r01-nrf-cross-api-002.md) | API 对照 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 API 对照速查表：SAADC 采样（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-002） |
| [r01-nrf-cross-api-003.md](./r01-nrf-cross-api-003.md) | API 对照 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 API 对照速查表：NFC（nRF52840 vs nRF5340 vs nRF54L15 · R01-003） |
| [r01-nrf-cross-api-004.md](./r01-nrf-cross-api-004.md) | API 对照 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 API 对照速查表：Timer/定时任务（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-004） |
| [r01-nrf-cross-error-001.md](./r01-nrf-cross-error-001.md) | 错误码 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 错误码速查表：west flash: Timeout / Failed to fl…（nRF52840 vs nRF5340 vs nRF54L15 · R01-001） |
| [r01-nrf-cross-error-002.md](./r01-nrf-cross-error-002.md) | 错误码 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 错误码速查表：nrfjprog ERROR: Could not connect …（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-002） |
| [r01-nrf-cross-error-003.md](./r01-nrf-cross-error-003.md) | 错误码 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 错误码速查表：RTC/TIMER 中断不触发/周期不对（nRF52840 vs nRF5340 vs nRF54L15 · R01-003） |
| [r01-nrf-cross-error-004.md](./r01-nrf-cross-error-004.md) | 错误码 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 错误码速查表：devicetree error / undefined node …（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-004） |
| [r01-nrf-cross-periph-001.md](./r01-nrf-cross-periph-001.md) | 外设/寄存器 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 外设/寄存器速查表：SAADC（nRF52840 vs nRF5340 vs nRF54L15 · R01-001） |
| [r01-nrf-cross-periph-002.md](./r01-nrf-cross-periph-002.md) | 外设/寄存器 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 外设/寄存器速查表：SAADC（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-002） |
| [r01-nrf-cross-periph-003.md](./r01-nrf-cross-periph-003.md) | 外设/寄存器 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 外设/寄存器速查表：GPIO（nRF52840 vs nRF5340 vs nRF54L15 · R01-003） |
| [r01-nrf-cross-periph-004.md](./r01-nrf-cross-periph-004.md) | 外设/寄存器 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 外设/寄存器速查表：SAADC（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-004） |
| [r01-nrf-cross-periph-005.md](./r01-nrf-cross-periph-005.md) | 外设/寄存器 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 外设/寄存器速查表：SAADC（nRF52840 vs nRF5340 vs nRF54L15 · R01-005） |
| [r01-nrf-cross-periph-006.md](./r01-nrf-cross-periph-006.md) | 外设/寄存器 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 外设/寄存器速查表：PWM（按型号）（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-006） |
| [r01-nrf-cross-pinout-001.md](./r01-nrf-cross-pinout-001.md) | 引脚映射 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 引脚映射速查表：电源与去耦（nRF52/53/54 跨系列）（nRF52840 vs nRF5340 vs nRF54L15 · R01-001） |
| [r01-nrf-cross-pinout-002.md](./r01-nrf-cross-pinout-002.md) | 引脚映射 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 引脚映射速查表：电源与去耦（nRF52/53/54 跨系列）（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-002） |
| [r01-nrf-cross-pinout-003.md](./r01-nrf-cross-pinout-003.md) | 引脚映射 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 引脚映射速查表：电气与驱动能力（nRF52/53/54 跨系列）（nRF52840 vs nRF5340 vs nRF54L15 · R01-003） |
| [r01-nrf-cross-pinout-004.md](./r01-nrf-cross-pinout-004.md) | 引脚映射 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 引脚映射速查表：低功耗（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-004） |
| [r01-nrf-cross-pinout-005.md](./r01-nrf-cross-pinout-005.md) | 引脚映射 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 引脚映射速查表：电气与驱动能力（nRF52/53/54 跨系列）（nRF52840 vs nRF5340 vs nRF54L15 · R01-005） |
| [r01-nrf-cross-porting-001.md](./r01-nrf-cross-porting-001.md) | 移植/验证 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 移植/验证速查表：从 nRF52 迁到 STM32F4：GPIO 与引脚映射（nRF52840 vs nRF5340 vs nRF54L15 · R01-001） |
| [r01-nrf-cross-porting-002.md](./r01-nrf-cross-porting-002.md) | 移植/验证 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-002） |
| [r01-nrf-cross-porting-003.md](./r01-nrf-cross-porting-003.md) | 移植/验证 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 移植/验证速查表：从 nRF52 迁到 nRF5340：UART/I2C/SPI 外设（nRF52840 vs nRF5340 vs nRF54L15 · R01-003） |
| [r01-nrf-cross-toolchain-001.md](./r01-nrf-cross-toolchain-001.md) | 工具链命令 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 工具链命令速查表：运行/复位/RTT（nRF52840 vs nRF5340 vs nRF54L15 · R01-001） |
| [r01-nrf-cross-toolchain-002.md](./r01-nrf-cross-toolchain-002.md) | 工具链命令 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 工具链命令速查表：环境检查（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-002） |
| [r01-nrf-cross-toolchain-003.md](./r01-nrf-cross-toolchain-003.md) | 工具链命令 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 工具链命令速查表：probe-rs 运行（nRF52840 vs nRF5340 vs nRF54L15 · R01-003） |
| [r01-nrf-cross-toolchain-004.md](./r01-nrf-cross-toolchain-004.md) | 工具链命令 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 工具链命令速查表：nrfjprog 擦除（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-004） |
| [r01-nrf-cross-toolchain-005.md](./r01-nrf-cross-toolchain-005.md) | 工具链命令 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 工具链命令速查表：J-Link 命令（nRF52840 vs nRF5340 vs nRF54L15 · R01-005） |
| [r01-nrf-cross-wiring-001.md](./r01-nrf-cross-wiring-001.md) | 模块接线 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 模块接线速查表：DS18B20（nRF52840 vs nRF5340 vs nRF54L15 · R01-001） |
| [r01-nrf-cross-wiring-002.md](./r01-nrf-cross-wiring-002.md) | 模块接线 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 模块接线速查表：HX711 称重（nRF52-DK vs nRF5340-DK vs nRF54L15-DK · R01-002） |
| [r01-nrf-cross-wiring-003.md](./r01-nrf-cross-wiring-003.md) | 模块接线 | nRF52/53/54 跨系列 | nRF52/53/54 跨系列 模块接线速查表：microSD（SPI）（nRF52840 vs nRF5340 vs nRF54L15 · R01-003） |
| [r01-nrf52-api-001.md](./r01-nrf52-api-001.md) | API 对照 | nRF52 | nRF52 API 对照速查表：线程/调度（nRF52840-DK (PCA10056) · R01-001） |
| [r01-nrf52-api-002.md](./r01-nrf52-api-002.md) | API 对照 | nRF52 | nRF52 API 对照速查表：GPIO 输入/中断（nRF52840 Dongle (PCA10059) · R01-002） |
| [r01-nrf52-api-003.md](./r01-nrf52-api-003.md) | API 对照 | nRF52 | nRF52 API 对照速查表：PPI/事件联动（nRF52-DK (PCA10040) · R01-003） |
| [r01-nrf52-api-004.md](./r01-nrf52-api-004.md) | API 对照 | nRF52 | nRF52 API 对照速查表：SPI/I2C 共享与引脚映射（nRF52832 / nRF52810 · R01-004） |
| [r01-nrf52-api-005.md](./r01-nrf52-api-005.md) | API 对照 | nRF52 | nRF52 API 对照速查表：GPIO 输入/中断（nRF52840-DK (PCA10056) · R01-005） |
| [r01-nrf52-api-006.md](./r01-nrf52-api-006.md) | API 对照 | nRF52 | nRF52 API 对照速查表：PPI/事件联动（nRF52840 Dongle (PCA10059) · R01-006） |
| [r01-nrf52-api-007.md](./r01-nrf52-api-007.md) | API 对照 | nRF52 | nRF52 API 对照速查表：Flash/NVS 存储（nRF52-DK (PCA10040) · R01-007） |
| [r01-nrf52-api-008.md](./r01-nrf52-api-008.md) | API 对照 | nRF52 | nRF52 API 对照速查表：SPI/I2C 共享与引脚映射（nRF52832 / nRF52810 · R01-008） |
| [r01-nrf52-api-009.md](./r01-nrf52-api-009.md) | API 对照 | nRF52 | nRF52 API 对照速查表：掉电检测/复位（nRF52840-DK (PCA10056) · R01-009） |
| [r01-nrf52-api-010.md](./r01-nrf52-api-010.md) | API 对照 | nRF52 | nRF52 API 对照速查表：NFC（nRF52840 Dongle (PCA10059) · R01-010） |
| [r01-nrf52-api-011.md](./r01-nrf52-api-011.md) | API 对照 | nRF52 | nRF52 API 对照速查表：Timer/定时任务（nRF52-DK (PCA10040) · R01-011） |
| [r01-nrf52-api-012.md](./r01-nrf52-api-012.md) | API 对照 | nRF52 | nRF52 API 对照速查表：Timer/定时任务（nRF52832 / nRF52810 · R01-012） |
| [r01-nrf52-api-013.md](./r01-nrf52-api-013.md) | API 对照 | nRF52 | nRF52 API 对照速查表：SPI/I2C 共享与引脚映射（nRF52840-DK (PCA10056) · R01-013） |
| [r01-nrf52-api-014.md](./r01-nrf52-api-014.md) | API 对照 | nRF52 | nRF52 API 对照速查表：SPI 收发（nRF52840 Dongle (PCA10059) · R01-014） |
| [r01-nrf52-api-015.md](./r01-nrf52-api-015.md) | API 对照 | nRF52 | nRF52 API 对照速查表：Timer/定时任务（nRF52-DK (PCA10040) · R01-015） |
| [r01-nrf52-error-001.md](./r01-nrf52-error-001.md) | 错误码 | nRF52 | nRF52 错误码速查表：BLE 广播/连接失败 / HCI error（nRF52840-DK (PCA10056) · R01-001） |
| [r01-nrf52-error-002.md](./r01-nrf52-error-002.md) | 错误码 | nRF52 | nRF52 错误码速查表：编译时报 Python/CMake/west 依赖错误（nRF52840 Dongle (PCA10059) · R01-002） |
| [r01-nrf52-error-003.md](./r01-nrf52-error-003.md) | 错误码 | nRF52 | nRF52 错误码速查表：DFU/OTA 更新失败（nRF52-DK (PCA10040) · R01-003） |
| [r01-nrf52-error-004.md](./r01-nrf52-error-004.md) | 错误码 | nRF52 | nRF52 错误码速查表：devicetree error / undefined node …（nRF52832 / nRF52810 · R01-004） |
| [r01-nrf52-error-005.md](./r01-nrf52-error-005.md) | 错误码 | nRF52 | nRF52 错误码速查表：west flash: Timeout / Failed to fl…（nRF52840-DK (PCA10056) · R01-005） |
| [r01-nrf52-error-006.md](./r01-nrf52-error-006.md) | 错误码 | nRF52 | nRF52 错误码速查表：UARTE 收不到数据/乱码（nRF52840 Dongle (PCA10059) · R01-006） |
| [r01-nrf52-error-007.md](./r01-nrf52-error-007.md) | 错误码 | nRF52 | nRF52 错误码速查表：UARTE 收不到数据/乱码（nRF52-DK (PCA10040) · R01-007） |
| [r01-nrf52-error-008.md](./r01-nrf52-error-008.md) | 错误码 | nRF52 | nRF52 错误码速查表：UARTE 收不到数据/乱码（nRF52832 / nRF52810 · R01-008） |
| [r01-nrf52-error-009.md](./r01-nrf52-error-009.md) | 错误码 | nRF52 | nRF52 错误码速查表：CONFIG_xxx not defined / Kconfig w…（nRF52840-DK (PCA10056) · R01-009） |
| [r01-nrf52-error-010.md](./r01-nrf52-error-010.md) | 错误码 | nRF52 | nRF52 错误码速查表：TWIM error -5 (EIO) / I2C NACK / 通…（nRF52840 Dongle (PCA10059) · R01-010） |
| [r01-nrf52-error-011.md](./r01-nrf52-error-011.md) | 错误码 | nRF52 | nRF52 错误码速查表：CONFIG_xxx not defined / Kconfig w…（nRF52-DK (PCA10040) · R01-011） |
| [r01-nrf52-error-012.md](./r01-nrf52-error-012.md) | 错误码 | nRF52 | nRF52 错误码速查表：Guru Meditation / Zephyr fatal err…（nRF52832 / nRF52810 · R01-012） |
| [r01-nrf52-error-013.md](./r01-nrf52-error-013.md) | 错误码 | nRF52 | nRF52 错误码速查表：SPIM/SPIS 无时钟/数据错位（nRF52840-DK (PCA10056) · R01-013） |
| [r01-nrf52-error-014.md](./r01-nrf52-error-014.md) | 错误码 | nRF52 | nRF52 错误码速查表：功耗过高（睡眠电流 mA 级而非 µA）（nRF52840 Dongle (PCA10059) · R01-014） |
| [r01-nrf52-error-015.md](./r01-nrf52-error-015.md) | 错误码 | nRF52 | nRF52 错误码速查表：UARTE 收不到数据/乱码（nRF52-DK (PCA10040) · R01-015） |
| [r01-nrf52-periph-001.md](./r01-nrf52-periph-001.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：GPIO（nRF52840-DK (PCA10056) · R01-001） |
| [r01-nrf52-periph-002.md](./r01-nrf52-periph-002.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：GPIO（nRF52840 Dongle (PCA10059) · R01-002） |
| [r01-nrf52-periph-003.md](./r01-nrf52-periph-003.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：RTC（nRF52-DK (PCA10040) · R01-003） |
| [r01-nrf52-periph-004.md](./r01-nrf52-periph-004.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：SAADC（nRF52832 / nRF52810 · R01-004） |
| [r01-nrf52-periph-005.md](./r01-nrf52-periph-005.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：RTC（nRF52840-DK (PCA10056) · R01-005） |
| [r01-nrf52-periph-006.md](./r01-nrf52-periph-006.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：AES / AAR / CCM / ECB / RNG（nRF52840 Dongle (PCA10059) · R01-006） |
| [r01-nrf52-periph-007.md](./r01-nrf52-periph-007.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF52-DK (PCA10040) · R01-007） |
| [r01-nrf52-periph-008.md](./r01-nrf52-periph-008.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：EGU / 中断（nRF52832 / nRF52810 · R01-008） |
| [r01-nrf52-periph-009.md](./r01-nrf52-periph-009.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：TIMER（nRF52840-DK (PCA10056) · R01-009） |
| [r01-nrf52-periph-010.md](./r01-nrf52-periph-010.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：GPIO（nRF52840 Dongle (PCA10059) · R01-010） |
| [r01-nrf52-periph-011.md](./r01-nrf52-periph-011.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：RADIO / 无线协议（nRF52-DK (PCA10040) · R01-011） |
| [r01-nrf52-periph-012.md](./r01-nrf52-periph-012.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：TIMER（nRF52832 / nRF52810 · R01-012） |
| [r01-nrf52-periph-013.md](./r01-nrf52-periph-013.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF52840-DK (PCA10056) · R01-013） |
| [r01-nrf52-periph-014.md](./r01-nrf52-periph-014.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：POWER / 低功耗（nRF52840 Dongle (PCA10059) · R01-014） |
| [r01-nrf52-periph-015.md](./r01-nrf52-periph-015.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF52-DK (PCA10040) · R01-015） |
| [r01-nrf52-periph-016.md](./r01-nrf52-periph-016.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：PWM（按型号）（nRF52832 / nRF52810 · R01-016） |
| [r01-nrf52-periph-017.md](./r01-nrf52-periph-017.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF52840-DK (PCA10056) · R01-017） |
| [r01-nrf52-periph-018.md](./r01-nrf52-periph-018.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：TWIM / TWIS（nRF52840 Dongle (PCA10059) · R01-018） |
| [r01-nrf52-periph-019.md](./r01-nrf52-periph-019.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：GPIO（nRF52-DK (PCA10040) · R01-019） |
| [r01-nrf52-periph-020.md](./r01-nrf52-periph-020.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：RTC（nRF52832 / nRF52810 · R01-020） |
| [r01-nrf52-periph-021.md](./r01-nrf52-periph-021.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF52840-DK (PCA10056) · R01-021） |
| [r01-nrf52-periph-022.md](./r01-nrf52-periph-022.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：PPI / DPPIC（nRF52840 Dongle (PCA10059) · R01-022） |
| [r01-nrf52-periph-023.md](./r01-nrf52-periph-023.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：UARTE（EasyDMA）（nRF52-DK (PCA10040) · R01-023） |
| [r01-nrf52-periph-024.md](./r01-nrf52-periph-024.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：看门狗 WDT（nRF52832 / nRF52810 · R01-024） |
| [r01-nrf52-periph-025.md](./r01-nrf52-periph-025.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：CLOCK（nRF52840-DK (PCA10056) · R01-025） |
| [r01-nrf52-periph-026.md](./r01-nrf52-periph-026.md) | 外设/寄存器 | nRF52 | nRF52 外设/寄存器速查表：PWM（按型号）（nRF52840 Dongle (PCA10059) · R01-026） |
| [r01-nrf52-pinout-001.md](./r01-nrf52-pinout-001.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.19（nRF52840-DK (PCA10056) · R01-001） |
| [r01-nrf52-pinout-002.md](./r01-nrf52-pinout-002.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.20（nRF52840 Dongle (PCA10059) · R01-002） |
| [r01-nrf52-pinout-003.md](./r01-nrf52-pinout-003.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.10（nRF52-DK (PCA10040) · R01-003） |
| [r01-nrf52-pinout-004.md](./r01-nrf52-pinout-004.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：Flash/PSRAM/存储占用（nRF52）（nRF52832 / nRF52810 · R01-004） |
| [r01-nrf52-pinout-005.md](./r01-nrf52-pinout-005.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.20（nRF52840-DK (PCA10056) · R01-005） |
| [r01-nrf52-pinout-006.md](./r01-nrf52-pinout-006.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.07（nRF52840 Dongle (PCA10059) · R01-006） |
| [r01-nrf52-pinout-007.md](./r01-nrf52-pinout-007.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.11（nRF52-DK (PCA10040) · R01-007） |
| [r01-nrf52-pinout-008.md](./r01-nrf52-pinout-008.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.06（nRF52832 / nRF52810 · R01-008） |
| [r01-nrf52-pinout-009.md](./r01-nrf52-pinout-009.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.18（nRF52840-DK (PCA10056) · R01-009） |
| [r01-nrf52-pinout-010.md](./r01-nrf52-pinout-010.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：电气与驱动能力（nRF52）（nRF52840 Dongle (PCA10059) · R01-010） |
| [r01-nrf52-pinout-011.md](./r01-nrf52-pinout-011.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：引脚分配与 strapping 检查（nRF52）（nRF52-DK (PCA10040) · R01-011） |
| [r01-nrf52-pinout-012.md](./r01-nrf52-pinout-012.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.24（nRF52832 / nRF52810 · R01-012） |
| [r01-nrf52-pinout-013.md](./r01-nrf52-pinout-013.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：SWDIO / SWCLK / RESET（nRF52840-DK (PCA10056) · R01-013） |
| [r01-nrf52-pinout-014.md](./r01-nrf52-pinout-014.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：引脚分配与 strapping 检查（nRF52）（nRF52840 Dongle (PCA10059) · R01-014） |
| [r01-nrf52-pinout-015.md](./r01-nrf52-pinout-015.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P1.00–P1.15（nRF52-DK (PCA10040) · R01-015） |
| [r01-nrf52-pinout-016.md](./r01-nrf52-pinout-016.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：ADC/模拟输入（nRF52）（nRF52832 / nRF52810 · R01-016） |
| [r01-nrf52-pinout-017.md](./r01-nrf52-pinout-017.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：SWDIO / SWCLK / RESET（nRF52840-DK (PCA10056) · R01-017） |
| [r01-nrf52-pinout-018.md](./r01-nrf52-pinout-018.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：电气与驱动能力（nRF52）（nRF52840 Dongle (PCA10059) · R01-018） |
| [r01-nrf52-pinout-019.md](./r01-nrf52-pinout-019.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.23（nRF52-DK (PCA10040) · R01-019） |
| [r01-nrf52-pinout-020.md](./r01-nrf52-pinout-020.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.06（nRF52832 / nRF52810 · R01-020） |
| [r01-nrf52-pinout-021.md](./r01-nrf52-pinout-021.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.19（nRF52840-DK (PCA10056) · R01-021） |
| [r01-nrf52-pinout-022.md](./r01-nrf52-pinout-022.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：引脚分配与 strapping 检查（nRF52）（nRF52840 Dongle (PCA10059) · R01-022） |
| [r01-nrf52-pinout-023.md](./r01-nrf52-pinout-023.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.13（nRF52-DK (PCA10040) · R01-023） |
| [r01-nrf52-pinout-024.md](./r01-nrf52-pinout-024.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.08（nRF52832 / nRF52810 · R01-024） |
| [r01-nrf52-pinout-025.md](./r01-nrf52-pinout-025.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.07（nRF52840-DK (PCA10056) · R01-025） |
| [r01-nrf52-pinout-026.md](./r01-nrf52-pinout-026.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：P0.24（nRF52840 Dongle (PCA10059) · R01-026） |
| [r01-nrf52-pinout-027.md](./r01-nrf52-pinout-027.md) | 引脚映射 | nRF52 | nRF52 引脚映射速查表：ADC/模拟输入（nRF52）（nRF52-DK (PCA10040) · R01-027） |
| [r01-nrf52-porting-001.md](./r01-nrf52-porting-001.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：GPIO 与引脚映射（nRF52840-DK (PCA10056) · R01-001） |
| [r01-nrf52-porting-002.md](./r01-nrf52-porting-002.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF52840 Dongle (PCA10059) · R01-002） |
| [r01-nrf52-porting-003.md](./r01-nrf52-porting-003.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 STM32F4：UART/I2C/SPI 外设（nRF52-DK (PCA10040) · R01-003） |
| [r01-nrf52-porting-004.md](./r01-nrf52-porting-004.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：中断与定时器（nRF52832 / nRF52810 · R01-004） |
| [r01-nrf52-porting-005.md](./r01-nrf52-porting-005.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 nRF5340：ADC/PWM 模拟外设（nRF52840-DK (PCA10056) · R01-005） |
| [r01-nrf52-porting-006.md](./r01-nrf52-porting-006.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：DMA 与缓冲（nRF52840 Dongle (PCA10059) · R01-006） |
| [r01-nrf52-porting-007.md](./r01-nrf52-porting-007.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：低功耗与唤醒（nRF52-DK (PCA10040) · R01-007） |
| [r01-nrf52-porting-008.md](./r01-nrf52-porting-008.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：存储/NVS 与掉电保护（nRF52832 / nRF52810 · R01-008） |
| [r01-nrf52-porting-009.md](./r01-nrf52-porting-009.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 STM32F4：工具链与烧录（nRF52840-DK (PCA10056) · R01-009） |
| [r01-nrf52-porting-010.md](./r01-nrf52-porting-010.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：调试/日志与错误码（nRF52840 Dongle (PCA10059) · R01-010） |
| [r01-nrf52-porting-011.md](./r01-nrf52-porting-011.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 nRF5340：回归验证清单（nRF52-DK (PCA10040) · R01-011） |
| [r01-nrf52-porting-012.md](./r01-nrf52-porting-012.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：量产与恢复路径（nRF52832 / nRF52810 · R01-012） |
| [r01-nrf52-porting-013.md](./r01-nrf52-porting-013.md) | 移植/验证 | nRF52 | nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：GPIO 与引脚映射（nRF52840-DK (PCA10056) · R01-013） |
| [r01-nrf52-toolchain-001.md](./r01-nrf52-toolchain-001.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：板卡列表（nRF52840-DK (PCA10056) · R01-001） |
| [r01-nrf52-toolchain-002.md](./r01-nrf52-toolchain-002.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：nRF5 SDK（仅 nRF52 旧工程）（nRF52840 Dongle (PCA10059) · R01-002） |
| [r01-nrf52-toolchain-003.md](./r01-nrf52-toolchain-003.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：系统/工具链清理（nRF52-DK (PCA10040) · R01-003） |
| [r01-nrf52-toolchain-004.md](./r01-nrf52-toolchain-004.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：运行/复位/RTT（nRF52832 / nRF52810 · R01-004） |
| [r01-nrf52-toolchain-005.md](./r01-nrf52-toolchain-005.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：Zephyr 配置检查（nRF52840-DK (PCA10056) · R01-005） |
| [r01-nrf52-toolchain-006.md](./r01-nrf52-toolchain-006.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：J-Link 命令（nRF52840 Dongle (PCA10059) · R01-006） |
| [r01-nrf52-toolchain-007.md](./r01-nrf52-toolchain-007.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：网络核构建（nRF5340）（nRF52-DK (PCA10040) · R01-007） |
| [r01-nrf52-toolchain-008.md](./r01-nrf52-toolchain-008.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：功耗测量/PPK2（nRF52832 / nRF52810 · R01-008） |
| [r01-nrf52-toolchain-009.md](./r01-nrf52-toolchain-009.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：运行/复位/RTT（nRF52840-DK (PCA10056) · R01-009） |
| [r01-nrf52-toolchain-010.md](./r01-nrf52-toolchain-010.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：Kconfig 片段导出（nRF52840 Dongle (PCA10059) · R01-010） |
| [r01-nrf52-toolchain-011.md](./r01-nrf52-toolchain-011.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：nrfjprog 擦除（nRF52-DK (PCA10040) · R01-011） |
| [r01-nrf52-toolchain-012.md](./r01-nrf52-toolchain-012.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：运行/复位/RTT（nRF52832 / nRF52810 · R01-012） |
| [r01-nrf52-toolchain-013.md](./r01-nrf52-toolchain-013.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：J-Link 命令（nRF52840-DK (PCA10056) · R01-013） |
| [r01-nrf52-toolchain-014.md](./r01-nrf52-toolchain-014.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：运行/复位/RTT（nRF52840 Dongle (PCA10059) · R01-014） |
| [r01-nrf52-toolchain-015.md](./r01-nrf52-toolchain-015.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：nrfjprog 恢复（nRF52-DK (PCA10040) · R01-015） |
| [r01-nrf52-toolchain-016.md](./r01-nrf52-toolchain-016.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：系统/工具链清理（nRF52832 / nRF52810 · R01-016） |
| [r01-nrf52-toolchain-017.md](./r01-nrf52-toolchain-017.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：网络核构建（nRF5340）（nRF52840-DK (PCA10056) · R01-017） |
| [r01-nrf52-toolchain-018.md](./r01-nrf52-toolchain-018.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：运行/复位/RTT（nRF52840 Dongle (PCA10059) · R01-018） |
| [r01-nrf52-toolchain-019.md](./r01-nrf52-toolchain-019.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：构建（board target）（nRF52-DK (PCA10040) · R01-019） |
| [r01-nrf52-toolchain-020.md](./r01-nrf52-toolchain-020.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：初始化 NCS 工作区（nRF52832 / nRF52810 · R01-020） |
| [r01-nrf52-toolchain-021.md](./r01-nrf52-toolchain-021.md) | 工具链命令 | nRF52 | nRF52 工具链命令速查表：Zephyr 配置检查（nRF52840-DK (PCA10056) · R01-021） |
| [r01-nrf52-wiring-001.md](./r01-nrf52-wiring-001.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：GPS NEO-6M（nRF52840-DK (PCA10056) · R01-001） |
| [r01-nrf52-wiring-002.md](./r01-nrf52-wiring-002.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：microSD（SPI）（nRF52840 Dongle (PCA10059) · R01-002） |
| [r01-nrf52-wiring-003.md](./r01-nrf52-wiring-003.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：MPU6050（nRF52-DK (PCA10040) · R01-003） |
| [r01-nrf52-wiring-004.md](./r01-nrf52-wiring-004.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：SX1278 LoRa（nRF52832 / nRF52810 · R01-004） |
| [r01-nrf52-wiring-005.md](./r01-nrf52-wiring-005.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：NRF24L01+（nRF52840-DK (PCA10056) · R01-005） |
| [r01-nrf52-wiring-006.md](./r01-nrf52-wiring-006.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：旋转编码器/按键（nRF52840 Dongle (PCA10059) · R01-006） |
| [r01-nrf52-wiring-007.md](./r01-nrf52-wiring-007.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：WS2812B 灯带（nRF52-DK (PCA10040) · R01-007） |
| [r01-nrf52-wiring-008.md](./r01-nrf52-wiring-008.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：HC-SR04（nRF52832 / nRF52810 · R01-008） |
| [r01-nrf52-wiring-009.md](./r01-nrf52-wiring-009.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：NFC 天线/标签（nRF52840-DK (PCA10056) · R01-009） |
| [r01-nrf52-wiring-010.md](./r01-nrf52-wiring-010.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：WS2812B 灯带（nRF52840 Dongle (PCA10059) · R01-010） |
| [r01-nrf52-wiring-011.md](./r01-nrf52-wiring-011.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：SG90/MG996R 舵机（nRF52-DK (PCA10040) · R01-011） |
| [r01-nrf52-wiring-012.md](./r01-nrf52-wiring-012.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：DHT22/DHT11（nRF52832 / nRF52810 · R01-012） |
| [r01-nrf52-wiring-013.md](./r01-nrf52-wiring-013.md) | 模块接线 | nRF52 | nRF52 模块接线速查表：MAX485 RS485（nRF52840-DK (PCA10056) · R01-013） |
| [r01-nrf53-api-001.md](./r01-nrf53-api-001.md) | API 对照 | nRF5340 | nRF5340 API 对照速查表：PPI/事件联动（nRF5340-DK (PCA10095) · R01-001） |
| [r01-nrf53-api-002.md](./r01-nrf53-api-002.md) | API 对照 | nRF5340 | nRF5340 API 对照速查表：掉电检测/复位（nRF5340 Audio DK · R01-002） |
| [r01-nrf53-api-003.md](./r01-nrf53-api-003.md) | API 对照 | nRF5340 | nRF5340 API 对照速查表：PWM 输出（nRF5340 SoC (QKAA) · R01-003） |
| [r01-nrf53-api-004.md](./r01-nrf53-api-004.md) | API 对照 | nRF5340 | nRF5340 API 对照速查表：SAADC 采样（nRF5340-DK (PCA10095) · R01-004） |
| [r01-nrf53-api-005.md](./r01-nrf53-api-005.md) | API 对照 | nRF5340 | nRF5340 API 对照速查表：Timer/定时任务（nRF5340 Audio DK · R01-005） |
| [r01-nrf53-api-006.md](./r01-nrf53-api-006.md) | API 对照 | nRF5340 | nRF5340 API 对照速查表：PPI/事件联动（nRF5340 SoC (QKAA) · R01-006） |
| [r01-nrf53-error-001.md](./r01-nrf53-error-001.md) | 错误码 | nRF5340 | nRF5340 错误码速查表：UARTE 收不到数据/乱码（nRF5340-DK (PCA10095) · R01-001） |
| [r01-nrf53-error-002.md](./r01-nrf53-error-002.md) | 错误码 | nRF5340 | nRF5340 错误码速查表：RTC/TIMER 中断不触发/周期不对（nRF5340 Audio DK · R01-002） |
| [r01-nrf53-error-003.md](./r01-nrf53-error-003.md) | 错误码 | nRF5340 | nRF5340 错误码速查表：Guru Meditation / Zephyr fatal err…（nRF5340 SoC (QKAA) · R01-003） |
| [r01-nrf53-error-004.md](./r01-nrf53-error-004.md) | 错误码 | nRF5340 | nRF5340 错误码速查表：SAADC 读数为 0/异常（nRF5340-DK (PCA10095) · R01-004） |
| [r01-nrf53-error-005.md](./r01-nrf53-error-005.md) | 错误码 | nRF5340 | nRF5340 错误码速查表：SAADC 读数为 0/异常（nRF5340 Audio DK · R01-005） |
| [r01-nrf53-error-006.md](./r01-nrf53-error-006.md) | 错误码 | nRF5340 | nRF5340 错误码速查表：west flash: Timeout / Failed to fl…（nRF5340 SoC (QKAA) · R01-006） |
| [r01-nrf53-periph-001.md](./r01-nrf53-periph-001.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：EGU / 中断（nRF5340-DK (PCA10095) · R01-001） |
| [r01-nrf53-periph-002.md](./r01-nrf53-periph-002.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：PPI / DPPIC（nRF5340 Audio DK · R01-002） |
| [r01-nrf53-periph-003.md](./r01-nrf53-periph-003.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：PPI / DPPIC（nRF5340 SoC (QKAA) · R01-003） |
| [r01-nrf53-periph-004.md](./r01-nrf53-periph-004.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：TIMER（nRF5340-DK (PCA10095) · R01-004） |
| [r01-nrf53-periph-005.md](./r01-nrf53-periph-005.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：时钟管理（nRF5340 Audio DK · R01-005） |
| [r01-nrf53-periph-006.md](./r01-nrf53-periph-006.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：RTC（nRF5340 SoC (QKAA) · R01-006） |
| [r01-nrf53-periph-007.md](./r01-nrf53-periph-007.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF5340-DK (PCA10095) · R01-007） |
| [r01-nrf53-periph-008.md](./r01-nrf53-periph-008.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：时钟管理（nRF5340 Audio DK · R01-008） |
| [r01-nrf53-periph-009.md](./r01-nrf53-periph-009.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：TIMER / RTC（nRF5340 SoC (QKAA) · R01-009） |
| [r01-nrf53-periph-010.md](./r01-nrf53-periph-010.md) | 外设/寄存器 | nRF5340 | nRF5340 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF5340-DK (PCA10095) · R01-010） |
| [r01-nrf53-pinout-001.md](./r01-nrf53-pinout-001.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340-DK (PCA10095) · R01-001） |
| [r01-nrf53-pinout-002.md](./r01-nrf53-pinout-002.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：P1.08–P1.15（nRF5340 Audio DK · R01-002） |
| [r01-nrf53-pinout-003.md](./r01-nrf53-pinout-003.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340 SoC (QKAA) · R01-003） |
| [r01-nrf53-pinout-004.md](./r01-nrf53-pinout-004.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：P0.28–P0.31（nRF5340-DK (PCA10095) · R01-004） |
| [r01-nrf53-pinout-005.md](./r01-nrf53-pinout-005.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：低功耗/唤醒（nRF5340）（nRF5340 Audio DK · R01-005） |
| [r01-nrf53-pinout-006.md](./r01-nrf53-pinout-006.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：P0.00–P0.07（nRF5340 SoC (QKAA) · R01-006） |
| [r01-nrf53-pinout-007.md](./r01-nrf53-pinout-007.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：P0.11 / P0.12 / P0.24 / P0.25（nRF5340-DK (PCA10095) · R01-007） |
| [r01-nrf53-pinout-008.md](./r01-nrf53-pinout-008.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340 Audio DK · R01-008） |
| [r01-nrf53-pinout-009.md](./r01-nrf53-pinout-009.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：P0.13–P0.16（nRF5340 SoC (QKAA) · R01-009） |
| [r01-nrf53-pinout-010.md](./r01-nrf53-pinout-010.md) | 引脚映射 | nRF5340 | nRF5340 引脚映射速查表：P0.11 / P0.12 / P0.24 / P0.25（nRF5340-DK (PCA10095) · R01-010） |
| [r01-nrf53-porting-001.md](./r01-nrf53-porting-001.md) | 移植/验证 | nRF5340 | nRF5340 移植/验证速查表：从 nRF5340 迁到 nRF54：GPIO 与引脚映射（nRF5340-DK (PCA10095) · R01-001） |
| [r01-nrf53-porting-002.md](./r01-nrf53-porting-002.md) | 移植/验证 | nRF5340 | nRF5340 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF5340 Audio DK · R01-002） |
| [r01-nrf53-porting-003.md](./r01-nrf53-porting-003.md) | 移植/验证 | nRF5340 | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340：UART/I2C/SPI 外设（nRF5340 SoC (QKAA) · R01-003） |
| [r01-nrf53-porting-004.md](./r01-nrf53-porting-004.md) | 移植/验证 | nRF5340 | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF54：中断与定时器（nRF5340-DK (PCA10095) · R01-004） |
| [r01-nrf53-porting-005.md](./r01-nrf53-porting-005.md) | 移植/验证 | nRF5340 | nRF5340 移植/验证速查表：从 nRF5340 迁到 nRF54：ADC/PWM 模拟外设（nRF5340 Audio DK · R01-005） |
| [r01-nrf53-toolchain-001.md](./r01-nrf53-toolchain-001.md) | 工具链命令 | nRF5340 | nRF5340 工具链命令速查表：配置菜单（nRF5340-DK (PCA10095) · R01-001） |
| [r01-nrf53-toolchain-002.md](./r01-nrf53-toolchain-002.md) | 工具链命令 | nRF5340 | nRF5340 工具链命令速查表：网络核构建（nRF5340）（nRF5340 Audio DK · R01-002） |
| [r01-nrf53-toolchain-003.md](./r01-nrf53-toolchain-003.md) | 工具链命令 | nRF5340 | nRF5340 工具链命令速查表：功耗测量/PPK2（nRF5340 SoC (QKAA) · R01-003） |
| [r01-nrf53-toolchain-004.md](./r01-nrf53-toolchain-004.md) | 工具链命令 | nRF5340 | nRF5340 工具链命令速查表：运行/复位/RTT（nRF5340-DK (PCA10095) · R01-004） |
| [r01-nrf53-toolchain-005.md](./r01-nrf53-toolchain-005.md) | 工具链命令 | nRF5340 | nRF5340 工具链命令速查表：调试（nRF5340 Audio DK · R01-005） |
| [r01-nrf53-toolchain-006.md](./r01-nrf53-toolchain-006.md) | 工具链命令 | nRF5340 | nRF5340 工具链命令速查表：APPROTECT 恢复（nRF5340 SoC (QKAA) · R01-006） |
| [r01-nrf53-toolchain-007.md](./r01-nrf53-toolchain-007.md) | 工具链命令 | nRF5340 | nRF5340 工具链命令速查表：双核 DFU 包（nRF5340-DK (PCA10095) · R01-007） |
| [r01-nrf53-toolchain-008.md](./r01-nrf53-toolchain-008.md) | 工具链命令 | nRF5340 | nRF5340 工具链命令速查表：板卡列表（nRF5340 Audio DK · R01-008） |
| [r01-nrf53-wiring-001.md](./r01-nrf53-wiring-001.md) | 模块接线 | nRF5340 | nRF5340 模块接线速查表：SX1278 LoRa（nRF5340-DK (PCA10095) · R01-001） |
| [r01-nrf53-wiring-002.md](./r01-nrf53-wiring-002.md) | 模块接线 | nRF5340 | nRF5340 模块接线速查表：SG90/MG996R 舵机（nRF5340 Audio DK · R01-002） |
| [r01-nrf53-wiring-003.md](./r01-nrf53-wiring-003.md) | 模块接线 | nRF5340 | nRF5340 模块接线速查表：HX711 称重（nRF5340 SoC (QKAA) · R01-003） |
| [r01-nrf53-wiring-004.md](./r01-nrf53-wiring-004.md) | 模块接线 | nRF5340 | nRF5340 模块接线速查表：BME280/BMP280（nRF5340-DK (PCA10095) · R01-004） |
| [r01-nrf53-wiring-005.md](./r01-nrf53-wiring-005.md) | 模块接线 | nRF5340 | nRF5340 模块接线速查表：继电器模块（nRF5340 Audio DK · R01-005） |
| [r01-nrf54-api-001.md](./r01-nrf54-api-001.md) | API 对照 | nRF54 | nRF54 API 对照速查表：BLE 自定义 GATT（nRF54L15-DK (PCA10156) · R01-001） |
| [r01-nrf54-api-002.md](./r01-nrf54-api-002.md) | API 对照 | nRF54 | nRF54 API 对照速查表：线程/调度（nRF54L15 · R01-002） |
| [r01-nrf54-api-003.md](./r01-nrf54-api-003.md) | API 对照 | nRF54 | nRF54 API 对照速查表：GPIO 输入/中断（nRF54L05 · R01-003） |
| [r01-nrf54-api-004.md](./r01-nrf54-api-004.md) | API 对照 | nRF54 | nRF54 API 对照速查表：BLE 广播/连接（nRF54H20 · R01-004） |
| [r01-nrf54-api-005.md](./r01-nrf54-api-005.md) | API 对照 | nRF54 | nRF54 API 对照速查表：BLE 自定义 GATT（nRF54L15-DK (PCA10156) · R01-005） |
| [r01-nrf54-error-001.md](./r01-nrf54-error-001.md) | 错误码 | nRF54 | nRF54 错误码速查表：west flash: Timeout / Failed to fl…（nRF54L15-DK (PCA10156) · R01-001） |
| [r01-nrf54-error-002.md](./r01-nrf54-error-002.md) | 错误码 | nRF54 | nRF54 错误码速查表：DFU/OTA 更新失败（nRF54L15 · R01-002） |
| [r01-nrf54-error-003.md](./r01-nrf54-error-003.md) | 错误码 | nRF54 | nRF54 错误码速查表：Guru Meditation / Zephyr fatal err…（nRF54L05 · R01-003） |
| [r01-nrf54-error-004.md](./r01-nrf54-error-004.md) | 错误码 | nRF54 | nRF54 错误码速查表：功耗过高（睡眠电流 mA 级而非 µA）（nRF54H20 · R01-004） |
| [r01-nrf54-error-005.md](./r01-nrf54-error-005.md) | 错误码 | nRF54 | nRF54 错误码速查表：Zephyr 设备树改了不生效 / 外设 probe 失败（nRF54L15-DK (PCA10156) · R01-005） |
| [r01-nrf54-periph-001.md](./r01-nrf54-periph-001.md) | 外设/寄存器 | nRF54 | nRF54 外设/寄存器速查表：EasyDMA 外设（nRF54L15-DK (PCA10156) · R01-001） |
| [r01-nrf54-periph-002.md](./r01-nrf54-periph-002.md) | 外设/寄存器 | nRF54 | nRF54 外设/寄存器速查表：AES / AAR / CCM / ECB / RNG（nRF54L15 · R01-002） |
| [r01-nrf54-periph-003.md](./r01-nrf54-periph-003.md) | 外设/寄存器 | nRF54 | nRF54 外设/寄存器速查表：EGU / 中断（nRF54L05 · R01-003） |
| [r01-nrf54-periph-004.md](./r01-nrf54-periph-004.md) | 外设/寄存器 | nRF54 | nRF54 外设/寄存器速查表：POWER / 低功耗（nRF54H20 · R01-004） |
| [r01-nrf54-periph-005.md](./r01-nrf54-periph-005.md) | 外设/寄存器 | nRF54 | nRF54 外设/寄存器速查表：TIMER / RTC（nRF54L15-DK (PCA10156) · R01-005） |
| [r01-nrf54-periph-006.md](./r01-nrf54-periph-006.md) | 外设/寄存器 | nRF54 | nRF54 外设/寄存器速查表：时钟管理（nRF54L15 · R01-006） |
| [r01-nrf54-periph-007.md](./r01-nrf54-periph-007.md) | 外设/寄存器 | nRF54 | nRF54 外设/寄存器速查表：TIMER / RTC（nRF54L05 · R01-007） |
| [r01-nrf54-periph-008.md](./r01-nrf54-periph-008.md) | 外设/寄存器 | nRF54 | nRF54 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF54H20 · R01-008） |
| [r01-nrf54-pinout-001.md](./r01-nrf54-pinout-001.md) | 引脚映射 | nRF54 | nRF54 引脚映射速查表：NFC / RF（nRF54L15-DK (PCA10156) · R01-001） |
| [r01-nrf54-pinout-002.md](./r01-nrf54-pinout-002.md) | 引脚映射 | nRF54 | nRF54 引脚映射速查表：P1.26–P1.31（nRF54L15 · R01-002） |
| [r01-nrf54-pinout-003.md](./r01-nrf54-pinout-003.md) | 引脚映射 | nRF54 | nRF54 引脚映射速查表：电源与去耦（nRF54）（nRF54L05 · R01-003） |
| [r01-nrf54-pinout-004.md](./r01-nrf54-pinout-004.md) | 引脚映射 | nRF54 | nRF54 引脚映射速查表：P1.06 / P1.07（nRF54H20 · R01-004） |
| [r01-nrf54-pinout-005.md](./r01-nrf54-pinout-005.md) | 引脚映射 | nRF54 | nRF54 引脚映射速查表：SAADC AIN0–AINx（nRF54L15-DK (PCA10156) · R01-005） |
| [r01-nrf54-pinout-006.md](./r01-nrf54-pinout-006.md) | 引脚映射 | nRF54 | nRF54 引脚映射速查表：调试 SWD / RESET（nRF54L15 · R01-006） |
| [r01-nrf54-pinout-007.md](./r01-nrf54-pinout-007.md) | 引脚映射 | nRF54 | nRF54 引脚映射速查表：电气与驱动能力（nRF54）（nRF54L05 · R01-007） |
| [r01-nrf54-pinout-008.md](./r01-nrf54-pinout-008.md) | 引脚映射 | nRF54 | nRF54 引脚映射速查表：P1.00–P1.03（nRF54H20 · R01-008） |
| [r01-nrf54-porting-001.md](./r01-nrf54-porting-001.md) | 移植/验证 | nRF54 | nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54：GPIO 与引脚映射（nRF54L15-DK (PCA10156) · R01-001） |
| [r01-nrf54-porting-002.md](./r01-nrf54-porting-002.md) | 移植/验证 | nRF54 | nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF54L15 · R01-002） |
| [r01-nrf54-porting-003.md](./r01-nrf54-porting-003.md) | 移植/验证 | nRF54 | nRF54 移植/验证速查表：从 nRF52 迁到 nRF54：UART/I2C/SPI 外设（nRF54L05 · R01-003） |
| [r01-nrf54-porting-004.md](./r01-nrf54-porting-004.md) | 移植/验证 | nRF54 | nRF54 移植/验证速查表：从 nRF52 迁到 nRF54：中断与定时器（nRF54H20 · R01-004） |
| [r01-nrf54-toolchain-001.md](./r01-nrf54-toolchain-001.md) | 工具链命令 | nRF54 | nRF54 工具链命令速查表：烧录（nRF54L15-DK (PCA10156) · R01-001） |
| [r01-nrf54-toolchain-002.md](./r01-nrf54-toolchain-002.md) | 工具链命令 | nRF54 | nRF54 工具链命令速查表：nrfjprog 恢复（nRF54L15 · R01-002） |
| [r01-nrf54-toolchain-003.md](./r01-nrf54-toolchain-003.md) | 工具链命令 | nRF54 | nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L05 · R01-003） |
| [r01-nrf54-toolchain-004.md](./r01-nrf54-toolchain-004.md) | 工具链命令 | nRF54 | nRF54 工具链命令速查表：系统/工具链清理（nRF54H20 · R01-004） |
| [r01-nrf54-toolchain-005.md](./r01-nrf54-toolchain-005.md) | 工具链命令 | nRF54 | nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L15-DK (PCA10156) · R01-005） |
| [r01-nrf54-toolchain-006.md](./r01-nrf54-toolchain-006.md) | 工具链命令 | nRF54 | nRF54 工具链命令速查表：Zephyr 环境导出（nRF54L15 · R01-006） |
| [r01-nrf54-wiring-001.md](./r01-nrf54-wiring-001.md) | 模块接线 | nRF54 | nRF54 模块接线速查表：DHT22/DHT11（nRF54L15-DK (PCA10156) · R01-001） |
| [r01-nrf54-wiring-002.md](./r01-nrf54-wiring-002.md) | 模块接线 | nRF54 | nRF54 模块接线速查表：I2C OLED SSD1306（nRF54L15 · R01-002） |
| [r01-nrf54-wiring-003.md](./r01-nrf54-wiring-003.md) | 模块接线 | nRF54 | nRF54 模块接线速查表：NRF24L01+（nRF54L05 · R01-003） |
| [r01-nrf54-wiring-004.md](./r01-nrf54-wiring-004.md) | 模块接线 | nRF54 | nRF54 模块接线速查表：SG90/MG996R 舵机（nRF54H20 · R01-004） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 250 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 4 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| nrf52 | 130 | 引脚映射 27、外设/寄存器 26、模块接线 13、工具链命令 21、错误码 15、API 对照 15、移植/验证 13 |
| nrf53 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |
| nrf54 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 4、工具链命令 6、错误码 5、API 对照 5、移植/验证 4 |
| nrf-cross | 30 | 引脚映射 5、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-nrf-cross-pinout-001.md](./r02-nrf-cross-pinout-001.md) | 引脚映射 | nrf-cross | GPIO 输入输出与上下拉 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：GPIO 输入输出与上下拉（nRF52 ↔ nRF5340 · R02-001） |
| [r02-nrf-cross-pinout-002.md](./r02-nrf-cross-pinout-002.md) | 引脚映射 | nrf-cross | 中断引脚与边沿触发映射 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：中断引脚与边沿触发映射（nRF52 ↔ nRF54 · R02-002） |
| [r02-nrf-cross-pinout-003.md](./r02-nrf-cross-pinout-003.md) | 引脚映射 | nrf-cross | 定时器通道与 PWM 输出引脚 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：定时器通道与 PWM 输出引脚（nRF5340 ↔ nRF54 · R02-003） |
| [r02-nrf-cross-pinout-004.md](./r02-nrf-cross-pinout-004.md) | 引脚映射 | nrf-cross | PIN_CNF 复用与调试引脚 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：PIN_CNF 复用与调试引脚（nRF52 ↔ nRF5340 · R02-004） |
| [r02-nrf-cross-pinout-005.md](./r02-nrf-cross-pinout-005.md) | 引脚映射 | nrf-cross | 低功耗唤醒引脚 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：低功耗唤醒引脚（nRF52 ↔ nRF54 · R02-005） |
| [r02-nrf-cross-periph-001.md](./r02-nrf-cross-periph-001.md) | 外设/寄存器 | nrf-cross | TIMER CC 与 GPIOTE 输出事件 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF5340 ↔ nRF54 · R02-001） |
| [r02-nrf-cross-periph-002.md](./r02-nrf-cross-periph-002.md) | 外设/寄存器 | nrf-cross | TIMER/GPIOTE 同步与停止边界 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF52 ↔ nRF5340 · R02-002） |
| [r02-nrf-cross-periph-003.md](./r02-nrf-cross-periph-003.md) | 外设/寄存器 | nrf-cross | 低功耗模式与唤醒寄存器 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：低功耗模式与唤醒寄存器（nRF52 ↔ nRF54 · R02-003） |
| [r02-nrf-cross-periph-004.md](./r02-nrf-cross-periph-004.md) | 外设/寄存器 | nrf-cross | WDT RREN/CRV/CONFIG 寄存器 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（nRF5340 ↔ nRF54 · R02-004） |
| [r02-nrf-cross-periph-005.md](./r02-nrf-cross-periph-005.md) | 外设/寄存器 | nrf-cross | 外设时钟使能与复位 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：外设时钟使能与复位（nRF52 ↔ nRF5340 · R02-005） |
| [r02-nrf-cross-periph-006.md](./r02-nrf-cross-periph-006.md) | 外设/寄存器 | nrf-cross | GPIO_PIN_CNF 与 PSEL 配置 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置（nRF52 ↔ nRF54 · R02-006） |
| [r02-nrf-cross-wiring-001.md](./r02-nrf-cross-wiring-001.md) | 模块接线 | nrf-cross | 光敏/LDR 与 ADC 分压 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：光敏/LDR 与 ADC 分压（nRF52 ↔ nRF54 · R02-001） |
| [r02-nrf-cross-wiring-002.md](./r02-nrf-cross-wiring-002.md) | 模块接线 | nrf-cross | 1-Wire DS18B20 温度传感器 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：1-Wire DS18B20 温度传感器（nRF5340 ↔ nRF54 · R02-002） |
| [r02-nrf-cross-wiring-003.md](./r02-nrf-cross-wiring-003.md) | 模块接线 | nrf-cross | 电机驱动 A4988/TB6612 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：电机驱动 A4988/TB6612（nRF52 ↔ nRF5340 · R02-003） |
| [r02-nrf-cross-toolchain-001.md](./r02-nrf-cross-toolchain-001.md) | 工具链命令 | nrf-cross | CMake/Kconfig 配置 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：CMake/Kconfig 配置（nRF52 ↔ nRF5340 · R02-001） |
| [r02-nrf-cross-toolchain-002.md](./r02-nrf-cross-toolchain-002.md) | 工具链命令 | nrf-cross | OpenOCD/GDB 脚本 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：OpenOCD/GDB 脚本（nRF52 ↔ nRF54 · R02-002） |
| [r02-nrf-cross-toolchain-003.md](./r02-nrf-cross-toolchain-003.md) | 工具链命令 | nrf-cross | USB/串口设备权限排查 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：USB/串口设备权限排查（nRF5340 ↔ nRF54 · R02-003） |
| [r02-nrf-cross-toolchain-004.md](./r02-nrf-cross-toolchain-004.md) | 工具链命令 | nrf-cross | 批量编译与复现构建 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：批量编译与复现构建（nRF52 ↔ nRF5340 · R02-004） |
| [r02-nrf-cross-toolchain-005.md](./r02-nrf-cross-toolchain-005.md) | 工具链命令 | nrf-cross | 迁移后的工具链切换 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：迁移后的工具链切换（nRF52 ↔ nRF54 · R02-005） |
| [r02-nrf-cross-error-001.md](./r02-nrf-cross-error-001.md) | 错误码 | nrf-cross | HardFault/崩溃与栈溢出 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：HardFault/崩溃与栈溢出（nRF5340 ↔ nRF54 · R02-001） |
| [r02-nrf-cross-error-002.md](./r02-nrf-cross-error-002.md) | 错误码 | nrf-cross | GPIO 输出无效/引脚占用 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：GPIO 输出无效/引脚占用（nRF52 ↔ nRF5340 · R02-002） |
| [r02-nrf-cross-error-003.md](./r02-nrf-cross-error-003.md) | 错误码 | nrf-cross | 中断不进与中断风暴 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 错误码速查表：中断不进与中断风暴（nRF52 ↔ nRF54 · R02-003） |
| [r02-nrf-cross-error-004.md](./r02-nrf-cross-error-004.md) | 错误码 | nrf-cross | 定时器/PWM 无输出 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：定时器/PWM 无输出（nRF5340 ↔ nRF54 · R02-004） |
| [r02-nrf-cross-api-001.md](./r02-nrf-cross-api-001.md) | API 对照 | nrf-cross | 低功耗进入与唤醒 API | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：低功耗进入与唤醒 API（nRF52 ↔ nRF54 · R02-001） |
| [r02-nrf-cross-api-002.md](./r02-nrf-cross-api-002.md) | API 对照 | nrf-cross | 看门狗 API | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 API 对照速查表：看门狗 API（nRF5340 ↔ nRF54 · R02-002） |
| [r02-nrf-cross-api-003.md](./r02-nrf-cross-api-003.md) | API 对照 | nrf-cross | RTC/低功耗定时 API | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：RTC/低功耗定时 API（nRF52 ↔ nRF5340 · R02-003） |
| [r02-nrf-cross-api-004.md](./r02-nrf-cross-api-004.md) | API 对照 | nrf-cross | 外设时钟配置 API | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：外设时钟配置 API（nRF52 ↔ nRF54 · R02-004） |
| [r02-nrf-cross-porting-001.md](./r02-nrf-cross-porting-001.md) | 移植/验证 | nrf-cross | 引脚复用与启动约束迁移 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——引脚复用与启动约束迁移（nRF52 ↔ nRF5340 · R02-001） |
| [r02-nrf-cross-porting-002.md](./r02-nrf-cross-porting-002.md) | 移植/验证 | nrf-cross | RTOS/SDK 适配迁移 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——RTOS/SDK 适配迁移（nRF52 ↔ nRF54 · R02-002） |
| [r02-nrf-cross-porting-003.md](./r02-nrf-cross-porting-003.md) | 移植/验证 | nrf-cross | 调试引脚与烧录接口迁移 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——调试引脚与烧录接口迁移（nRF5340 ↔ nRF54 · R02-003） |
| [r02-nrf52-pinout-001.md](./r02-nrf52-pinout-001.md) | 引脚映射 | nrf52 | GPIO 输入输出与上下拉 | nRF52 引脚映射速查表：GPIO 输入输出与上下拉（nRF52840-DK · R02-001） |
| [r02-nrf52-pinout-002.md](./r02-nrf52-pinout-002.md) | 引脚映射 | nrf52 | 中断引脚与边沿触发映射 | nRF52 引脚映射速查表：中断引脚与边沿触发映射（nRF52840 Dongle · R02-002） |
| [r02-nrf52-pinout-003.md](./r02-nrf52-pinout-003.md) | 引脚映射 | nrf52 | 定时器通道与 PWM 输出引脚 | nRF52 引脚映射速查表：定时器通道与 PWM 输出引脚（nRF52832-DK · R02-003） |
| [r02-nrf52-pinout-004.md](./r02-nrf52-pinout-004.md) | 引脚映射 | nrf52 | PIN_CNF 复用与调试引脚 | nRF52 引脚映射速查表：PIN_CNF 复用与调试引脚（nRF52833-DK · R02-004） |
| [r02-nrf52-pinout-005.md](./r02-nrf52-pinout-005.md) | 引脚映射 | nrf52 | 低功耗唤醒引脚 | nRF52 引脚映射速查表：低功耗唤醒引脚（Seeed XIAO nRF52840 · R02-005） |
| [r02-nrf52-pinout-006.md](./r02-nrf52-pinout-006.md) | 引脚映射 | nrf52 | 启动/Strapping 与复位引脚 | nRF52 引脚映射速查表：启动/Strapping 与复位引脚（Adafruit Feather nRF52840 · R02-006） |
| [r02-nrf52-pinout-007.md](./r02-nrf52-pinout-007.md) | 引脚映射 | nrf52 | ADC/模拟输入与参考电压 | nRF52 引脚映射速查表：ADC/模拟输入与参考电压（nRF52840-DK · R02-007） |
| [r02-nrf52-pinout-008.md](./r02-nrf52-pinout-008.md) | 引脚映射 | nrf52 | I2C/SPI/UART 复用引脚 | nRF52 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF52840 Dongle · R02-008） |
| [r02-nrf52-pinout-009.md](./r02-nrf52-pinout-009.md) | 引脚映射 | nrf52 | 板载 LED 与按键引脚 | nRF52 引脚映射速查表：板载 LED 与按键引脚（nRF52832-DK · R02-009） |
| [r02-nrf52-pinout-010.md](./r02-nrf52-pinout-010.md) | 引脚映射 | nrf52 | 电源、地与去耦引脚 | nRF52 引脚映射速查表：电源、地与去耦引脚（nRF52833-DK · R02-010） |
| [r02-nrf52-pinout-011.md](./r02-nrf52-pinout-011.md) | 引脚映射 | nrf52 | 晶振与时钟引脚 | nRF52 引脚映射速查表：晶振与时钟引脚（Seeed XIAO nRF52840 · R02-011） |
| [r02-nrf52-pinout-012.md](./r02-nrf52-pinout-012.md) | 引脚映射 | nrf52 | USB/SWD/JTAG/ISP 调试接口 | nRF52 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Adafruit Feather nRF52840 · R02-012） |
| [r02-nrf52-pinout-013.md](./r02-nrf52-pinout-013.md) | 引脚映射 | nrf52 | Flash/PSRAM 占用引脚 | nRF52 引脚映射速查表：Flash/PSRAM 占用引脚（nRF52840-DK · R02-013） |
| [r02-nrf52-pinout-014.md](./r02-nrf52-pinout-014.md) | 引脚映射 | nrf52 | 外部中断引脚优先级与分组 | nRF52 引脚映射速查表：外部中断引脚优先级与分组（nRF52840 Dongle · R02-014） |
| [r02-nrf52-pinout-015.md](./r02-nrf52-pinout-015.md) | 引脚映射 | nrf52 | 定时器输入捕获/编码器引脚 | nRF52 引脚映射速查表：定时器输入捕获/编码器引脚（nRF52832-DK · R02-015） |
| [r02-nrf52-pinout-016.md](./r02-nrf52-pinout-016.md) | 引脚映射 | nrf52 | 看门狗与低功耗定时引脚 | nRF52 引脚映射速查表：看门狗与低功耗定时引脚（nRF52833-DK · R02-016） |
| [r02-nrf52-pinout-017.md](./r02-nrf52-pinout-017.md) | 引脚映射 | nrf52 | 电机驱动/舵机 PWM 引脚 | nRF52 引脚映射速查表：电机驱动/舵机 PWM 引脚（Seeed XIAO nRF52840 · R02-017） |
| [r02-nrf52-pinout-018.md](./r02-nrf52-pinout-018.md) | 引脚映射 | nrf52 | LCD/射频/高速接口占用 | nRF52 引脚映射速查表：LCD/射频/高速接口占用（Adafruit Feather nRF52840 · R02-018） |
| [r02-nrf52-pinout-019.md](./r02-nrf52-pinout-019.md) | 引脚映射 | nrf52 | GPIO 驱动能力与电流预算 | nRF52 引脚映射速查表：GPIO 驱动能力与电流预算（nRF52840-DK · R02-019） |
| [r02-nrf52-pinout-020.md](./r02-nrf52-pinout-020.md) | 引脚映射 | nrf52 | 跨封装引脚兼容性 | nRF52 引脚映射速查表：跨封装引脚兼容性（nRF52840 Dongle · R02-020） |
| [r02-nrf52-pinout-021.md](./r02-nrf52-pinout-021.md) | 引脚映射 | nrf52 | GPIO 输入输出与上下拉 | nRF52 引脚映射速查表：GPIO 输入输出与上下拉（nRF52832-DK · R02-021） |
| [r02-nrf52-pinout-022.md](./r02-nrf52-pinout-022.md) | 引脚映射 | nrf52 | 中断引脚与边沿触发映射 | nRF52 引脚映射速查表：中断引脚与边沿触发映射（nRF52833-DK · R02-022） |
| [r02-nrf52-pinout-023.md](./r02-nrf52-pinout-023.md) | 引脚映射 | nrf52 | 定时器通道与 PWM 输出引脚 | nRF52 引脚映射速查表：定时器通道与 PWM 输出引脚（Seeed XIAO nRF52840 · R02-023） |
| [r02-nrf52-pinout-024.md](./r02-nrf52-pinout-024.md) | 引脚映射 | nrf52 | PIN_CNF 复用与调试引脚 | nRF52 引脚映射速查表：PIN_CNF 复用与调试引脚（Adafruit Feather nRF52840 · R02-024） |
| [r02-nrf52-pinout-025.md](./r02-nrf52-pinout-025.md) | 引脚映射 | nrf52 | 低功耗唤醒引脚 | nRF52 引脚映射速查表：低功耗唤醒引脚（nRF52840-DK · R02-025） |
| [r02-nrf52-pinout-026.md](./r02-nrf52-pinout-026.md) | 引脚映射 | nrf52 | 启动/Strapping 与复位引脚 | nRF52 引脚映射速查表：启动/Strapping 与复位引脚（nRF52840 Dongle · R02-026） |
| [r02-nrf52-pinout-027.md](./r02-nrf52-pinout-027.md) | 引脚映射 | nrf52 | ADC/模拟输入与参考电压 | nRF52 引脚映射速查表：ADC/模拟输入与参考电压（nRF52832-DK · R02-027） |
| [r02-nrf52-periph-001.md](./r02-nrf52-periph-001.md) | 外设/寄存器 | nrf52 | TIMER CC 与 GPIOTE 输出事件 | nRF52 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF52840-DK · R02-001） |
| [r02-nrf52-periph-002.md](./r02-nrf52-periph-002.md) | 外设/寄存器 | nrf52 | TIMER/GPIOTE 同步与停止边界 | nRF52 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF52840 Dongle · R02-002） |
| [r02-nrf52-periph-003.md](./r02-nrf52-periph-003.md) | 外设/寄存器 | nrf52 | 低功耗模式与唤醒寄存器 | nRF52 外设/寄存器速查表：低功耗模式与唤醒寄存器（nRF52832-DK · R02-003） |
| [r02-nrf52-periph-004.md](./r02-nrf52-periph-004.md) | 外设/寄存器 | nrf52 | WDT RREN/CRV/CONFIG 寄存器 | nRF52 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（nRF52833-DK · R02-004） |
| [r02-nrf52-periph-005.md](./r02-nrf52-periph-005.md) | 外设/寄存器 | nrf52 | 外设时钟使能与复位 | nRF52 外设/寄存器速查表：外设时钟使能与复位（Seeed XIAO nRF52840 · R02-005） |
| [r02-nrf52-periph-006.md](./r02-nrf52-periph-006.md) | 外设/寄存器 | nrf52 | GPIO_PIN_CNF 与 PSEL 配置 | nRF52 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置（Adafruit Feather nRF52840 · R02-006） |
| [r02-nrf52-periph-007.md](./r02-nrf52-periph-007.md) | 外设/寄存器 | nrf52 | TIMER 捕获与 GPIOTE 事件 | nRF52 外设/寄存器速查表：TIMER 捕获与 GPIOTE 事件（nRF52840-DK · R02-007） |
| [r02-nrf52-periph-008.md](./r02-nrf52-periph-008.md) | 外设/寄存器 | nrf52 | ADC/比较器触发与采样寄存器 | nRF52 外设/寄存器速查表：ADC/比较器触发与采样寄存器（nRF52840 Dongle · R02-008） |
| [r02-nrf52-periph-009.md](./r02-nrf52-periph-009.md) | 外设/寄存器 | nrf52 | RTC0/RTC1/RTC2 低功耗定时寄存器 | nRF52 外设/寄存器速查表：RTC0/RTC1/RTC2 低功耗定时寄存器（nRF52832-DK · R02-009） |
| [r02-nrf52-periph-010.md](./r02-nrf52-periph-010.md) | 外设/寄存器 | nrf52 | PPI/DPPIC 事件任务联动 | nRF52 外设/寄存器速查表：PPI/DPPIC 事件任务联动（nRF52833-DK · R02-010） |
| [r02-nrf52-periph-011.md](./r02-nrf52-periph-011.md) | 外设/寄存器 | nrf52 | 中断优先级与向量表配置 | nRF52 外设/寄存器速查表：中断优先级与向量表配置（Seeed XIAO nRF52840 · R02-011） |
| [r02-nrf52-periph-012.md](./r02-nrf52-periph-012.md) | 外设/寄存器 | nrf52 | 复位源/启动配置/BOOT 寄存器 | nRF52 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Adafruit Feather nRF52840 · R02-012） |
| [r02-nrf52-periph-013.md](./r02-nrf52-periph-013.md) | 外设/寄存器 | nrf52 | 调试寄存器与断点观测 | nRF52 外设/寄存器速查表：调试寄存器与断点观测（nRF52840-DK · R02-013） |
| [r02-nrf52-periph-014.md](./r02-nrf52-periph-014.md) | 外设/寄存器 | nrf52 | GPIO 原子置位/翻转寄存器 | nRF52 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（nRF52840 Dongle · R02-014） |
| [r02-nrf52-periph-015.md](./r02-nrf52-periph-015.md) | 外设/寄存器 | nrf52 | 寄存器读写宽度与保留位 | nRF52 外设/寄存器速查表：寄存器读写宽度与保留位（nRF52832-DK · R02-015） |
| [r02-nrf52-periph-016.md](./r02-nrf52-periph-016.md) | 外设/寄存器 | nrf52 | GPIO 模式与数据寄存器 | nRF52 外设/寄存器速查表：GPIO 模式与数据寄存器（nRF52833-DK · R02-016） |
| [r02-nrf52-periph-017.md](./r02-nrf52-periph-017.md) | 外设/寄存器 | nrf52 | 上下拉/开漏/驱动强度配置 | nRF52 外设/寄存器速查表：上下拉/开漏/驱动强度配置（Seeed XIAO nRF52840 · R02-017） |
| [r02-nrf52-periph-018.md](./r02-nrf52-periph-018.md) | 外设/寄存器 | nrf52 | GPIO 中断使能与标志清除 | nRF52 外设/寄存器速查表：GPIO 中断使能与标志清除（Adafruit Feather nRF52840 · R02-018） |
| [r02-nrf52-periph-019.md](./r02-nrf52-periph-019.md) | 外设/寄存器 | nrf52 | GPIOTE/PPI/DPPIC 中断路由 | nRF52 外设/寄存器速查表：GPIOTE/PPI/DPPIC 中断路由（nRF52840-DK · R02-019） |
| [r02-nrf52-periph-020.md](./r02-nrf52-periph-020.md) | 外设/寄存器 | nrf52 | TIMER/RTC 预分频与 CC 通道配置 | nRF52 外设/寄存器速查表：TIMER/RTC 预分频与 CC 通道配置（nRF52840 Dongle · R02-020） |
| [r02-nrf52-periph-021.md](./r02-nrf52-periph-021.md) | 外设/寄存器 | nrf52 | TIMER CC 与 GPIOTE 输出事件 | nRF52 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF52832-DK · R02-021） |
| [r02-nrf52-periph-022.md](./r02-nrf52-periph-022.md) | 外设/寄存器 | nrf52 | TIMER/GPIOTE 同步与停止边界 | nRF52 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF52833-DK · R02-022） |
| [r02-nrf52-periph-023.md](./r02-nrf52-periph-023.md) | 外设/寄存器 | nrf52 | 低功耗模式与唤醒寄存器 | nRF52 外设/寄存器速查表：低功耗模式与唤醒寄存器（Seeed XIAO nRF52840 · R02-023） |
| [r02-nrf52-periph-024.md](./r02-nrf52-periph-024.md) | 外设/寄存器 | nrf52 | WDT RREN/CRV/CONFIG 寄存器 | nRF52 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（Adafruit Feather nRF52840 · R02-024） |
| [r02-nrf52-periph-025.md](./r02-nrf52-periph-025.md) | 外设/寄存器 | nrf52 | 外设时钟使能与复位 | nRF52 外设/寄存器速查表：外设时钟使能与复位（nRF52840-DK · R02-025） |
| [r02-nrf52-periph-026.md](./r02-nrf52-periph-026.md) | 外设/寄存器 | nrf52 | GPIO_PIN_CNF 与 PSEL 配置 | nRF52 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置（nRF52840 Dongle · R02-026） |
| [r02-nrf52-wiring-001.md](./r02-nrf52-wiring-001.md) | 模块接线 | nrf52 | 光敏/LDR 与 ADC 分压 | nRF52 模块接线速查表：光敏/LDR 与 ADC 分压（nRF52840-DK · R02-001） |
| [r02-nrf52-wiring-002.md](./r02-nrf52-wiring-002.md) | 模块接线 | nrf52 | 1-Wire DS18B20 温度传感器 | nRF52 模块接线速查表：1-Wire DS18B20 温度传感器（nRF52840 Dongle · R02-002） |
| [r02-nrf52-wiring-003.md](./r02-nrf52-wiring-003.md) | 模块接线 | nrf52 | 电机驱动 A4988/TB6612 | nRF52 模块接线速查表：电机驱动 A4988/TB6612（nRF52832-DK · R02-003） |
| [r02-nrf52-wiring-004.md](./r02-nrf52-wiring-004.md) | 模块接线 | nrf52 | 旋转编码器 + 定时器正交解码 | nRF52 模块接线速查表：旋转编码器 + 定时器正交解码（nRF52833-DK · R02-004） |
| [r02-nrf52-wiring-005.md](./r02-nrf52-wiring-005.md) | 模块接线 | nrf52 | 中断按键与低功耗唤醒 | nRF52 模块接线速查表：中断按键与低功耗唤醒（Seeed XIAO nRF52840 · R02-005） |
| [r02-nrf52-wiring-006.md](./r02-nrf52-wiring-006.md) | 模块接线 | nrf52 | 多模块共地与电源分配 | nRF52 模块接线速查表：多模块共地与电源分配（Adafruit Feather nRF52840 · R02-006） |
| [r02-nrf52-wiring-007.md](./r02-nrf52-wiring-007.md) | 模块接线 | nrf52 | 电平转换 3.3V/5V 模块 | nRF52 模块接线速查表：电平转换 3.3V/5V 模块（nRF52840-DK · R02-007） |
| [r02-nrf52-wiring-008.md](./r02-nrf52-wiring-008.md) | 模块接线 | nrf52 | 看门狗复位与外部复位电路 | nRF52 模块接线速查表：看门狗复位与外部复位电路（nRF52840 Dongle · R02-008） |
| [r02-nrf52-wiring-009.md](./r02-nrf52-wiring-009.md) | 模块接线 | nrf52 | 模拟传感器 I2C/SPI 读取 | nRF52 模块接线速查表：模拟传感器 I2C/SPI 读取（nRF52832-DK · R02-009） |
| [r02-nrf52-wiring-010.md](./r02-nrf52-wiring-010.md) | 模块接线 | nrf52 | RTC/时钟模块与唤醒接线 | nRF52 模块接线速查表：RTC/时钟模块与唤醒接线（nRF52833-DK · R02-010） |
| [r02-nrf52-wiring-011.md](./r02-nrf52-wiring-011.md) | 模块接线 | nrf52 | 按键上拉与硬件去抖 | nRF52 模块接线速查表：按键上拉与硬件去抖（Seeed XIAO nRF52840 · R02-011） |
| [r02-nrf52-wiring-012.md](./r02-nrf52-wiring-012.md) | 模块接线 | nrf52 | 旋转编码器 EC11 接线 | nRF52 模块接线速查表：旋转编码器 EC11 接线（Adafruit Feather nRF52840 · R02-012） |
| [r02-nrf52-wiring-013.md](./r02-nrf52-wiring-013.md) | 模块接线 | nrf52 | PWM 调光 LED/三极管驱动 | nRF52 模块接线速查表：PWM 调光 LED/三极管驱动（nRF52840-DK · R02-013） |
| [r02-nrf52-toolchain-001.md](./r02-nrf52-toolchain-001.md) | 工具链命令 | nrf52 | CMake/Kconfig 配置 | nRF52 工具链命令速查表：CMake/Kconfig 配置（nRF52840-DK · R02-001） |
| [r02-nrf52-toolchain-002.md](./r02-nrf52-toolchain-002.md) | 工具链命令 | nrf52 | OpenOCD/GDB 脚本 | nRF52 工具链命令速查表：OpenOCD/GDB 脚本（nRF52840 Dongle · R02-002） |
| [r02-nrf52-toolchain-003.md](./r02-nrf52-toolchain-003.md) | 工具链命令 | nrf52 | USB/串口设备权限排查 | nRF52 工具链命令速查表：USB/串口设备权限排查（nRF52832-DK · R02-003） |
| [r02-nrf52-toolchain-004.md](./r02-nrf52-toolchain-004.md) | 工具链命令 | nrf52 | 批量编译与复现构建 | nRF52 工具链命令速查表：批量编译与复现构建（nRF52833-DK · R02-004） |
| [r02-nrf52-toolchain-005.md](./r02-nrf52-toolchain-005.md) | 工具链命令 | nrf52 | 迁移后的工具链切换 | nRF52 工具链命令速查表：迁移后的工具链切换（Seeed XIAO nRF52840 · R02-005） |
| [r02-nrf52-toolchain-006.md](./r02-nrf52-toolchain-006.md) | 工具链命令 | nrf52 | SDK 安装与版本检查 | nRF52 工具链命令速查表：SDK 安装与版本检查（Adafruit Feather nRF52840 · R02-006） |
| [r02-nrf52-toolchain-007.md](./r02-nrf52-toolchain-007.md) | 工具链命令 | nrf52 | 目标芯片/板级选择 | nRF52 工具链命令速查表：目标芯片/板级选择（nRF52840-DK · R02-007） |
| [r02-nrf52-toolchain-008.md](./r02-nrf52-toolchain-008.md) | 工具链命令 | nrf52 | 构建与编译命令 | nRF52 工具链命令速查表：构建与编译命令（nRF52840 Dongle · R02-008） |
| [r02-nrf52-toolchain-009.md](./r02-nrf52-toolchain-009.md) | 工具链命令 | nrf52 | 烧录与下载命令 | nRF52 工具链命令速查表：烧录与下载命令（nRF52832-DK · R02-009） |
| [r02-nrf52-toolchain-010.md](./r02-nrf52-toolchain-010.md) | 工具链命令 | nrf52 | 调试器连接与 GDB | nRF52 工具链命令速查表：调试器连接与 GDB（nRF52833-DK · R02-010） |
| [r02-nrf52-toolchain-011.md](./r02-nrf52-toolchain-011.md) | 工具链命令 | nrf52 | GPIO/寄存器查看命令 | nRF52 工具链命令速查表：GPIO/寄存器查看命令（Seeed XIAO nRF52840 · R02-011） |
| [r02-nrf52-toolchain-012.md](./r02-nrf52-toolchain-012.md) | 工具链命令 | nrf52 | 构建产物大小分析 | nRF52 工具链命令速查表：构建产物大小分析（Adafruit Feather nRF52840 · R02-012） |
| [r02-nrf52-toolchain-013.md](./r02-nrf52-toolchain-013.md) | 工具链命令 | nrf52 | 配置菜单与宏开关 | nRF52 工具链命令速查表：配置菜单与宏开关（nRF52840-DK · R02-013） |
| [r02-nrf52-toolchain-014.md](./r02-nrf52-toolchain-014.md) | 工具链命令 | nrf52 | 串口监视与日志过滤 | nRF52 工具链命令速查表：串口监视与日志过滤（nRF52840 Dongle · R02-014） |
| [r02-nrf52-toolchain-015.md](./r02-nrf52-toolchain-015.md) | 工具链命令 | nrf52 | 单元测试与静态检查命令 | nRF52 工具链命令速查表：单元测试与静态检查命令（nRF52832-DK · R02-015） |
| [r02-nrf52-toolchain-016.md](./r02-nrf52-toolchain-016.md) | 工具链命令 | nrf52 | 固件签名/校验与回读 | nRF52 工具链命令速查表：固件签名/校验与回读（nRF52833-DK · R02-016） |
| [r02-nrf52-toolchain-017.md](./r02-nrf52-toolchain-017.md) | 工具链命令 | nrf52 | 熔丝/选项字节/BOOT 配置 | nRF52 工具链命令速查表：熔丝/选项字节/BOOT 配置（Seeed XIAO nRF52840 · R02-017） |
| [r02-nrf52-toolchain-018.md](./r02-nrf52-toolchain-018.md) | 工具链命令 | nrf52 | 时钟/定时器波形观测 | nRF52 工具链命令速查表：时钟/定时器波形观测（Adafruit Feather nRF52840 · R02-018） |
| [r02-nrf52-toolchain-019.md](./r02-nrf52-toolchain-019.md) | 工具链命令 | nrf52 | 低功耗电流测量命令 | nRF52 工具链命令速查表：低功耗电流测量命令（nRF52840-DK · R02-019） |
| [r02-nrf52-toolchain-020.md](./r02-nrf52-toolchain-020.md) | 工具链命令 | nrf52 | 链接脚本/内存布局检查 | nRF52 工具链命令速查表：链接脚本/内存布局检查（nRF52840 Dongle · R02-020） |
| [r02-nrf52-toolchain-021.md](./r02-nrf52-toolchain-021.md) | 工具链命令 | nrf52 | CMake/Kconfig 配置 | nRF52 工具链命令速查表：CMake/Kconfig 配置（nRF52832-DK · R02-021） |
| [r02-nrf52-error-001.md](./r02-nrf52-error-001.md) | 错误码 | nrf52 | HardFault/崩溃与栈溢出 | nRF52 错误码速查表：HardFault/崩溃与栈溢出（nRF52840-DK · R02-001） |
| [r02-nrf52-error-002.md](./r02-nrf52-error-002.md) | 错误码 | nrf52 | GPIO 输出无效/引脚占用 | nRF52 错误码速查表：GPIO 输出无效/引脚占用（nRF52840 Dongle · R02-002） |
| [r02-nrf52-error-003.md](./r02-nrf52-error-003.md) | 错误码 | nrf52 | 中断不进与中断风暴 | nRF52 错误码速查表：中断不进与中断风暴（nRF52832-DK · R02-003） |
| [r02-nrf52-error-004.md](./r02-nrf52-error-004.md) | 错误码 | nrf52 | 定时器/PWM 无输出 | nRF52 错误码速查表：定时器/PWM 无输出（nRF52833-DK · R02-004） |
| [r02-nrf52-error-005.md](./r02-nrf52-error-005.md) | 错误码 | nrf52 | 时钟/波特率偏差 | nRF52 错误码速查表：时钟/波特率偏差（Seeed XIAO nRF52840 · R02-005） |
| [r02-nrf52-error-006.md](./r02-nrf52-error-006.md) | 错误码 | nrf52 | 低功耗无法唤醒/电流偏高 | nRF52 错误码速查表：低功耗无法唤醒/电流偏高（Adafruit Feather nRF52840 · R02-006） |
| [r02-nrf52-error-007.md](./r02-nrf52-error-007.md) | 错误码 | nrf52 | 看门狗复位循环 | nRF52 错误码速查表：看门狗复位循环（nRF52840-DK · R02-007） |
| [r02-nrf52-error-008.md](./r02-nrf52-error-008.md) | 错误码 | nrf52 | 烧录/下载连接失败 | nRF52 错误码速查表：烧录/下载连接失败（nRF52840 Dongle · R02-008） |
| [r02-nrf52-error-009.md](./r02-nrf52-error-009.md) | 错误码 | nrf52 | Flash/FRAM/EEPROM 读写错误 | nRF52 错误码速查表：Flash/FRAM/EEPROM 读写错误（nRF52832-DK · R02-009） |
| [r02-nrf52-error-010.md](./r02-nrf52-error-010.md) | 错误码 | nrf52 | I2C/SPI 通信 NACK/超时 | nRF52 错误码速查表：I2C/SPI 通信 NACK/超时（nRF52833-DK · R02-010） |
| [r02-nrf52-error-011.md](./r02-nrf52-error-011.md) | 错误码 | nrf52 | ADC/模拟采样异常 | nRF52 错误码速查表：ADC/模拟采样异常（Seeed XIAO nRF52840 · R02-011） |
| [r02-nrf52-error-012.md](./r02-nrf52-error-012.md) | 错误码 | nrf52 | 编译/链接错误 | nRF52 错误码速查表：编译/链接错误（Adafruit Feather nRF52840 · R02-012） |
| [r02-nrf52-error-013.md](./r02-nrf52-error-013.md) | 错误码 | nrf52 | 版本/芯片/板级不匹配 | nRF52 错误码速查表：版本/芯片/板级不匹配（nRF52840-DK · R02-013） |
| [r02-nrf52-error-014.md](./r02-nrf52-error-014.md) | 错误码 | nrf52 | 引脚复用/约束冲突 | nRF52 错误码速查表：引脚复用/约束冲突（nRF52840 Dongle · R02-014） |
| [r02-nrf52-error-015.md](./r02-nrf52-error-015.md) | 错误码 | nrf52 | 启动/BOOT/复位异常 | nRF52 错误码速查表：启动/BOOT/复位异常（nRF52832-DK · R02-015） |
| [r02-nrf52-api-001.md](./r02-nrf52-api-001.md) | API 对照 | nrf52 | 低功耗进入与唤醒 API | nRF52 API 对照速查表：低功耗进入与唤醒 API（nRF52840-DK · R02-001） |
| [r02-nrf52-api-002.md](./r02-nrf52-api-002.md) | API 对照 | nrf52 | 看门狗 API | nRF52 API 对照速查表：看门狗 API（nRF52840 Dongle · R02-002） |
| [r02-nrf52-api-003.md](./r02-nrf52-api-003.md) | API 对照 | nrf52 | RTC/低功耗定时 API | nRF52 API 对照速查表：RTC/低功耗定时 API（nRF52832-DK · R02-003） |
| [r02-nrf52-api-004.md](./r02-nrf52-api-004.md) | API 对照 | nrf52 | 外设时钟配置 API | nRF52 API 对照速查表：外设时钟配置 API（nRF52833-DK · R02-004） |
| [r02-nrf52-api-005.md](./r02-nrf52-api-005.md) | API 对照 | nrf52 | GPIO 复用/引脚配置 API | nRF52 API 对照速查表：GPIO 复用/引脚配置 API（Seeed XIAO nRF52840 · R02-005） |
| [r02-nrf52-api-006.md](./r02-nrf52-api-006.md) | API 对照 | nrf52 | NVIC/GPIOTE 优先级 API | nRF52 API 对照速查表：NVIC/GPIOTE 优先级 API（Adafruit Feather nRF52840 · R02-006） |
| [r02-nrf52-api-007.md](./r02-nrf52-api-007.md) | API 对照 | nrf52 | 延时/系统时基 API | nRF52 API 对照速查表：延时/系统时基 API（nRF52840-DK · R02-007） |
| [r02-nrf52-api-008.md](./r02-nrf52-api-008.md) | API 对照 | nrf52 | ADC 触发定时器 API | nRF52 API 对照速查表：ADC 触发定时器 API（nRF52840 Dongle · R02-008） |
| [r02-nrf52-api-009.md](./r02-nrf52-api-009.md) | API 对照 | nrf52 | DMA 与定时器联动 API | nRF52 API 对照速查表：DMA 与定时器联动 API（nRF52832-DK · R02-009） |
| [r02-nrf52-api-010.md](./r02-nrf52-api-010.md) | API 对照 | nrf52 | 错误处理/返回码 API | nRF52 API 对照速查表：错误处理/返回码 API（nRF52833-DK · R02-010） |
| [r02-nrf52-api-011.md](./r02-nrf52-api-011.md) | API 对照 | nrf52 | 不同 SDK 版本 API 差异 | nRF52 API 对照速查表：不同 SDK 版本 API 差异（Seeed XIAO nRF52840 · R02-011） |
| [r02-nrf52-api-012.md](./r02-nrf52-api-012.md) | API 对照 | nrf52 | 轮询 vs 中断 vs DMA 选择 | nRF52 API 对照速查表：轮询 vs 中断 vs DMA 选择（Adafruit Feather nRF52840 · R02-012） |
| [r02-nrf52-api-013.md](./r02-nrf52-api-013.md) | API 对照 | nrf52 | Zephyr 任务/队列与 ISR 协作 | nRF52 API 对照速查表：Zephyr 任务/队列与 ISR 协作（nRF52840-DK · R02-013） |
| [r02-nrf52-api-014.md](./r02-nrf52-api-014.md) | API 对照 | nrf52 | 裸机/Arduino/MicroPython API 对照 | nRF52 API 对照速查表：裸机/Arduino/MicroPython API 对照（nRF52840 Dongle · R02-014） |
| [r02-nrf52-api-015.md](./r02-nrf52-api-015.md) | API 对照 | nrf52 | 低功耗状态机与外设恢复 API | nRF52 API 对照速查表：低功耗状态机与外设恢复 API（nRF52832-DK · R02-015） |
| [r02-nrf52-porting-001.md](./r02-nrf52-porting-001.md) | 移植/验证 | nrf52 | 引脚复用与启动约束迁移 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——引脚复用与启动约束迁移（STM32F4 → nRF52 · R02-001） |
| [r02-nrf52-porting-002.md](./r02-nrf52-porting-002.md) | 移植/验证 | nrf52 | RTOS/SDK 适配迁移 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——RTOS/SDK 适配迁移（ESP32-S3 → nRF52 · R02-002） |
| [r02-nrf52-porting-003.md](./r02-nrf52-porting-003.md) | 移植/验证 | nrf52 | 调试引脚与烧录接口迁移 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——调试引脚与烧录接口迁移（STM32F4 → nRF52 · R02-003） |
| [r02-nrf52-porting-004.md](./r02-nrf52-porting-004.md) | 移植/验证 | nrf52 | RTC/低功耗定时迁移 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——RTC/低功耗定时迁移（STM32F4 → nRF52 · R02-004） |
| [r02-nrf52-porting-005.md](./r02-nrf52-porting-005.md) | 移植/验证 | nrf52 | ADC/比较器迁移 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——ADC/比较器迁移（STM32F4 → nRF52 · R02-005） |
| [r02-nrf52-porting-006.md](./r02-nrf52-porting-006.md) | 移植/验证 | nrf52 | DMA/缓存一致性迁移 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——DMA/缓存一致性迁移（STM32F4 → nRF52 · R02-006） |
| [r02-nrf52-porting-007.md](./r02-nrf52-porting-007.md) | 移植/验证 | nrf52 | 错误码/日志语义迁移 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——错误码/日志语义迁移（nRF5340 → nRF52 · R02-007） |
| [r02-nrf52-porting-008.md](./r02-nrf52-porting-008.md) | 移植/验证 | nrf52 | 看门狗/复位源迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——看门狗/复位源迁移（nRF54 → nRF52 · R02-008） |
| [r02-nrf52-porting-009.md](./r02-nrf52-porting-009.md) | 移植/验证 | nrf52 | 定时精度与分频迁移 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——定时精度与分频迁移（STM32F4 → nRF52 · R02-009） |
| [r02-nrf52-porting-010.md](./r02-nrf52-porting-010.md) | 移植/验证 | nrf52 | 量产与可制造性迁移 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——量产与可制造性迁移（STM32F4 → nRF52 · R02-010） |
| [r02-nrf52-porting-011.md](./r02-nrf52-porting-011.md) | 移植/验证 | nrf52 | GPIO 与引脚映射迁移 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——GPIO 与引脚映射迁移（nRF5340 → nRF52 · R02-011） |
| [r02-nrf52-porting-012.md](./r02-nrf52-porting-012.md) | 移植/验证 | nrf52 | 中断控制器与回调迁移 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——中断控制器与回调迁移（ESP32-S3 → nRF52 · R02-012） |
| [r02-nrf52-porting-013.md](./r02-nrf52-porting-013.md) | 移植/验证 | nrf52 | 定时器与 PWM 迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——定时器与 PWM 迁移（nRF54 → nRF52 · R02-013） |
| [r02-nrf53-pinout-001.md](./r02-nrf53-pinout-001.md) | 引脚映射 | nrf53 | GPIO 输入输出与上下拉 | nRF5340 引脚映射速查表：GPIO 输入输出与上下拉（nRF5340-DK · R02-001） |
| [r02-nrf53-pinout-002.md](./r02-nrf53-pinout-002.md) | 引脚映射 | nrf53 | 中断引脚与边沿触发映射 | nRF5340 引脚映射速查表：中断引脚与边沿触发映射（nRF5340 Audio DK · R02-002） |
| [r02-nrf53-pinout-003.md](./r02-nrf53-pinout-003.md) | 引脚映射 | nrf53 | 定时器通道与 PWM 输出引脚 | nRF5340 引脚映射速查表：定时器通道与 PWM 输出引脚（nRF5340 Dongle · R02-003） |
| [r02-nrf53-pinout-004.md](./r02-nrf53-pinout-004.md) | 引脚映射 | nrf53 | PIN_CNF 复用与调试引脚 | nRF5340 引脚映射速查表：PIN_CNF 复用与调试引脚（Nordic Thingy:53 · R02-004） |
| [r02-nrf53-pinout-005.md](./r02-nrf53-pinout-005.md) | 引脚映射 | nrf53 | 低功耗唤醒引脚 | nRF5340 引脚映射速查表：低功耗唤醒引脚（nRF5340 SoC（QKAA） · R02-005） |
| [r02-nrf53-pinout-006.md](./r02-nrf53-pinout-006.md) | 引脚映射 | nrf53 | 启动/Strapping 与复位引脚 | nRF5340 引脚映射速查表：启动/Strapping 与复位引脚（nRF5340-DK · R02-006） |
| [r02-nrf53-pinout-007.md](./r02-nrf53-pinout-007.md) | 引脚映射 | nrf53 | ADC/模拟输入与参考电压 | nRF5340 引脚映射速查表：ADC/模拟输入与参考电压（nRF5340 Audio DK · R02-007） |
| [r02-nrf53-pinout-008.md](./r02-nrf53-pinout-008.md) | 引脚映射 | nrf53 | I2C/SPI/UART 复用引脚 | nRF5340 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF5340 Dongle · R02-008） |
| [r02-nrf53-pinout-009.md](./r02-nrf53-pinout-009.md) | 引脚映射 | nrf53 | 板载 LED 与按键引脚 | nRF5340 引脚映射速查表：板载 LED 与按键引脚（Nordic Thingy:53 · R02-009） |
| [r02-nrf53-pinout-010.md](./r02-nrf53-pinout-010.md) | 引脚映射 | nrf53 | 电源、地与去耦引脚 | nRF5340 引脚映射速查表：电源、地与去耦引脚（nRF5340 SoC（QKAA） · R02-010） |
| [r02-nrf53-periph-001.md](./r02-nrf53-periph-001.md) | 外设/寄存器 | nrf53 | TIMER CC 与 GPIOTE 输出事件 | nRF5340 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF5340-DK · R02-001） |
| [r02-nrf53-periph-002.md](./r02-nrf53-periph-002.md) | 外设/寄存器 | nrf53 | TIMER/GPIOTE 同步与停止边界 | nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF5340 Audio DK · R02-002） |
| [r02-nrf53-periph-003.md](./r02-nrf53-periph-003.md) | 外设/寄存器 | nrf53 | 低功耗模式与唤醒寄存器 | nRF5340 外设/寄存器速查表：低功耗模式与唤醒寄存器（nRF5340 Dongle · R02-003） |
| [r02-nrf53-periph-004.md](./r02-nrf53-periph-004.md) | 外设/寄存器 | nrf53 | WDT RREN/CRV/CONFIG 寄存器 | nRF5340 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（Nordic Thingy:53 · R02-004） |
| [r02-nrf53-periph-005.md](./r02-nrf53-periph-005.md) | 外设/寄存器 | nrf53 | 外设时钟使能与复位 | nRF5340 外设/寄存器速查表：外设时钟使能与复位（nRF5340 SoC（QKAA） · R02-005） |
| [r02-nrf53-periph-006.md](./r02-nrf53-periph-006.md) | 外设/寄存器 | nrf53 | GPIO_PIN_CNF 与 PSEL 配置 | nRF5340 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置（nRF5340-DK · R02-006） |
| [r02-nrf53-periph-007.md](./r02-nrf53-periph-007.md) | 外设/寄存器 | nrf53 | TIMER 捕获与 GPIOTE 事件 | nRF5340 外设/寄存器速查表：TIMER 捕获与 GPIOTE 事件（nRF5340 Audio DK · R02-007） |
| [r02-nrf53-periph-008.md](./r02-nrf53-periph-008.md) | 外设/寄存器 | nrf53 | ADC/比较器触发与采样寄存器 | nRF5340 外设/寄存器速查表：ADC/比较器触发与采样寄存器（nRF5340 Dongle · R02-008） |
| [r02-nrf53-periph-009.md](./r02-nrf53-periph-009.md) | 外设/寄存器 | nrf53 | RTC0/RTC1 低功耗定时寄存器 | nRF5340 外设/寄存器速查表：RTC0/RTC1 低功耗定时寄存器（Nordic Thingy:53 · R02-009） |
| [r02-nrf53-periph-010.md](./r02-nrf53-periph-010.md) | 外设/寄存器 | nrf53 | PPI/DPPIC 事件任务联动 | nRF5340 外设/寄存器速查表：PPI/DPPIC 事件任务联动（nRF5340 SoC（QKAA） · R02-010） |
| [r02-nrf53-wiring-001.md](./r02-nrf53-wiring-001.md) | 模块接线 | nrf53 | 光敏/LDR 与 ADC 分压 | nRF5340 模块接线速查表：光敏/LDR 与 ADC 分压（nRF5340-DK · R02-001） |
| [r02-nrf53-wiring-002.md](./r02-nrf53-wiring-002.md) | 模块接线 | nrf53 | 1-Wire DS18B20 温度传感器 | nRF5340 模块接线速查表：1-Wire DS18B20 温度传感器（nRF5340 Audio DK · R02-002） |
| [r02-nrf53-wiring-003.md](./r02-nrf53-wiring-003.md) | 模块接线 | nrf53 | 电机驱动 A4988/TB6612 | nRF5340 模块接线速查表：电机驱动 A4988/TB6612（nRF5340 Dongle · R02-003） |
| [r02-nrf53-wiring-004.md](./r02-nrf53-wiring-004.md) | 模块接线 | nrf53 | 旋转编码器 + 定时器正交解码 | nRF5340 模块接线速查表：旋转编码器 + 定时器正交解码（Nordic Thingy:53 · R02-004） |
| [r02-nrf53-wiring-005.md](./r02-nrf53-wiring-005.md) | 模块接线 | nrf53 | 中断按键与低功耗唤醒 | nRF5340 模块接线速查表：中断按键与低功耗唤醒（nRF5340 SoC（QKAA） · R02-005） |
| [r02-nrf53-toolchain-001.md](./r02-nrf53-toolchain-001.md) | 工具链命令 | nrf53 | CMake/Kconfig 配置 | nRF5340 工具链命令速查表：CMake/Kconfig 配置（nRF5340-DK · R02-001） |
| [r02-nrf53-toolchain-002.md](./r02-nrf53-toolchain-002.md) | 工具链命令 | nrf53 | OpenOCD/GDB 脚本 | nRF5340 工具链命令速查表：OpenOCD/GDB 脚本（nRF5340 Audio DK · R02-002） |
| [r02-nrf53-toolchain-003.md](./r02-nrf53-toolchain-003.md) | 工具链命令 | nrf53 | USB/串口设备权限排查 | nRF5340 工具链命令速查表：USB/串口设备权限排查（nRF5340 Dongle · R02-003） |
| [r02-nrf53-toolchain-004.md](./r02-nrf53-toolchain-004.md) | 工具链命令 | nrf53 | 批量编译与复现构建 | nRF5340 工具链命令速查表：批量编译与复现构建（Nordic Thingy:53 · R02-004） |
| [r02-nrf53-toolchain-005.md](./r02-nrf53-toolchain-005.md) | 工具链命令 | nrf53 | 迁移后的工具链切换 | nRF5340 工具链命令速查表：迁移后的工具链切换（nRF5340 SoC（QKAA） · R02-005） |
| [r02-nrf53-toolchain-006.md](./r02-nrf53-toolchain-006.md) | 工具链命令 | nrf53 | SDK 安装与版本检查 | nRF5340 工具链命令速查表：SDK 安装与版本检查（nRF5340-DK · R02-006） |
| [r02-nrf53-toolchain-007.md](./r02-nrf53-toolchain-007.md) | 工具链命令 | nrf53 | 目标芯片/板级选择 | nRF5340 工具链命令速查表：目标芯片/板级选择（nRF5340 Audio DK · R02-007） |
| [r02-nrf53-toolchain-008.md](./r02-nrf53-toolchain-008.md) | 工具链命令 | nrf53 | 构建与编译命令 | nRF5340 工具链命令速查表：构建与编译命令（nRF5340 Dongle · R02-008） |
| [r02-nrf53-error-001.md](./r02-nrf53-error-001.md) | 错误码 | nrf53 | HardFault/崩溃与栈溢出 | nRF5340 错误码速查表：HardFault/崩溃与栈溢出（nRF5340-DK · R02-001） |
| [r02-nrf53-error-002.md](./r02-nrf53-error-002.md) | 错误码 | nrf53 | GPIO 输出无效/引脚占用 | nRF5340 错误码速查表：GPIO 输出无效/引脚占用（nRF5340 Audio DK · R02-002） |
| [r02-nrf53-error-003.md](./r02-nrf53-error-003.md) | 错误码 | nrf53 | 中断不进与中断风暴 | nRF5340 错误码速查表：中断不进与中断风暴（nRF5340 Dongle · R02-003） |
| [r02-nrf53-error-004.md](./r02-nrf53-error-004.md) | 错误码 | nrf53 | 定时器/PWM 无输出 | nRF5340 错误码速查表：定时器/PWM 无输出（Nordic Thingy:53 · R02-004） |
| [r02-nrf53-error-005.md](./r02-nrf53-error-005.md) | 错误码 | nrf53 | 时钟/波特率偏差 | nRF5340 错误码速查表：时钟/波特率偏差（nRF5340 SoC（QKAA） · R02-005） |
| [r02-nrf53-error-006.md](./r02-nrf53-error-006.md) | 错误码 | nrf53 | 低功耗无法唤醒/电流偏高 | nRF5340 错误码速查表：低功耗无法唤醒/电流偏高（nRF5340-DK · R02-006） |
| [r02-nrf53-api-001.md](./r02-nrf53-api-001.md) | API 对照 | nrf53 | 低功耗进入与唤醒 API | nRF5340 API 对照速查表：低功耗进入与唤醒 API（nRF5340-DK · R02-001） |
| [r02-nrf53-api-002.md](./r02-nrf53-api-002.md) | API 对照 | nrf53 | 看门狗 API | nRF5340 API 对照速查表：看门狗 API（nRF5340 Audio DK · R02-002） |
| [r02-nrf53-api-003.md](./r02-nrf53-api-003.md) | API 对照 | nrf53 | RTC/低功耗定时 API | nRF5340 API 对照速查表：RTC/低功耗定时 API（nRF5340 Dongle · R02-003） |
| [r02-nrf53-api-004.md](./r02-nrf53-api-004.md) | API 对照 | nrf53 | 外设时钟配置 API | nRF5340 API 对照速查表：外设时钟配置 API（Nordic Thingy:53 · R02-004） |
| [r02-nrf53-api-005.md](./r02-nrf53-api-005.md) | API 对照 | nrf53 | GPIO 复用/引脚配置 API | nRF5340 API 对照速查表：GPIO 复用/引脚配置 API（nRF5340 SoC（QKAA） · R02-005） |
| [r02-nrf53-api-006.md](./r02-nrf53-api-006.md) | API 对照 | nrf53 | NVIC/GPIOTE 优先级 API | nRF5340 API 对照速查表：NVIC/GPIOTE 优先级 API（nRF5340-DK · R02-006） |
| [r02-nrf53-porting-001.md](./r02-nrf53-porting-001.md) | 移植/验证 | nrf53 | 引脚复用与启动约束迁移 | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——引脚复用与启动约束迁移（STM32F4 → nRF5340 · R02-001） |
| [r02-nrf53-porting-002.md](./r02-nrf53-porting-002.md) | 移植/验证 | nrf53 | RTOS/SDK 适配迁移 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——RTOS/SDK 适配迁移（ESP32-S3 → nRF5340 · R02-002） |
| [r02-nrf53-porting-003.md](./r02-nrf53-porting-003.md) | 移植/验证 | nrf53 | 调试引脚与烧录接口迁移 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——调试引脚与烧录接口迁移（ESP32-S3 → nRF5340 · R02-003） |
| [r02-nrf53-porting-004.md](./r02-nrf53-porting-004.md) | 移植/验证 | nrf53 | RTC/低功耗定时迁移 | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——RTC/低功耗定时迁移（STM32F4 → nRF5340 · R02-004） |
| [r02-nrf53-porting-005.md](./r02-nrf53-porting-005.md) | 移植/验证 | nrf53 | ADC/比较器迁移 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——ADC/比较器迁移（ESP32-S3 → nRF5340 · R02-005） |
| [r02-nrf54-pinout-001.md](./r02-nrf54-pinout-001.md) | 引脚映射 | nrf54 | GPIO 输入输出与上下拉 | nRF54 引脚映射速查表：GPIO 输入输出与上下拉（nRF54L15 DK · R02-001） |
| [r02-nrf54-pinout-002.md](./r02-nrf54-pinout-002.md) | 引脚映射 | nrf54 | 中断引脚与边沿触发映射 | nRF54 引脚映射速查表：中断引脚与边沿触发映射（nRF54L15（QFN/USB） · R02-002） |
| [r02-nrf54-pinout-003.md](./r02-nrf54-pinout-003.md) | 引脚映射 | nrf54 | 定时器通道与 PWM 输出引脚 | nRF54 引脚映射速查表：定时器通道与 PWM 输出引脚（nRF54H20 DK · R02-003） |
| [r02-nrf54-pinout-004.md](./r02-nrf54-pinout-004.md) | 引脚映射 | nrf54 | PIN_CNF 复用与调试引脚 | nRF54 引脚映射速查表：PIN_CNF 复用与调试引脚（nRF54L10 · R02-004） |
| [r02-nrf54-pinout-005.md](./r02-nrf54-pinout-005.md) | 引脚映射 | nrf54 | 低功耗唤醒引脚 | nRF54 引脚映射速查表：低功耗唤醒引脚（Seeed XIAO nRF54L15 · R02-005） |
| [r02-nrf54-pinout-006.md](./r02-nrf54-pinout-006.md) | 引脚映射 | nrf54 | 启动/Strapping 与复位引脚 | nRF54 引脚映射速查表：启动/Strapping 与复位引脚（nRF54L15 DK · R02-006） |
| [r02-nrf54-pinout-007.md](./r02-nrf54-pinout-007.md) | 引脚映射 | nrf54 | ADC/模拟输入与参考电压 | nRF54 引脚映射速查表：ADC/模拟输入与参考电压（nRF54L15（QFN/USB） · R02-007） |
| [r02-nrf54-pinout-008.md](./r02-nrf54-pinout-008.md) | 引脚映射 | nrf54 | I2C/SPI/UART 复用引脚 | nRF54 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF54H20 DK · R02-008） |
| [r02-nrf54-periph-001.md](./r02-nrf54-periph-001.md) | 外设/寄存器 | nrf54 | TIMER CC 与 GPIOTE 输出事件 | nRF54 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF54L15 DK · R02-001） |
| [r02-nrf54-periph-002.md](./r02-nrf54-periph-002.md) | 外设/寄存器 | nrf54 | TIMER/GPIOTE 同步与停止边界 | nRF54 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF54L15（QFN/USB） · R02-002） |
| [r02-nrf54-periph-003.md](./r02-nrf54-periph-003.md) | 外设/寄存器 | nrf54 | 低功耗模式与唤醒寄存器 | nRF54 外设/寄存器速查表：低功耗模式与唤醒寄存器（nRF54H20 DK · R02-003） |
| [r02-nrf54-periph-004.md](./r02-nrf54-periph-004.md) | 外设/寄存器 | nrf54 | WDT RREN/CRV/CONFIG 寄存器 | nRF54 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（nRF54L10 · R02-004） |
| [r02-nrf54-periph-005.md](./r02-nrf54-periph-005.md) | 外设/寄存器 | nrf54 | 外设时钟使能与复位 | nRF54 外设/寄存器速查表：外设时钟使能与复位（Seeed XIAO nRF54L15 · R02-005） |
| [r02-nrf54-periph-006.md](./r02-nrf54-periph-006.md) | 外设/寄存器 | nrf54 | GPIO_PIN_CNF 与 PSEL 配置 | nRF54 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置（nRF54L15 DK · R02-006） |
| [r02-nrf54-periph-007.md](./r02-nrf54-periph-007.md) | 外设/寄存器 | nrf54 | TIMER 捕获与 GPIOTE 事件 | nRF54 外设/寄存器速查表：TIMER 捕获与 GPIOTE 事件（nRF54L15（QFN/USB） · R02-007） |
| [r02-nrf54-periph-008.md](./r02-nrf54-periph-008.md) | 外设/寄存器 | nrf54 | ADC/比较器触发与采样寄存器 | nRF54 外设/寄存器速查表：ADC/比较器触发与采样寄存器（nRF54H20 DK · R02-008） |
| [r02-nrf54-wiring-001.md](./r02-nrf54-wiring-001.md) | 模块接线 | nrf54 | 光敏/LDR 与 ADC 分压 | nRF54 模块接线速查表：光敏/LDR 与 ADC 分压（nRF54L15 DK · R02-001） |
| [r02-nrf54-wiring-002.md](./r02-nrf54-wiring-002.md) | 模块接线 | nrf54 | 1-Wire DS18B20 温度传感器 | nRF54 模块接线速查表：1-Wire DS18B20 温度传感器（nRF54L15（QFN/USB） · R02-002） |
| [r02-nrf54-wiring-003.md](./r02-nrf54-wiring-003.md) | 模块接线 | nrf54 | 电机驱动 A4988/TB6612 | nRF54 模块接线速查表：电机驱动 A4988/TB6612（nRF54H20 DK · R02-003） |
| [r02-nrf54-wiring-004.md](./r02-nrf54-wiring-004.md) | 模块接线 | nrf54 | 旋转编码器 + 定时器正交解码 | nRF54 模块接线速查表：旋转编码器 + 定时器正交解码（nRF54L10 · R02-004） |
| [r02-nrf54-toolchain-001.md](./r02-nrf54-toolchain-001.md) | 工具链命令 | nrf54 | CMake/Kconfig 配置 | nRF54 工具链命令速查表：CMake/Kconfig 配置（nRF54L15 DK · R02-001） |
| [r02-nrf54-toolchain-002.md](./r02-nrf54-toolchain-002.md) | 工具链命令 | nrf54 | OpenOCD/GDB 脚本 | nRF54 工具链命令速查表：OpenOCD/GDB 脚本（nRF54L15（QFN/USB） · R02-002） |
| [r02-nrf54-toolchain-003.md](./r02-nrf54-toolchain-003.md) | 工具链命令 | nrf54 | USB/串口设备权限排查 | nRF54 工具链命令速查表：USB/串口设备权限排查（nRF54H20 DK · R02-003） |
| [r02-nrf54-toolchain-004.md](./r02-nrf54-toolchain-004.md) | 工具链命令 | nrf54 | 批量编译与复现构建 | nRF54 工具链命令速查表：批量编译与复现构建（nRF54L10 · R02-004） |
| [r02-nrf54-toolchain-005.md](./r02-nrf54-toolchain-005.md) | 工具链命令 | nrf54 | 迁移后的工具链切换 | nRF54 工具链命令速查表：迁移后的工具链切换（Seeed XIAO nRF54L15 · R02-005） |
| [r02-nrf54-toolchain-006.md](./r02-nrf54-toolchain-006.md) | 工具链命令 | nrf54 | SDK 安装与版本检查 | nRF54 工具链命令速查表：SDK 安装与版本检查（nRF54L15 DK · R02-006） |
| [r02-nrf54-error-001.md](./r02-nrf54-error-001.md) | 错误码 | nrf54 | HardFault/崩溃与栈溢出 | nRF54 错误码速查表：HardFault/崩溃与栈溢出（nRF54L15 DK · R02-001） |
| [r02-nrf54-error-002.md](./r02-nrf54-error-002.md) | 错误码 | nrf54 | GPIO 输出无效/引脚占用 | nRF54 错误码速查表：GPIO 输出无效/引脚占用（nRF54L15（QFN/USB） · R02-002） |
| [r02-nrf54-error-003.md](./r02-nrf54-error-003.md) | 错误码 | nrf54 | 中断不进与中断风暴 | nRF54 错误码速查表：中断不进与中断风暴（nRF54H20 DK · R02-003） |
| [r02-nrf54-error-004.md](./r02-nrf54-error-004.md) | 错误码 | nrf54 | 定时器/PWM 无输出 | nRF54 错误码速查表：定时器/PWM 无输出（nRF54L10 · R02-004） |
| [r02-nrf54-error-005.md](./r02-nrf54-error-005.md) | 错误码 | nrf54 | 时钟/波特率偏差 | nRF54 错误码速查表：时钟/波特率偏差（Seeed XIAO nRF54L15 · R02-005） |
| [r02-nrf54-api-001.md](./r02-nrf54-api-001.md) | API 对照 | nrf54 | 低功耗进入与唤醒 API | nRF54 API 对照速查表：低功耗进入与唤醒 API（nRF54L15 DK · R02-001） |
| [r02-nrf54-api-002.md](./r02-nrf54-api-002.md) | API 对照 | nrf54 | 看门狗 API | nRF54 API 对照速查表：看门狗 API（nRF54L15（QFN/USB） · R02-002） |
| [r02-nrf54-api-003.md](./r02-nrf54-api-003.md) | API 对照 | nrf54 | RTC/低功耗定时 API | nRF54 API 对照速查表：RTC/低功耗定时 API（nRF54H20 DK · R02-003） |
| [r02-nrf54-api-004.md](./r02-nrf54-api-004.md) | API 对照 | nrf54 | 外设时钟配置 API | nRF54 API 对照速查表：外设时钟配置 API（nRF54L10 · R02-004） |
| [r02-nrf54-api-005.md](./r02-nrf54-api-005.md) | API 对照 | nrf54 | GPIO 复用/引脚配置 API | nRF54 API 对照速查表：GPIO 复用/引脚配置 API（Seeed XIAO nRF54L15 · R02-005） |
| [r02-nrf54-porting-001.md](./r02-nrf54-porting-001.md) | 移植/验证 | nrf54 | 引脚复用与启动约束迁移 | nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——引脚复用与启动约束迁移（ESP32-S3 → nRF54 · R02-001） |
| [r02-nrf54-porting-002.md](./r02-nrf54-porting-002.md) | 移植/验证 | nrf54 | RTOS/SDK 适配迁移 | nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——RTOS/SDK 适配迁移（nRF52 → nRF54 · R02-002） |
| [r02-nrf54-porting-003.md](./r02-nrf54-porting-003.md) | 移植/验证 | nrf54 | 调试引脚与烧录接口迁移 | nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——调试引脚与烧录接口迁移（nRF52 → nRF54 · R02-003） |
| [r02-nrf54-porting-004.md](./r02-nrf54-porting-004.md) | 移植/验证 | nrf54 | RTC/低功耗定时迁移 | nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——RTC/低功耗定时迁移（ESP32-S3 → nRF54 · R02-004） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 250 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 4 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| nrf52 | 130 | 引脚映射 27、外设/寄存器 26、模块接线 13、工具链命令 21、错误码 15、API 对照 15、移植/验证 13 |
| nrf53 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |
| nrf54 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 4、工具链命令 6、错误码 5、API 对照 5、移植/验证 4 |
| nrf-cross | 30 | 引脚映射 5、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-nrf-cross-pinout-001.md](./r03-nrf-cross-pinout-001.md) | 引脚映射 | nrf-cross | CAN：CAN 过滤器与接收引脚复用 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：CAN 过滤器与接收引脚复用（nRF52 ↔ nRF5340 · R03-001） |
| [r03-nrf-cross-pinout-002.md](./r03-nrf-cross-pinout-002.md) | 引脚映射 | nrf-cross | CAN：CAN 低功耗唤醒与待机控制引脚 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（nRF52 ↔ nRF54 · R03-002） |
| [r03-nrf-cross-pinout-003.md](./r03-nrf-cross-pinout-003.md) | 引脚映射 | nrf-cross | CAN：CAN 总线拓扑、分支长度与终端测量 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（nRF5340 ↔ nRF54 · R03-003） |
| [r03-nrf-cross-pinout-004.md](./r03-nrf-cross-pinout-004.md) | 引脚映射 | nrf-cross | CAN：CAN 错误帧与总线故障引脚排查 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：CAN 错误帧与总线故障引脚排查（nRF52 ↔ nRF5340 · R03-004） |
| [r03-nrf-cross-pinout-005.md](./r03-nrf-cross-pinout-005.md) | 引脚映射 | nrf-cross | I2C：I2C SDA/SCL 引脚映射与上拉位置 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（nRF52 ↔ nRF54 · R03-005） |
| [r03-nrf-cross-periph-001.md](./r03-nrf-cross-periph-001.md) | 外设/寄存器 | nrf-cross | I2C：I2C 中断使能、标志清除与服务函数 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（nRF5340 ↔ nRF54 · R03-001） |
| [r03-nrf-cross-periph-002.md](./r03-nrf-cross-periph-002.md) | 外设/寄存器 | nrf-cross | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（nRF52 ↔ nRF5340 · R03-002） |
| [r03-nrf-cross-periph-003.md](./r03-nrf-cross-periph-003.md) | 外设/寄存器 | nrf-cross | I2C：I2C 时钟拉伸与超时恢复寄存器 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（nRF52 ↔ nRF54 · R03-003） |
| [r03-nrf-cross-periph-004.md](./r03-nrf-cross-periph-004.md) | 外设/寄存器 | nrf-cross | I2C：I2C 从机地址过滤与双地址配置 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（nRF5340 ↔ nRF54 · R03-004） |
| [r03-nrf-cross-periph-005.md](./r03-nrf-cross-periph-005.md) | 外设/寄存器 | nrf-cross | SPI：SPI 控制寄存器 CR1/CR2 配置 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（nRF52 ↔ nRF5340 · R03-005） |
| [r03-nrf-cross-periph-006.md](./r03-nrf-cross-periph-006.md) | 外设/寄存器 | nrf-cross | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（nRF52 ↔ nRF54 · R03-006） |
| [r03-nrf-cross-wiring-001.md](./r03-nrf-cross-wiring-001.md) | 模块接线 | nrf-cross | SPI：SPI 逻辑分析仪与示波器接线 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：SPI 逻辑分析仪与示波器接线（nRF52 ↔ nRF54 · R03-001） |
| [r03-nrf-cross-wiring-002.md](./r03-nrf-cross-wiring-002.md) | 模块接线 | nrf-cross | SPI：SPI 长线/背板与时钟完整性 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：SPI 长线/背板与时钟完整性（nRF5340 ↔ nRF54 · R03-002） |
| [r03-nrf-cross-wiring-003.md](./r03-nrf-cross-wiring-003.md) | 模块接线 | nrf-cross | SPI：SPI 移位寄存器/数码管扩展接线 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：SPI 移位寄存器/数码管扩展接线（nRF52 ↔ nRF5340 · R03-003） |
| [r03-nrf-cross-toolchain-001.md](./r03-nrf-cross-toolchain-001.md) | 工具链命令 | nrf-cross | UART：UART DMA/中断吞吐测试命令 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：UART DMA/中断吞吐测试命令（nRF52 ↔ nRF5340 · R03-001） |
| [r03-nrf-cross-toolchain-002.md](./r03-nrf-cross-toolchain-002.md) | 工具链命令 | nrf-cross | UART：UART 固件烧录与自动下载命令 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：UART 固件烧录与自动下载命令（nRF52 ↔ nRF54 · R03-002） |
| [r03-nrf-cross-toolchain-003.md](./r03-nrf-cross-toolchain-003.md) | 工具链命令 | nrf-cross | UART：UART 线序/电平测量命令 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：UART 线序/电平测量命令（nRF5340 ↔ nRF54 · R03-003） |
| [r03-nrf-cross-toolchain-004.md](./r03-nrf-cross-toolchain-004.md) | 工具链命令 | nrf-cross | UART：UART 协议解析与校验脚本命令 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：UART 协议解析与校验脚本命令（nRF52 ↔ nRF5340 · R03-004） |
| [r03-nrf-cross-toolchain-005.md](./r03-nrf-cross-toolchain-005.md) | 工具链命令 | nrf-cross | CAN：CAN 接口配置与 bitrate 设置命令 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（nRF52 ↔ nRF54 · R03-005） |
| [r03-nrf-cross-error-001.md](./r03-nrf-cross-error-001.md) | 错误码 | nrf-cross | CAN：CAN 过滤器/FIFO 溢出丢帧 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（nRF5340 ↔ nRF54 · R03-001） |
| [r03-nrf-cross-error-002.md](./r03-nrf-cross-error-002.md) | 错误码 | nrf-cross | CAN：CAN 仲裁丢失与优先级反转 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：CAN 仲裁丢失与优先级反转（nRF52 ↔ nRF5340 · R03-002） |
| [r03-nrf-cross-error-003.md](./r03-nrf-cross-error-003.md) | 错误码 | nrf-cross | CAN：CAN 收发器待机/电平错误 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 错误码速查表：CAN 收发器待机/电平错误（nRF52 ↔ nRF54 · R03-003） |
| [r03-nrf-cross-error-004.md](./r03-nrf-cross-error-004.md) | 错误码 | nrf-cross | CAN：CAN 隔离器/共模干扰错误 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：CAN 隔离器/共模干扰错误（nRF5340 ↔ nRF54 · R03-004） |
| [r03-nrf-cross-api-001.md](./r03-nrf-cross-api-001.md) | API 对照 | nrf-cross | I2C：I2C DMA 传输与超时 API | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：I2C DMA 传输与超时 API（nRF52 ↔ nRF54 · R03-001） |
| [r03-nrf-cross-api-002.md](./r03-nrf-cross-api-002.md) | API 对照 | nrf-cross | I2C：I2C 从机模式与回调 API | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 API 对照速查表：I2C 从机模式与回调 API（nRF5340 ↔ nRF54 · R03-002） |
| [r03-nrf-cross-api-003.md](./r03-nrf-cross-api-003.md) | API 对照 | nrf-cross | I2C：I2C 总线复位/错误恢复 API | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：I2C 总线复位/错误恢复 API（nRF52 ↔ nRF5340 · R03-003） |
| [r03-nrf-cross-api-004.md](./r03-nrf-cross-api-004.md) | API 对照 | nrf-cross | I2C：I2C 不同 SDK 版本 API 差异 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：I2C 不同 SDK 版本 API 差异（nRF52 ↔ nRF54 · R03-004） |
| [r03-nrf-cross-porting-001.md](./r03-nrf-cross-porting-001.md) | 移植/验证 | nrf-cross | SPI：SPI 多从机/设备模型迁移 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——SPI 多从机/设备模型迁移（nRF52 ↔ nRF5340 · R03-001） |
| [r03-nrf-cross-porting-002.md](./r03-nrf-cross-porting-002.md) | 移植/验证 | nrf-cross | SPI：SPI Flash/屏驱动迁移 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——SPI Flash/屏驱动迁移（nRF52 ↔ nRF54 · R03-002） |
| [r03-nrf-cross-porting-003.md](./r03-nrf-cross-porting-003.md) | 移植/验证 | nrf-cross | SPI：SPI 错误处理与重试迁移 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——SPI 错误处理与重试迁移（nRF5340 ↔ nRF54 · R03-003） |
| [r03-nrf52-pinout-001.md](./r03-nrf52-pinout-001.md) | 引脚映射 | nrf52 | I2C：I2C 400kHz/1MHz 模式引脚电气 | nRF52 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（nRF52840-DK · R03-001） |
| [r03-nrf52-pinout-002.md](./r03-nrf52-pinout-002.md) | 引脚映射 | nrf52 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | nRF52 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（nRF52840 Dongle · R03-002） |
| [r03-nrf52-pinout-003.md](./r03-nrf52-pinout-003.md) | 引脚映射 | nrf52 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | nRF52 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（nRF52832-DK · R03-003） |
| [r03-nrf52-pinout-004.md](./r03-nrf52-pinout-004.md) | 引脚映射 | nrf52 | SPI：SPI 多从机 CS 引脚与片选扩展 | nRF52 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（nRF52833-DK · R03-004） |
| [r03-nrf52-pinout-005.md](./r03-nrf52-pinout-005.md) | 引脚映射 | nrf52 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | nRF52 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Seeed XIAO nRF52840 · R03-005） |
| [r03-nrf52-pinout-006.md](./r03-nrf52-pinout-006.md) | 引脚映射 | nrf52 | SPI：SPI DMA 通道与引脚复用 | nRF52 引脚映射速查表：SPI DMA 通道与引脚复用（Adafruit Feather nRF52840 · R03-006） |
| [r03-nrf52-pinout-007.md](./r03-nrf52-pinout-007.md) | 引脚映射 | nrf52 | SPI：SPI Flash/存储启动占用引脚避让 | nRF52 引脚映射速查表：SPI Flash/存储启动占用引脚避让（nRF52840-DK · R03-007） |
| [r03-nrf52-pinout-008.md](./r03-nrf52-pinout-008.md) | 引脚映射 | nrf52 | SPI：SPI 串联电阻与电平转换引脚 | nRF52 引脚映射速查表：SPI 串联电阻与电平转换引脚（nRF52840 Dongle · R03-008） |
| [r03-nrf52-pinout-009.md](./r03-nrf52-pinout-009.md) | 引脚映射 | nrf52 | SPI：SPI 菊花链与移位寄存器接线引脚 | nRF52 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（nRF52832-DK · R03-009） |
| [r03-nrf52-pinout-010.md](./r03-nrf52-pinout-010.md) | 引脚映射 | nrf52 | UART：UART TX/RX 交叉与调试串口引脚 | nRF52 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（nRF52833-DK · R03-010） |
| [r03-nrf52-pinout-011.md](./r03-nrf52-pinout-011.md) | 引脚映射 | nrf52 | UART：UART RTS/CTS 硬件流控引脚 | nRF52 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Seeed XIAO nRF52840 · R03-011） |
| [r03-nrf52-pinout-012.md](./r03-nrf52-pinout-012.md) | 引脚映射 | nrf52 | UART：UART RS232/RS485 收发器与方向引脚 | nRF52 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Adafruit Feather nRF52840 · R03-012） |
| [r03-nrf52-pinout-013.md](./r03-nrf52-pinout-013.md) | 引脚映射 | nrf52 | UART：UART 自动下载与 BOOT 控制引脚 | nRF52 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（nRF52840-DK · R03-013） |
| [r03-nrf52-pinout-014.md](./r03-nrf52-pinout-014.md) | 引脚映射 | nrf52 | UART：LPUART/低功耗串口引脚与唤醒 | nRF52 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（nRF52840 Dongle · R03-014） |
| [r03-nrf52-pinout-015.md](./r03-nrf52-pinout-015.md) | 引脚映射 | nrf52 | UART：UART 多实例复用与引脚重映射 | nRF52 引脚映射速查表：UART 多实例复用与引脚重映射（nRF52832-DK · R03-015） |
| [r03-nrf52-pinout-016.md](./r03-nrf52-pinout-016.md) | 引脚映射 | nrf52 | UART：UART 隔离/浪涌保护与共地引脚 | nRF52 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（nRF52833-DK · R03-016） |
| [r03-nrf52-pinout-017.md](./r03-nrf52-pinout-017.md) | 引脚映射 | nrf52 | UART：UART 波特率误差与晶振时钟引脚 | nRF52 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Seeed XIAO nRF52840 · R03-017） |
| [r03-nrf52-pinout-018.md](./r03-nrf52-pinout-018.md) | 引脚映射 | nrf52 | CAN：CAN TX/RX 收发器引脚与终端电阻 | nRF52 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（Adafruit Feather nRF52840 · R03-018） |
| [r03-nrf52-pinout-019.md](./r03-nrf52-pinout-019.md) | 引脚映射 | nrf52 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | nRF52 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（nRF52840-DK · R03-019） |
| [r03-nrf52-pinout-020.md](./r03-nrf52-pinout-020.md) | 引脚映射 | nrf52 | CAN：CAN 隔离收发器与共模电感引脚 | nRF52 引脚映射速查表：CAN 隔离收发器与共模电感引脚（nRF52840 Dongle · R03-020） |
| [r03-nrf52-pinout-021.md](./r03-nrf52-pinout-021.md) | 引脚映射 | nrf52 | CAN：CAN 位定时与采样点时钟源引脚 | nRF52 引脚映射速查表：CAN 位定时与采样点时钟源引脚（nRF52832-DK · R03-021） |
| [r03-nrf52-pinout-022.md](./r03-nrf52-pinout-022.md) | 引脚映射 | nrf52 | CAN：CAN 过滤器与接收引脚复用 | nRF52 引脚映射速查表：CAN 过滤器与接收引脚复用（nRF52833-DK · R03-022） |
| [r03-nrf52-pinout-023.md](./r03-nrf52-pinout-023.md) | 引脚映射 | nrf52 | CAN：CAN 低功耗唤醒与待机控制引脚 | nRF52 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Seeed XIAO nRF52840 · R03-023） |
| [r03-nrf52-pinout-024.md](./r03-nrf52-pinout-024.md) | 引脚映射 | nrf52 | CAN：CAN 总线拓扑、分支长度与终端测量 | nRF52 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（Adafruit Feather nRF52840 · R03-024） |
| [r03-nrf52-pinout-025.md](./r03-nrf52-pinout-025.md) | 引脚映射 | nrf52 | CAN：CAN 错误帧与总线故障引脚排查 | nRF52 引脚映射速查表：CAN 错误帧与总线故障引脚排查（nRF52840-DK · R03-025） |
| [r03-nrf52-pinout-026.md](./r03-nrf52-pinout-026.md) | 引脚映射 | nrf52 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | nRF52 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（nRF52840 Dongle · R03-026） |
| [r03-nrf52-pinout-027.md](./r03-nrf52-pinout-027.md) | 引脚映射 | nrf52 | I2C：I2C 多实例引脚复用与重映射 | nRF52 引脚映射速查表：I2C 多实例引脚复用与重映射（nRF52832-DK · R03-027） |
| [r03-nrf52-periph-001.md](./r03-nrf52-periph-001.md) | 外设/寄存器 | nrf52 | SPI：SPI 四线 QSPI 控制与地址模式 | nRF52 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（nRF52840-DK · R03-001） |
| [r03-nrf52-periph-002.md](./r03-nrf52-periph-002.md) | 外设/寄存器 | nrf52 | UART：UART 控制寄存器与使能位配置 | nRF52 外设/寄存器速查表：UART 控制寄存器与使能位配置（nRF52840 Dongle · R03-002） |
| [r03-nrf52-periph-003.md](./r03-nrf52-periph-003.md) | 外设/寄存器 | nrf52 | UART：UART 波特率寄存器与误差计算 | nRF52 外设/寄存器速查表：UART 波特率寄存器与误差计算（nRF52832-DK · R03-003） |
| [r03-nrf52-periph-004.md](./r03-nrf52-periph-004.md) | 外设/寄存器 | nrf52 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | nRF52 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（nRF52833-DK · R03-004） |
| [r03-nrf52-periph-005.md](./r03-nrf52-periph-005.md) | 外设/寄存器 | nrf52 | UART：UART 中断使能与接收/发送中断 | nRF52 外设/寄存器速查表：UART 中断使能与接收/发送中断（Seeed XIAO nRF52840 · R03-005） |
| [r03-nrf52-periph-006.md](./r03-nrf52-periph-006.md) | 外设/寄存器 | nrf52 | UART：UART DMA 与 IDLE 断帧寄存器 | nRF52 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Adafruit Feather nRF52840 · R03-006） |
| [r03-nrf52-periph-007.md](./r03-nrf52-periph-007.md) | 外设/寄存器 | nrf52 | UART：UART 硬件流控 RTS/CTS 寄存器 | nRF52 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（nRF52840-DK · R03-007） |
| [r03-nrf52-periph-008.md](./r03-nrf52-periph-008.md) | 外设/寄存器 | nrf52 | UART：UART RS485 方向控制寄存器 | nRF52 外设/寄存器速查表：UART RS485 方向控制寄存器（nRF52840 Dongle · R03-008） |
| [r03-nrf52-periph-009.md](./r03-nrf52-periph-009.md) | 外设/寄存器 | nrf52 | UART：LPUART 低功耗时钟与唤醒寄存器 | nRF52 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（nRF52832-DK · R03-009） |
| [r03-nrf52-periph-010.md](./r03-nrf52-periph-010.md) | 外设/寄存器 | nrf52 | CAN：CAN 模式寄存器与初始化/正常模式 | nRF52 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（nRF52833-DK · R03-010） |
| [r03-nrf52-periph-011.md](./r03-nrf52-periph-011.md) | 外设/寄存器 | nrf52 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | nRF52 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Seeed XIAO nRF52840 · R03-011） |
| [r03-nrf52-periph-012.md](./r03-nrf52-periph-012.md) | 外设/寄存器 | nrf52 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | nRF52 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（Adafruit Feather nRF52840 · R03-012） |
| [r03-nrf52-periph-013.md](./r03-nrf52-periph-013.md) | 外设/寄存器 | nrf52 | CAN：CAN 接收过滤器与 FIFO 寄存器 | nRF52 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（nRF52840-DK · R03-013） |
| [r03-nrf52-periph-014.md](./r03-nrf52-periph-014.md) | 外设/寄存器 | nrf52 | CAN：CAN 中断使能与错误状态寄存器 | nRF52 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（nRF52840 Dongle · R03-014） |
| [r03-nrf52-periph-015.md](./r03-nrf52-periph-015.md) | 外设/寄存器 | nrf52 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | nRF52 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（nRF52832-DK · R03-015） |
| [r03-nrf52-periph-016.md](./r03-nrf52-periph-016.md) | 外设/寄存器 | nrf52 | CAN：CAN 2.0B 位定时与帧格式 | nRF52 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（nRF52833-DK · R03-016） |
| [r03-nrf52-periph-017.md](./r03-nrf52-periph-017.md) | 外设/寄存器 | nrf52 | CAN：CAN 收发器待机/使能与唤醒寄存器 | nRF52 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（Seeed XIAO nRF52840 · R03-017） |
| [r03-nrf52-periph-018.md](./r03-nrf52-periph-018.md) | 外设/寄存器 | nrf52 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | nRF52 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（Adafruit Feather nRF52840 · R03-018） |
| [r03-nrf52-periph-019.md](./r03-nrf52-periph-019.md) | 外设/寄存器 | nrf52 | I2C：I2C 地址寄存器与读写位配置 | nRF52 外设/寄存器速查表：I2C 地址寄存器与读写位配置（nRF52840-DK · R03-019） |
| [r03-nrf52-periph-020.md](./r03-nrf52-periph-020.md) | 外设/寄存器 | nrf52 | I2C：I2C 时钟分频/时序寄存器计算 | nRF52 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（nRF52840 Dongle · R03-020） |
| [r03-nrf52-periph-021.md](./r03-nrf52-periph-021.md) | 外设/寄存器 | nrf52 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | nRF52 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（nRF52832-DK · R03-021） |
| [r03-nrf52-periph-022.md](./r03-nrf52-periph-022.md) | 外设/寄存器 | nrf52 | I2C：I2C 中断使能、标志清除与服务函数 | nRF52 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（nRF52833-DK · R03-022） |
| [r03-nrf52-periph-023.md](./r03-nrf52-periph-023.md) | 外设/寄存器 | nrf52 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | nRF52 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（Seeed XIAO nRF52840 · R03-023） |
| [r03-nrf52-periph-024.md](./r03-nrf52-periph-024.md) | 外设/寄存器 | nrf52 | I2C：I2C 时钟拉伸与超时恢复寄存器 | nRF52 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（Adafruit Feather nRF52840 · R03-024） |
| [r03-nrf52-periph-025.md](./r03-nrf52-periph-025.md) | 外设/寄存器 | nrf52 | I2C：I2C 从机地址过滤与双地址配置 | nRF52 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（nRF52840-DK · R03-025） |
| [r03-nrf52-periph-026.md](./r03-nrf52-periph-026.md) | 外设/寄存器 | nrf52 | SPI：SPI 控制寄存器 CR1/CR2 配置 | nRF52 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（nRF52840 Dongle · R03-026） |
| [r03-nrf52-wiring-001.md](./r03-nrf52-wiring-001.md) | 模块接线 | nrf52 | UART：UART 多机通信与地址接线 | nRF52 模块接线速查表：UART 多机通信与地址接线（nRF52840-DK · R03-001） |
| [r03-nrf52-wiring-002.md](./r03-nrf52-wiring-002.md) | 模块接线 | nrf52 | CAN：CAN 收发器模块与 120Ω 终端 | nRF52 模块接线速查表：CAN 收发器模块与 120Ω 终端（nRF52840 Dongle · R03-002） |
| [r03-nrf52-wiring-003.md](./r03-nrf52-wiring-003.md) | 模块接线 | nrf52 | CAN：CAN 2.0B 收发器与分裂终端接线 | nRF52 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（nRF52832-DK · R03-003） |
| [r03-nrf52-wiring-004.md](./r03-nrf52-wiring-004.md) | 模块接线 | nrf52 | CAN：CAN 隔离收发器与隔离电源接线 | nRF52 模块接线速查表：CAN 隔离收发器与隔离电源接线（nRF52833-DK · R03-004） |
| [r03-nrf52-wiring-005.md](./r03-nrf52-wiring-005.md) | 模块接线 | nrf52 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | nRF52 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（Seeed XIAO nRF52840 · R03-005） |
| [r03-nrf52-wiring-006.md](./r03-nrf52-wiring-006.md) | 模块接线 | nrf52 | CAN：CAN 分支拓扑与终端电阻测量 | nRF52 模块接线速查表：CAN 分支拓扑与终端电阻测量（Adafruit Feather nRF52840 · R03-006） |
| [r03-nrf52-wiring-007.md](./r03-nrf52-wiring-007.md) | 模块接线 | nrf52 | CAN：CAN 与 MCU 共地/浪涌保护 | nRF52 模块接线速查表：CAN 与 MCU 共地/浪涌保护（nRF52840-DK · R03-007） |
| [r03-nrf52-wiring-008.md](./r03-nrf52-wiring-008.md) | 模块接线 | nrf52 | CAN：CAN USB 适配器与上位机接线 | nRF52 模块接线速查表：CAN USB 适配器与上位机接线（nRF52840 Dongle · R03-008） |
| [r03-nrf52-wiring-009.md](./r03-nrf52-wiring-009.md) | 模块接线 | nrf52 | CAN：CAN 唤醒/待机控制脚接线 | nRF52 模块接线速查表：CAN 唤醒/待机控制脚接线（nRF52832-DK · R03-009） |
| [r03-nrf52-wiring-010.md](./r03-nrf52-wiring-010.md) | 模块接线 | nrf52 | I2C：I2C OLED/传感器模块接线与上拉 | nRF52 模块接线速查表：I2C OLED/传感器模块接线与上拉（nRF52833-DK · R03-010） |
| [r03-nrf52-wiring-011.md](./r03-nrf52-wiring-011.md) | 模块接线 | nrf52 | I2C：I2C 多从机并联与地址冲突 | nRF52 模块接线速查表：I2C 多从机并联与地址冲突（Seeed XIAO nRF52840 · R03-011） |
| [r03-nrf52-wiring-012.md](./r03-nrf52-wiring-012.md) | 模块接线 | nrf52 | I2C：I2C 电平转换模块 3.3V/5V 接线 | nRF52 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（Adafruit Feather nRF52840 · R03-012） |
| [r03-nrf52-wiring-013.md](./r03-nrf52-wiring-013.md) | 模块接线 | nrf52 | I2C：I2C 长线延长器/缓冲器接线 | nRF52 模块接线速查表：I2C 长线延长器/缓冲器接线（nRF52840-DK · R03-013） |
| [r03-nrf52-toolchain-001.md](./r03-nrf52-toolchain-001.md) | 工具链命令 | nrf52 | CAN：CAN 固件烧录与回环测试命令 | nRF52 工具链命令速查表：CAN 固件烧录与回环测试命令（nRF52840-DK · R03-001） |
| [r03-nrf52-toolchain-002.md](./r03-nrf52-toolchain-002.md) | 工具链命令 | nrf52 | I2C：I2C 扫描与寄存器读写命令 | nRF52 工具链命令速查表：I2C 扫描与寄存器读写命令（nRF52840 Dongle · R03-002） |
| [r03-nrf52-toolchain-003.md](./r03-nrf52-toolchain-003.md) | 工具链命令 | nrf52 | I2C：I2C SDK 初始化与设备探测命令 | nRF52 工具链命令速查表：I2C SDK 初始化与设备探测命令（nRF52832-DK · R03-003） |
| [r03-nrf52-toolchain-004.md](./r03-nrf52-toolchain-004.md) | 工具链命令 | nrf52 | I2C：I2C 时钟/上拉测量与波形捕获 | nRF52 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（nRF52833-DK · R03-004） |
| [r03-nrf52-toolchain-005.md](./r03-nrf52-toolchain-005.md) | 工具链命令 | nrf52 | I2C：I2C 总线恢复 9 时钟命令与脚本 | nRF52 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Seeed XIAO nRF52840 · R03-005） |
| [r03-nrf52-toolchain-006.md](./r03-nrf52-toolchain-006.md) | 工具链命令 | nrf52 | I2C：I2C 逻辑分析仪解码与导出 | nRF52 工具链命令速查表：I2C 逻辑分析仪解码与导出（Adafruit Feather nRF52840 · R03-006） |
| [r03-nrf52-toolchain-007.md](./r03-nrf52-toolchain-007.md) | 工具链命令 | nrf52 | I2C：I2C 驱动编译与日志过滤命令 | nRF52 工具链命令速查表：I2C 驱动编译与日志过滤命令（nRF52840-DK · R03-007） |
| [r03-nrf52-toolchain-008.md](./r03-nrf52-toolchain-008.md) | 工具链命令 | nrf52 | I2C：I2C 从机地址扫描批量脚本 | nRF52 工具链命令速查表：I2C 从机地址扫描批量脚本（nRF52840 Dongle · R03-008） |
| [r03-nrf52-toolchain-009.md](./r03-nrf52-toolchain-009.md) | 工具链命令 | nrf52 | I2C：I2C 超时/错误码回归测试命令 | nRF52 工具链命令速查表：I2C 超时/错误码回归测试命令（nRF52832-DK · R03-009） |
| [r03-nrf52-toolchain-010.md](./r03-nrf52-toolchain-010.md) | 工具链命令 | nrf52 | SPI：SPI 回环/读写测试命令 | nRF52 工具链命令速查表：SPI 回环/读写测试命令（nRF52833-DK · R03-010） |
| [r03-nrf52-toolchain-011.md](./r03-nrf52-toolchain-011.md) | 工具链命令 | nrf52 | SPI：SPI SDK 主机初始化与传输命令 | nRF52 工具链命令速查表：SPI SDK 主机初始化与传输命令（Seeed XIAO nRF52840 · R03-011） |
| [r03-nrf52-toolchain-012.md](./r03-nrf52-toolchain-012.md) | 工具链命令 | nrf52 | SPI：SPI 逻辑分析仪模式解码命令 | nRF52 工具链命令速查表：SPI 逻辑分析仪模式解码命令（Adafruit Feather nRF52840 · R03-012） |
| [r03-nrf52-toolchain-013.md](./r03-nrf52-toolchain-013.md) | 工具链命令 | nrf52 | SPI：SPI Flash ID/读写擦除命令 | nRF52 工具链命令速查表：SPI Flash ID/读写擦除命令（nRF52840-DK · R03-013） |
| [r03-nrf52-toolchain-014.md](./r03-nrf52-toolchain-014.md) | 工具链命令 | nrf52 | SPI：SPI 时钟/CS 波形与示波器测量 | nRF52 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（nRF52840 Dongle · R03-014） |
| [r03-nrf52-toolchain-015.md](./r03-nrf52-toolchain-015.md) | 工具链命令 | nrf52 | SPI：SPI DMA 吞吐测试与性能命令 | nRF52 工具链命令速查表：SPI DMA 吞吐测试与性能命令（nRF52832-DK · R03-015） |
| [r03-nrf52-toolchain-016.md](./r03-nrf52-toolchain-016.md) | 工具链命令 | nrf52 | SPI：SPI 设备树/spidev 测试命令 | nRF52 工具链命令速查表：SPI 设备树/spidev 测试命令（nRF52833-DK · R03-016） |
| [r03-nrf52-toolchain-017.md](./r03-nrf52-toolchain-017.md) | 工具链命令 | nrf52 | SPI：SPI 错误日志与寄存器 dump 命令 | nRF52 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（Seeed XIAO nRF52840 · R03-017） |
| [r03-nrf52-toolchain-018.md](./r03-nrf52-toolchain-018.md) | 工具链命令 | nrf52 | UART：UART 串口工具与波特率测试命令 | nRF52 工具链命令速查表：UART 串口工具与波特率测试命令（Adafruit Feather nRF52840 · R03-018） |
| [r03-nrf52-toolchain-019.md](./r03-nrf52-toolchain-019.md) | 工具链命令 | nrf52 | UART：UART 日志捕获与时间戳命令 | nRF52 工具链命令速查表：UART 日志捕获与时间戳命令（nRF52840-DK · R03-019） |
| [r03-nrf52-toolchain-020.md](./r03-nrf52-toolchain-020.md) | 工具链命令 | nrf52 | UART：UART 回环/收发压力测试命令 | nRF52 工具链命令速查表：UART 回环/收发压力测试命令（nRF52840 Dongle · R03-020） |
| [r03-nrf52-toolchain-021.md](./r03-nrf52-toolchain-021.md) | 工具链命令 | nrf52 | UART：UART RS485 方向切换测试命令 | nRF52 工具链命令速查表：UART RS485 方向切换测试命令（nRF52832-DK · R03-021） |
| [r03-nrf52-error-001.md](./r03-nrf52-error-001.md) | 错误码 | nrf52 | I2C：I2C 电平/ESD 导致的随机错误 | nRF52 错误码速查表：I2C 电平/ESD 导致的随机错误（nRF52840-DK · R03-001） |
| [r03-nrf52-error-002.md](./r03-nrf52-error-002.md) | 错误码 | nrf52 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | nRF52 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（nRF52840 Dongle · R03-002） |
| [r03-nrf52-error-003.md](./r03-nrf52-error-003.md) | 错误码 | nrf52 | SPI：SPI 片选 CS 错误与 MODF | nRF52 错误码速查表：SPI 片选 CS 错误与 MODF（nRF52832-DK · R03-003） |
| [r03-nrf52-error-004.md](./r03-nrf52-error-004.md) | 错误码 | nrf52 | SPI：SPI 时钟过高/走线导致的误码 | nRF52 错误码速查表：SPI 时钟过高/走线导致的误码（nRF52833-DK · R03-004） |
| [r03-nrf52-error-005.md](./r03-nrf52-error-005.md) | 错误码 | nrf52 | SPI：SPI 接收溢出 OVR 与数据丢失 | nRF52 错误码速查表：SPI 接收溢出 OVR 与数据丢失（Seeed XIAO nRF52840 · R03-005） |
| [r03-nrf52-error-006.md](./r03-nrf52-error-006.md) | 错误码 | nrf52 | SPI：SPI DMA 缓冲/缓存一致性错误 | nRF52 错误码速查表：SPI DMA 缓冲/缓存一致性错误（Adafruit Feather nRF52840 · R03-006） |
| [r03-nrf52-error-007.md](./r03-nrf52-error-007.md) | 错误码 | nrf52 | SPI：SPI 多从机冲突与 MISO 争用 | nRF52 错误码速查表：SPI 多从机冲突与 MISO 争用（nRF52840-DK · R03-007） |
| [r03-nrf52-error-008.md](./r03-nrf52-error-008.md) | 错误码 | nrf52 | SPI：SPI Flash/屏初始化失败错误 | nRF52 错误码速查表：SPI Flash/屏初始化失败错误（nRF52840 Dongle · R03-008） |
| [r03-nrf52-error-009.md](./r03-nrf52-error-009.md) | 错误码 | nrf52 | SPI：SPI 电平转换/供电导致读回 0xFF | nRF52 错误码速查表：SPI 电平转换/供电导致读回 0xFF（nRF52832-DK · R03-009） |
| [r03-nrf52-error-010.md](./r03-nrf52-error-010.md) | 错误码 | nrf52 | UART：UART 帧错误 FE/噪声 NE 错误 | nRF52 错误码速查表：UART 帧错误 FE/噪声 NE 错误（nRF52833-DK · R03-010） |
| [r03-nrf52-error-011.md](./r03-nrf52-error-011.md) | 错误码 | nrf52 | UART：UART 溢出 ORE/接收丢失 | nRF52 错误码速查表：UART 溢出 ORE/接收丢失（Seeed XIAO nRF52840 · R03-011） |
| [r03-nrf52-error-012.md](./r03-nrf52-error-012.md) | 错误码 | nrf52 | UART：UART 校验错误 PE 与配置不匹配 | nRF52 错误码速查表：UART 校验错误 PE 与配置不匹配（Adafruit Feather nRF52840 · R03-012） |
| [r03-nrf52-error-013.md](./r03-nrf52-error-013.md) | 错误码 | nrf52 | UART：UART 波特率误差/乱码错误 | nRF52 错误码速查表：UART 波特率误差/乱码错误（nRF52840-DK · R03-013） |
| [r03-nrf52-error-014.md](./r03-nrf52-error-014.md) | 错误码 | nrf52 | UART：UART TX/RX 接反/未共地错误 | nRF52 错误码速查表：UART TX/RX 接反/未共地错误（nRF52840 Dongle · R03-014） |
| [r03-nrf52-error-015.md](./r03-nrf52-error-015.md) | 错误码 | nrf52 | UART：UART 流控 CTS 阻塞/死锁 | nRF52 错误码速查表：UART 流控 CTS 阻塞/死锁（nRF52832-DK · R03-015） |
| [r03-nrf52-api-001.md](./r03-nrf52-api-001.md) | API 对照 | nrf52 | SPI：SPI 不同 SDK 版本 API 差异 | nRF52 API 对照速查表：SPI 不同 SDK 版本 API 差异（nRF52840-DK · R03-001） |
| [r03-nrf52-api-002.md](./r03-nrf52-api-002.md) | API 对照 | nrf52 | UART：UART 初始化与引脚配置 API | nRF52 API 对照速查表：UART 初始化与引脚配置 API（nRF52840 Dongle · R03-002） |
| [r03-nrf52-api-003.md](./r03-nrf52-api-003.md) | API 对照 | nrf52 | UART：UART 轮询/中断收发 API | nRF52 API 对照速查表：UART 轮询/中断收发 API（nRF52832-DK · R03-003） |
| [r03-nrf52-api-004.md](./r03-nrf52-api-004.md) | API 对照 | nrf52 | UART：UART DMA 收发与空闲检测 API | nRF52 API 对照速查表：UART DMA 收发与空闲检测 API（nRF52833-DK · R03-004） |
| [r03-nrf52-api-005.md](./r03-nrf52-api-005.md) | API 对照 | nrf52 | UART：UART 流控/RS485 方向 API | nRF52 API 对照速查表：UART 流控/RS485 方向 API（Seeed XIAO nRF52840 · R03-005） |
| [r03-nrf52-api-006.md](./r03-nrf52-api-006.md) | API 对照 | nrf52 | UART：UART 错误回调与标志清除 API | nRF52 API 对照速查表：UART 错误回调与标志清除 API（Adafruit Feather nRF52840 · R03-006） |
| [r03-nrf52-api-007.md](./r03-nrf52-api-007.md) | API 对照 | nrf52 | UART：UART 环形缓冲/非阻塞 API | nRF52 API 对照速查表：UART 环形缓冲/非阻塞 API（nRF52840-DK · R03-007） |
| [r03-nrf52-api-008.md](./r03-nrf52-api-008.md) | API 对照 | nrf52 | UART：UART 低功耗唤醒 API | nRF52 API 对照速查表：UART 低功耗唤醒 API（nRF52840 Dongle · R03-008） |
| [r03-nrf52-api-009.md](./r03-nrf52-api-009.md) | API 对照 | nrf52 | UART：UART 不同 SDK 版本 API 差异 | nRF52 API 对照速查表：UART 不同 SDK 版本 API 差异（nRF52832-DK · R03-009） |
| [r03-nrf52-api-010.md](./r03-nrf52-api-010.md) | API 对照 | nrf52 | CAN：CAN 控制器初始化与位定时 API | nRF52 API 对照速查表：CAN 控制器初始化与位定时 API（nRF52833-DK · R03-010） |
| [r03-nrf52-api-011.md](./r03-nrf52-api-011.md) | API 对照 | nrf52 | CAN：CAN 报文发送 API | nRF52 API 对照速查表：CAN 报文发送 API（Seeed XIAO nRF52840 · R03-011） |
| [r03-nrf52-api-012.md](./r03-nrf52-api-012.md) | API 对照 | nrf52 | CAN：CAN 报文接收与过滤器 API | nRF52 API 对照速查表：CAN 报文接收与过滤器 API（Adafruit Feather nRF52840 · R03-012） |
| [r03-nrf52-api-013.md](./r03-nrf52-api-013.md) | API 对照 | nrf52 | CAN：CAN 中断/回调与错误处理 API | nRF52 API 对照速查表：CAN 中断/回调与错误处理 API（nRF52840-DK · R03-013） |
| [r03-nrf52-api-014.md](./r03-nrf52-api-014.md) | API 对照 | nrf52 | CAN：CAN 错误状态/恢复 API | nRF52 API 对照速查表：CAN 错误状态/恢复 API（nRF52840 Dongle · R03-014） |
| [r03-nrf52-api-015.md](./r03-nrf52-api-015.md) | API 对照 | nrf52 | CAN：CAN 2.0B 帧格式与发送 API | nRF52 API 对照速查表：CAN 2.0B 帧格式与发送 API（nRF52832-DK · R03-015） |
| [r03-nrf52-porting-001.md](./r03-nrf52-porting-001.md) | 移植/验证 | nrf52 | UART：UART 低功耗/LPUART 迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——UART 低功耗/LPUART 迁移（nRF54 → nRF52 · R03-001） |
| [r03-nrf52-porting-002.md](./r03-nrf52-porting-002.md) | 移植/验证 | nrf52 | CAN：CAN 控制器/BTR 位定时迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——CAN 控制器/BTR 位定时迁移（nRF54 → nRF52 · R03-002） |
| [r03-nrf52-porting-003.md](./r03-nrf52-porting-003.md) | 移植/验证 | nrf52 | CAN：CAN 过滤器/邮箱/FIFO 迁移 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——CAN 过滤器/邮箱/FIFO 迁移（ESP32-S3 → nRF52 · R03-003） |
| [r03-nrf52-porting-004.md](./r03-nrf52-porting-004.md) | 移植/验证 | nrf52 | CAN：CAN 收发器/终端/隔离迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——CAN 收发器/终端/隔离迁移（nRF54 → nRF52 · R03-004） |
| [r03-nrf52-porting-005.md](./r03-nrf52-porting-005.md) | 移植/验证 | nrf52 | CAN：CAN 中断/错误状态迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——CAN 中断/错误状态迁移（nRF54 → nRF52 · R03-005） |
| [r03-nrf52-porting-006.md](./r03-nrf52-porting-006.md) | 移植/验证 | nrf52 | CAN：CAN 2.0B 升级迁移 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——CAN 2.0B 升级迁移（nRF5340 → nRF52 · R03-006） |
| [r03-nrf52-porting-007.md](./r03-nrf52-porting-007.md) | 移植/验证 | nrf52 | CAN：CAN 协议栈/CANopen/UDS 迁移 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——CAN 协议栈/CANopen/UDS 迁移（nRF5340 → nRF52 · R03-007） |
| [r03-nrf52-porting-008.md](./r03-nrf52-porting-008.md) | 移植/验证 | nrf52 | CAN：CAN 收发器待机/低功耗迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——CAN 收发器待机/低功耗迁移（nRF54 → nRF52 · R03-008） |
| [r03-nrf52-porting-009.md](./r03-nrf52-porting-009.md) | 移植/验证 | nrf52 | CAN：CAN 错误恢复/总线关闭迁移 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——CAN 错误恢复/总线关闭迁移（nRF5340 → nRF52 · R03-009） |
| [r03-nrf52-porting-010.md](./r03-nrf52-porting-010.md) | 移植/验证 | nrf52 | I2C：I2C 主机 API/寄存器迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——I2C 主机 API/寄存器迁移（nRF54 → nRF52 · R03-010） |
| [r03-nrf52-porting-011.md](./r03-nrf52-porting-011.md) | 移植/验证 | nrf52 | I2C：I2C 引脚/上拉/电平迁移 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——I2C 引脚/上拉/电平迁移（nRF54 → nRF52 · R03-011） |
| [r03-nrf52-porting-012.md](./r03-nrf52-porting-012.md) | 移植/验证 | nrf52 | I2C：I2C 时钟/时序与地址迁移 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——I2C 时钟/时序与地址迁移（nRF5340 → nRF52 · R03-012） |
| [r03-nrf52-porting-013.md](./r03-nrf52-porting-013.md) | 移植/验证 | nrf52 | I2C：I2C 中断/DMA 迁移 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——I2C 中断/DMA 迁移（ESP32-S3 → nRF52 · R03-013） |
| [r03-nrf53-pinout-001.md](./r03-nrf53-pinout-001.md) | 引脚映射 | nrf53 | SPI：SPI 多从机 CS 引脚与片选扩展 | nRF5340 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（nRF5340-DK · R03-001） |
| [r03-nrf53-pinout-002.md](./r03-nrf53-pinout-002.md) | 引脚映射 | nrf53 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | nRF5340 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（nRF5340 Audio DK · R03-002） |
| [r03-nrf53-pinout-003.md](./r03-nrf53-pinout-003.md) | 引脚映射 | nrf53 | SPI：SPI DMA 通道与引脚复用 | nRF5340 引脚映射速查表：SPI DMA 通道与引脚复用（nRF5340 Dongle · R03-003） |
| [r03-nrf53-pinout-004.md](./r03-nrf53-pinout-004.md) | 引脚映射 | nrf53 | SPI：SPI Flash/存储启动占用引脚避让 | nRF5340 引脚映射速查表：SPI Flash/存储启动占用引脚避让（Nordic Thingy:53 · R03-004） |
| [r03-nrf53-pinout-005.md](./r03-nrf53-pinout-005.md) | 引脚映射 | nrf53 | SPI：SPI 串联电阻与电平转换引脚 | nRF5340 引脚映射速查表：SPI 串联电阻与电平转换引脚（nRF5340 SoC（QKAA） · R03-005） |
| [r03-nrf53-pinout-006.md](./r03-nrf53-pinout-006.md) | 引脚映射 | nrf53 | SPI：SPI 菊花链与移位寄存器接线引脚 | nRF5340 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（nRF5340-DK · R03-006） |
| [r03-nrf53-pinout-007.md](./r03-nrf53-pinout-007.md) | 引脚映射 | nrf53 | UART：UART TX/RX 交叉与调试串口引脚 | nRF5340 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（nRF5340 Audio DK · R03-007） |
| [r03-nrf53-pinout-008.md](./r03-nrf53-pinout-008.md) | 引脚映射 | nrf53 | UART：UART RTS/CTS 硬件流控引脚 | nRF5340 引脚映射速查表：UART RTS/CTS 硬件流控引脚（nRF5340 Dongle · R03-008） |
| [r03-nrf53-pinout-009.md](./r03-nrf53-pinout-009.md) | 引脚映射 | nrf53 | UART：UART RS232/RS485 收发器与方向引脚 | nRF5340 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Nordic Thingy:53 · R03-009） |
| [r03-nrf53-pinout-010.md](./r03-nrf53-pinout-010.md) | 引脚映射 | nrf53 | UART：UART 自动下载与 BOOT 控制引脚 | nRF5340 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（nRF5340 SoC（QKAA） · R03-010） |
| [r03-nrf53-periph-001.md](./r03-nrf53-periph-001.md) | 外设/寄存器 | nrf53 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | nRF5340 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（nRF5340-DK · R03-001） |
| [r03-nrf53-periph-002.md](./r03-nrf53-periph-002.md) | 外设/寄存器 | nrf53 | UART：UART 中断使能与接收/发送中断 | nRF5340 外设/寄存器速查表：UART 中断使能与接收/发送中断（nRF5340 Audio DK · R03-002） |
| [r03-nrf53-periph-003.md](./r03-nrf53-periph-003.md) | 外设/寄存器 | nrf53 | UART：UART DMA 与 IDLE 断帧寄存器 | nRF5340 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（nRF5340 Dongle · R03-003） |
| [r03-nrf53-periph-004.md](./r03-nrf53-periph-004.md) | 外设/寄存器 | nrf53 | UART：UART 硬件流控 RTS/CTS 寄存器 | nRF5340 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（Nordic Thingy:53 · R03-004） |
| [r03-nrf53-periph-005.md](./r03-nrf53-periph-005.md) | 外设/寄存器 | nrf53 | UART：UART RS485 方向控制寄存器 | nRF5340 外设/寄存器速查表：UART RS485 方向控制寄存器（nRF5340 SoC（QKAA） · R03-005） |
| [r03-nrf53-periph-006.md](./r03-nrf53-periph-006.md) | 外设/寄存器 | nrf53 | UART：LPUART 低功耗时钟与唤醒寄存器 | nRF5340 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（nRF5340-DK · R03-006） |
| [r03-nrf53-periph-007.md](./r03-nrf53-periph-007.md) | 外设/寄存器 | nrf53 | CAN：CAN 模式寄存器与初始化/正常模式 | nRF5340 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（nRF5340 Audio DK · R03-007） |
| [r03-nrf53-periph-008.md](./r03-nrf53-periph-008.md) | 外设/寄存器 | nrf53 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | nRF5340 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（nRF5340 Dongle · R03-008） |
| [r03-nrf53-periph-009.md](./r03-nrf53-periph-009.md) | 外设/寄存器 | nrf53 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | nRF5340 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（Nordic Thingy:53 · R03-009） |
| [r03-nrf53-periph-010.md](./r03-nrf53-periph-010.md) | 外设/寄存器 | nrf53 | CAN：CAN 接收过滤器与 FIFO 寄存器 | nRF5340 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（nRF5340 SoC（QKAA） · R03-010） |
| [r03-nrf53-wiring-001.md](./r03-nrf53-wiring-001.md) | 模块接线 | nrf53 | CAN：CAN 隔离收发器与隔离电源接线 | nRF5340 模块接线速查表：CAN 隔离收发器与隔离电源接线（nRF5340-DK · R03-001） |
| [r03-nrf53-wiring-002.md](./r03-nrf53-wiring-002.md) | 模块接线 | nrf53 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | nRF5340 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（nRF5340 Audio DK · R03-002） |
| [r03-nrf53-wiring-003.md](./r03-nrf53-wiring-003.md) | 模块接线 | nrf53 | CAN：CAN 分支拓扑与终端电阻测量 | nRF5340 模块接线速查表：CAN 分支拓扑与终端电阻测量（nRF5340 Dongle · R03-003） |
| [r03-nrf53-wiring-004.md](./r03-nrf53-wiring-004.md) | 模块接线 | nrf53 | CAN：CAN 与 MCU 共地/浪涌保护 | nRF5340 模块接线速查表：CAN 与 MCU 共地/浪涌保护（Nordic Thingy:53 · R03-004） |
| [r03-nrf53-wiring-005.md](./r03-nrf53-wiring-005.md) | 模块接线 | nrf53 | CAN：CAN USB 适配器与上位机接线 | nRF5340 模块接线速查表：CAN USB 适配器与上位机接线（nRF5340 SoC（QKAA） · R03-005） |
| [r03-nrf53-toolchain-001.md](./r03-nrf53-toolchain-001.md) | 工具链命令 | nrf53 | I2C：I2C 时钟/上拉测量与波形捕获 | nRF5340 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（nRF5340-DK · R03-001） |
| [r03-nrf53-toolchain-002.md](./r03-nrf53-toolchain-002.md) | 工具链命令 | nrf53 | I2C：I2C 总线恢复 9 时钟命令与脚本 | nRF5340 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（nRF5340 Audio DK · R03-002） |
| [r03-nrf53-toolchain-003.md](./r03-nrf53-toolchain-003.md) | 工具链命令 | nrf53 | I2C：I2C 逻辑分析仪解码与导出 | nRF5340 工具链命令速查表：I2C 逻辑分析仪解码与导出（nRF5340 Dongle · R03-003） |
| [r03-nrf53-toolchain-004.md](./r03-nrf53-toolchain-004.md) | 工具链命令 | nrf53 | I2C：I2C 驱动编译与日志过滤命令 | nRF5340 工具链命令速查表：I2C 驱动编译与日志过滤命令（Nordic Thingy:53 · R03-004） |
| [r03-nrf53-toolchain-005.md](./r03-nrf53-toolchain-005.md) | 工具链命令 | nrf53 | I2C：I2C 从机地址扫描批量脚本 | nRF5340 工具链命令速查表：I2C 从机地址扫描批量脚本（nRF5340 SoC（QKAA） · R03-005） |
| [r03-nrf53-toolchain-006.md](./r03-nrf53-toolchain-006.md) | 工具链命令 | nrf53 | I2C：I2C 超时/错误码回归测试命令 | nRF5340 工具链命令速查表：I2C 超时/错误码回归测试命令（nRF5340-DK · R03-006） |
| [r03-nrf53-toolchain-007.md](./r03-nrf53-toolchain-007.md) | 工具链命令 | nrf53 | SPI：SPI 回环/读写测试命令 | nRF5340 工具链命令速查表：SPI 回环/读写测试命令（nRF5340 Audio DK · R03-007） |
| [r03-nrf53-toolchain-008.md](./r03-nrf53-toolchain-008.md) | 工具链命令 | nrf53 | SPI：SPI SDK 主机初始化与传输命令 | nRF5340 工具链命令速查表：SPI SDK 主机初始化与传输命令（nRF5340 Dongle · R03-008） |
| [r03-nrf53-error-001.md](./r03-nrf53-error-001.md) | 错误码 | nrf53 | SPI：SPI 时钟过高/走线导致的误码 | nRF5340 错误码速查表：SPI 时钟过高/走线导致的误码（nRF5340-DK · R03-001） |
| [r03-nrf53-error-002.md](./r03-nrf53-error-002.md) | 错误码 | nrf53 | SPI：SPI 接收溢出 OVR 与数据丢失 | nRF5340 错误码速查表：SPI 接收溢出 OVR 与数据丢失（nRF5340 Audio DK · R03-002） |
| [r03-nrf53-error-003.md](./r03-nrf53-error-003.md) | 错误码 | nrf53 | SPI：SPI DMA 缓冲/缓存一致性错误 | nRF5340 错误码速查表：SPI DMA 缓冲/缓存一致性错误（nRF5340 Dongle · R03-003） |
| [r03-nrf53-error-004.md](./r03-nrf53-error-004.md) | 错误码 | nrf53 | SPI：SPI 多从机冲突与 MISO 争用 | nRF5340 错误码速查表：SPI 多从机冲突与 MISO 争用（Nordic Thingy:53 · R03-004） |
| [r03-nrf53-error-005.md](./r03-nrf53-error-005.md) | 错误码 | nrf53 | SPI：SPI Flash/屏初始化失败错误 | nRF5340 错误码速查表：SPI Flash/屏初始化失败错误（nRF5340 SoC（QKAA） · R03-005） |
| [r03-nrf53-error-006.md](./r03-nrf53-error-006.md) | 错误码 | nrf53 | SPI：SPI 电平转换/供电导致读回 0xFF | nRF5340 错误码速查表：SPI 电平转换/供电导致读回 0xFF（nRF5340-DK · R03-006） |
| [r03-nrf53-api-001.md](./r03-nrf53-api-001.md) | API 对照 | nrf53 | UART：UART DMA 收发与空闲检测 API | nRF5340 API 对照速查表：UART DMA 收发与空闲检测 API（nRF5340-DK · R03-001） |
| [r03-nrf53-api-002.md](./r03-nrf53-api-002.md) | API 对照 | nrf53 | UART：UART 流控/RS485 方向 API | nRF5340 API 对照速查表：UART 流控/RS485 方向 API（nRF5340 Audio DK · R03-002） |
| [r03-nrf53-api-003.md](./r03-nrf53-api-003.md) | API 对照 | nrf53 | UART：UART 错误回调与标志清除 API | nRF5340 API 对照速查表：UART 错误回调与标志清除 API（nRF5340 Dongle · R03-003） |
| [r03-nrf53-api-004.md](./r03-nrf53-api-004.md) | API 对照 | nrf53 | UART：UART 环形缓冲/非阻塞 API | nRF5340 API 对照速查表：UART 环形缓冲/非阻塞 API（Nordic Thingy:53 · R03-004） |
| [r03-nrf53-api-005.md](./r03-nrf53-api-005.md) | API 对照 | nrf53 | UART：UART 低功耗唤醒 API | nRF5340 API 对照速查表：UART 低功耗唤醒 API（nRF5340 SoC（QKAA） · R03-005） |
| [r03-nrf53-api-006.md](./r03-nrf53-api-006.md) | API 对照 | nrf53 | UART：UART 不同 SDK 版本 API 差异 | nRF5340 API 对照速查表：UART 不同 SDK 版本 API 差异（nRF5340-DK · R03-006） |
| [r03-nrf53-porting-001.md](./r03-nrf53-porting-001.md) | 移植/验证 | nrf53 | CAN：CAN 收发器/终端/隔离迁移 | nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——CAN 收发器/终端/隔离迁移（nRF54 → nRF5340 · R03-001） |
| [r03-nrf53-porting-002.md](./r03-nrf53-porting-002.md) | 移植/验证 | nrf53 | CAN：CAN 中断/错误状态迁移 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——CAN 中断/错误状态迁移（ESP32-S3 → nRF5340 · R03-002） |
| [r03-nrf53-porting-003.md](./r03-nrf53-porting-003.md) | 移植/验证 | nrf53 | CAN：CAN 2.0B 升级迁移 | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——CAN 2.0B 升级迁移（nRF52 → nRF5340 · R03-003） |
| [r03-nrf53-porting-004.md](./r03-nrf53-porting-004.md) | 移植/验证 | nrf53 | CAN：CAN 协议栈/CANopen/UDS 迁移 | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——CAN 协议栈/CANopen/UDS 迁移（nRF52 → nRF5340 · R03-004） |
| [r03-nrf53-porting-005.md](./r03-nrf53-porting-005.md) | 移植/验证 | nrf53 | CAN：CAN 收发器待机/低功耗迁移 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——CAN 收发器待机/低功耗迁移（ESP32-S3 → nRF5340 · R03-005） |
| [r03-nrf54-pinout-001.md](./r03-nrf54-pinout-001.md) | 引脚映射 | nrf54 | CAN：CAN 位定时与采样点时钟源引脚 | nRF54 引脚映射速查表：CAN 位定时与采样点时钟源引脚（nRF54L15 DK · R03-001） |
| [r03-nrf54-pinout-002.md](./r03-nrf54-pinout-002.md) | 引脚映射 | nrf54 | CAN：CAN 过滤器与接收引脚复用 | nRF54 引脚映射速查表：CAN 过滤器与接收引脚复用（nRF54L15（QFN/USB） · R03-002） |
| [r03-nrf54-pinout-003.md](./r03-nrf54-pinout-003.md) | 引脚映射 | nrf54 | CAN：CAN 低功耗唤醒与待机控制引脚 | nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（nRF54H20 DK · R03-003） |
| [r03-nrf54-pinout-004.md](./r03-nrf54-pinout-004.md) | 引脚映射 | nrf54 | CAN：CAN 总线拓扑、分支长度与终端测量 | nRF54 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（nRF54L10 · R03-004） |
| [r03-nrf54-pinout-005.md](./r03-nrf54-pinout-005.md) | 引脚映射 | nrf54 | CAN：CAN 错误帧与总线故障引脚排查 | nRF54 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Seeed XIAO nRF54L15 · R03-005） |
| [r03-nrf54-pinout-006.md](./r03-nrf54-pinout-006.md) | 引脚映射 | nrf54 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | nRF54 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（nRF54L15 DK · R03-006） |
| [r03-nrf54-pinout-007.md](./r03-nrf54-pinout-007.md) | 引脚映射 | nrf54 | I2C：I2C 多实例引脚复用与重映射 | nRF54 引脚映射速查表：I2C 多实例引脚复用与重映射（nRF54L15（QFN/USB） · R03-007） |
| [r03-nrf54-pinout-008.md](./r03-nrf54-pinout-008.md) | 引脚映射 | nrf54 | I2C：I2C 开漏输出与 5V 电平转换引脚 | nRF54 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（nRF54H20 DK · R03-008） |
| [r03-nrf54-periph-001.md](./r03-nrf54-periph-001.md) | 外设/寄存器 | nrf54 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | nRF54 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（nRF54L15 DK · R03-001） |
| [r03-nrf54-periph-002.md](./r03-nrf54-periph-002.md) | 外设/寄存器 | nrf54 | I2C：I2C 中断使能、标志清除与服务函数 | nRF54 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（nRF54L15（QFN/USB） · R03-002） |
| [r03-nrf54-periph-003.md](./r03-nrf54-periph-003.md) | 外设/寄存器 | nrf54 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | nRF54 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（nRF54H20 DK · R03-003） |
| [r03-nrf54-periph-004.md](./r03-nrf54-periph-004.md) | 外设/寄存器 | nrf54 | I2C：I2C 时钟拉伸与超时恢复寄存器 | nRF54 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（nRF54L10 · R03-004） |
| [r03-nrf54-periph-005.md](./r03-nrf54-periph-005.md) | 外设/寄存器 | nrf54 | I2C：I2C 从机地址过滤与双地址配置 | nRF54 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（Seeed XIAO nRF54L15 · R03-005） |
| [r03-nrf54-periph-006.md](./r03-nrf54-periph-006.md) | 外设/寄存器 | nrf54 | SPI：SPI 控制寄存器 CR1/CR2 配置 | nRF54 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（nRF54L15 DK · R03-006） |
| [r03-nrf54-periph-007.md](./r03-nrf54-periph-007.md) | 外设/寄存器 | nrf54 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | nRF54 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（nRF54L15（QFN/USB） · R03-007） |
| [r03-nrf54-periph-008.md](./r03-nrf54-periph-008.md) | 外设/寄存器 | nrf54 | SPI：SPI 波特率预分频与时钟模式 | nRF54 外设/寄存器速查表：SPI 波特率预分频与时钟模式（nRF54H20 DK · R03-008） |
| [r03-nrf54-wiring-001.md](./r03-nrf54-wiring-001.md) | 模块接线 | nrf54 | SPI：SPI 电平转换与串联电阻接线 | nRF54 模块接线速查表：SPI 电平转换与串联电阻接线（nRF54L15 DK · R03-001） |
| [r03-nrf54-wiring-002.md](./r03-nrf54-wiring-002.md) | 模块接线 | nrf54 | SPI：SPI 逻辑分析仪与示波器接线 | nRF54 模块接线速查表：SPI 逻辑分析仪与示波器接线（nRF54L15（QFN/USB） · R03-002） |
| [r03-nrf54-wiring-003.md](./r03-nrf54-wiring-003.md) | 模块接线 | nrf54 | SPI：SPI 长线/背板与时钟完整性 | nRF54 模块接线速查表：SPI 长线/背板与时钟完整性（nRF54H20 DK · R03-003） |
| [r03-nrf54-wiring-004.md](./r03-nrf54-wiring-004.md) | 模块接线 | nrf54 | SPI：SPI 移位寄存器/数码管扩展接线 | nRF54 模块接线速查表：SPI 移位寄存器/数码管扩展接线（nRF54L10 · R03-004） |
| [r03-nrf54-toolchain-001.md](./r03-nrf54-toolchain-001.md) | 工具链命令 | nrf54 | UART：UART RS485 方向切换测试命令 | nRF54 工具链命令速查表：UART RS485 方向切换测试命令（nRF54L15 DK · R03-001） |
| [r03-nrf54-toolchain-002.md](./r03-nrf54-toolchain-002.md) | 工具链命令 | nrf54 | UART：UART DMA/中断吞吐测试命令 | nRF54 工具链命令速查表：UART DMA/中断吞吐测试命令（nRF54L15（QFN/USB） · R03-002） |
| [r03-nrf54-toolchain-003.md](./r03-nrf54-toolchain-003.md) | 工具链命令 | nrf54 | UART：UART 固件烧录与自动下载命令 | nRF54 工具链命令速查表：UART 固件烧录与自动下载命令（nRF54H20 DK · R03-003） |
| [r03-nrf54-toolchain-004.md](./r03-nrf54-toolchain-004.md) | 工具链命令 | nrf54 | UART：UART 线序/电平测量命令 | nRF54 工具链命令速查表：UART 线序/电平测量命令（nRF54L10 · R03-004） |
| [r03-nrf54-toolchain-005.md](./r03-nrf54-toolchain-005.md) | 工具链命令 | nrf54 | UART：UART 协议解析与校验脚本命令 | nRF54 工具链命令速查表：UART 协议解析与校验脚本命令（Seeed XIAO nRF54L15 · R03-005） |
| [r03-nrf54-toolchain-006.md](./r03-nrf54-toolchain-006.md) | 工具链命令 | nrf54 | CAN：CAN 接口配置与 bitrate 设置命令 | nRF54 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（nRF54L15 DK · R03-006） |
| [r03-nrf54-error-001.md](./r03-nrf54-error-001.md) | 错误码 | nrf54 | CAN：CAN 波特率不匹配与错误被动 | nRF54 错误码速查表：CAN 波特率不匹配与错误被动（nRF54L15 DK · R03-001） |
| [r03-nrf54-error-002.md](./r03-nrf54-error-002.md) | 错误码 | nrf54 | CAN：CAN 过滤器/FIFO 溢出丢帧 | nRF54 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（nRF54L15（QFN/USB） · R03-002） |
| [r03-nrf54-error-003.md](./r03-nrf54-error-003.md) | 错误码 | nrf54 | CAN：CAN 仲裁丢失与优先级反转 | nRF54 错误码速查表：CAN 仲裁丢失与优先级反转（nRF54H20 DK · R03-003） |
| [r03-nrf54-error-004.md](./r03-nrf54-error-004.md) | 错误码 | nrf54 | CAN：CAN 收发器待机/电平错误 | nRF54 错误码速查表：CAN 收发器待机/电平错误（nRF54L10 · R03-004） |
| [r03-nrf54-error-005.md](./r03-nrf54-error-005.md) | 错误码 | nrf54 | CAN：CAN 隔离器/共模干扰错误 | nRF54 错误码速查表：CAN 隔离器/共模干扰错误（Seeed XIAO nRF54L15 · R03-005） |
| [r03-nrf54-api-001.md](./r03-nrf54-api-001.md) | API 对照 | nrf54 | I2C：I2C 中断/回调与异步传输 API | nRF54 API 对照速查表：I2C 中断/回调与异步传输 API（nRF54L15 DK · R03-001） |
| [r03-nrf54-api-002.md](./r03-nrf54-api-002.md) | API 对照 | nrf54 | I2C：I2C DMA 传输与超时 API | nRF54 API 对照速查表：I2C DMA 传输与超时 API（nRF54L15（QFN/USB） · R03-002） |
| [r03-nrf54-api-003.md](./r03-nrf54-api-003.md) | API 对照 | nrf54 | I2C：I2C 从机模式与回调 API | nRF54 API 对照速查表：I2C 从机模式与回调 API（nRF54H20 DK · R03-003） |
| [r03-nrf54-api-004.md](./r03-nrf54-api-004.md) | API 对照 | nrf54 | I2C：I2C 总线复位/错误恢复 API | nRF54 API 对照速查表：I2C 总线复位/错误恢复 API（nRF54L10 · R03-004） |
| [r03-nrf54-api-005.md](./r03-nrf54-api-005.md) | API 对照 | nrf54 | I2C：I2C 不同 SDK 版本 API 差异 | nRF54 API 对照速查表：I2C 不同 SDK 版本 API 差异（Seeed XIAO nRF54L15 · R03-005） |
| [r03-nrf54-porting-001.md](./r03-nrf54-porting-001.md) | 移植/验证 | nrf54 | SPI：SPI DMA/中断迁移 | nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——SPI DMA/中断迁移（nRF5340 → nRF54 · R03-001） |
| [r03-nrf54-porting-002.md](./r03-nrf54-porting-002.md) | 移植/验证 | nrf54 | SPI：SPI 多从机/设备模型迁移 | nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——SPI 多从机/设备模型迁移（ESP32-S3 → nRF54 · R03-002） |
| [r03-nrf54-porting-003.md](./r03-nrf54-porting-003.md) | 移植/验证 | nrf54 | SPI：SPI Flash/屏驱动迁移 | nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——SPI Flash/屏驱动迁移（nRF5340 → nRF54 · R03-003） |
| [r03-nrf54-porting-004.md](./r03-nrf54-porting-004.md) | 移植/验证 | nrf54 | SPI：SPI 错误处理与重试迁移 | nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——SPI 错误处理与重试迁移（ESP32-S3 → nRF54 · R03-004） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 250 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 4 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 31 |
| PWM/定时输出 | 39 |
| 电源/低功耗 | 50 |
| 电机/执行器 | 69 |
| 电池/充电管理 | 61 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| nrf52 | 130 | 引脚映射 27、外设/寄存器 26、模块接线 13、工具链命令 21、错误码 15、API 对照 15、移植/验证 13 |
| nrf53 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |
| nrf54 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 4、工具链命令 6、错误码 5、API 对照 5、移植/验证 4 |
| nrf-cross | 30 | 引脚映射 5、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-nrf-cross-pinout-001.md](./r04-nrf-cross-pinout-001.md) | 引脚映射 | nrf-cross | 电池/充电管理：低功耗续航与休眠（引脚与电气） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：低功耗续航与休眠（引脚与电气）（nRF52 ↔ nRF5340 · R04-001） |
| [r04-nrf-cross-pinout-002.md](./r04-nrf-cross-pinout-002.md) | 引脚映射 | nrf-cross | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（nRF52 ↔ nRF54 · R04-002） |
| [r04-nrf-cross-pinout-003.md](./r04-nrf-cross-pinout-003.md) | 引脚映射 | nrf-cross | ADC/模拟采样：ADC 参考电压与去耦（引脚与电气） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（nRF5340 ↔ nRF54 · R04-003） |
| [r04-nrf-cross-pinout-004.md](./r04-nrf-cross-pinout-004.md) | 引脚映射 | nrf-cross | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（nRF52 ↔ nRF5340 · R04-004） |
| [r04-nrf-cross-pinout-005.md](./r04-nrf-cross-pinout-005.md) | 引脚映射 | nrf-cross | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（nRF52 ↔ nRF54 · R04-005） |
| [r04-nrf-cross-periph-001.md](./r04-nrf-cross-periph-001.md) | 外设/寄存器 | nrf-cross | 电池/充电管理：NTC 温度采样（寄存器与配置） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF5340 ↔ nRF54 · R04-001） |
| [r04-nrf-cross-periph-002.md](./r04-nrf-cross-periph-002.md) | 外设/寄存器 | nrf-cross | 电池/充电管理：欠压与过流保护（寄存器与配置） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（nRF52 ↔ nRF5340 · R04-002） |
| [r04-nrf-cross-periph-003.md](./r04-nrf-cross-periph-003.md) | 外设/寄存器 | nrf-cross | 电池/充电管理：电池保护板与均衡（寄存器与配置） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（nRF52 ↔ nRF54 · R04-003） |
| [r04-nrf-cross-periph-004.md](./r04-nrf-cross-periph-004.md) | 外设/寄存器 | nrf-cross | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（nRF5340 ↔ nRF54 · R04-004） |
| [r04-nrf-cross-periph-005.md](./r04-nrf-cross-periph-005.md) | 外设/寄存器 | nrf-cross | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（nRF52 ↔ nRF5340 · R04-005） |
| [r04-nrf-cross-periph-006.md](./r04-nrf-cross-periph-006.md) | 外设/寄存器 | nrf-cross | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（nRF52 ↔ nRF54 · R04-006） |
| [r04-nrf-cross-wiring-001.md](./r04-nrf-cross-wiring-001.md) | 模块接线 | nrf-cross | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（nRF52 ↔ nRF54 · R04-001） |
| [r04-nrf-cross-wiring-002.md](./r04-nrf-cross-wiring-002.md) | 模块接线 | nrf-cross | PWM/定时输出：PWM 调光与限流（接线与保护） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：PWM 调光与限流（接线与保护）（nRF5340 ↔ nRF54 · R04-002） |
| [r04-nrf-cross-wiring-003.md](./r04-nrf-cross-wiring-003.md) | 模块接线 | nrf-cross | PWM/定时输出：PWM 输入捕获与编码器（接线与保护） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（nRF52 ↔ nRF5340 · R04-003） |
| [r04-nrf-cross-toolchain-001.md](./r04-nrf-cross-toolchain-001.md) | 工具链命令 | nrf-cross | 电源/低功耗：核心电压与电源域（命令与验证） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：核心电压与电源域（命令与验证）（nRF52 ↔ nRF5340 · R04-001） |
| [r04-nrf-cross-toolchain-002.md](./r04-nrf-cross-toolchain-002.md) | 工具链命令 | nrf-cross | 电源/低功耗：电流采样与功耗测量（命令与验证） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：电流采样与功耗测量（命令与验证）（nRF52 ↔ nRF54 · R04-002） |
| [r04-nrf-cross-toolchain-003.md](./r04-nrf-cross-toolchain-003.md) | 工具链命令 | nrf-cross | 电源/低功耗：保险丝与反接保护（命令与验证） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：保险丝与反接保护（命令与验证）（nRF5340 ↔ nRF54 · R04-003） |
| [r04-nrf-cross-toolchain-004.md](./r04-nrf-cross-toolchain-004.md) | 工具链命令 | nrf-cross | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（nRF52 ↔ nRF5340 · R04-004） |
| [r04-nrf-cross-toolchain-005.md](./r04-nrf-cross-toolchain-005.md) | 工具链命令 | nrf-cross | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（nRF52 ↔ nRF54 · R04-005） |
| [r04-nrf-cross-error-001.md](./r04-nrf-cross-error-001.md) | 错误码 | nrf-cross | 电源/低功耗：主电源输入与稳压（定位与恢复） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：主电源输入与稳压（定位与恢复）（nRF5340 ↔ nRF54 · R04-001） |
| [r04-nrf-cross-error-002.md](./r04-nrf-cross-error-002.md) | 错误码 | nrf-cross | 电源/低功耗：电源去耦与地回流（定位与恢复） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：电源去耦与地回流（定位与恢复）（nRF52 ↔ nRF5340 · R04-002） |
| [r04-nrf-cross-error-003.md](./r04-nrf-cross-error-003.md) | 错误码 | nrf-cross | 电源/低功耗：复位与上电时序（定位与恢复） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 错误码速查表：复位与上电时序（定位与恢复）（nRF52 ↔ nRF54 · R04-003） |
| [r04-nrf-cross-error-004.md](./r04-nrf-cross-error-004.md) | 错误码 | nrf-cross | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（nRF5340 ↔ nRF54 · R04-004） |
| [r04-nrf-cross-api-001.md](./r04-nrf-cross-api-001.md) | API 对照 | nrf-cross | 电源/低功耗：保险丝与反接保护（API 与寄存器） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：保险丝与反接保护（API 与寄存器）（nRF52 ↔ nRF54 · R04-001） |
| [r04-nrf-cross-api-002.md](./r04-nrf-cross-api-002.md) | API 对照 | nrf-cross | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（nRF5340 ↔ nRF54 · R04-002） |
| [r04-nrf-cross-api-003.md](./r04-nrf-cross-api-003.md) | API 对照 | nrf-cross | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（nRF52 ↔ nRF5340 · R04-003） |
| [r04-nrf-cross-api-004.md](./r04-nrf-cross-api-004.md) | API 对照 | nrf-cross | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（nRF52 ↔ nRF54 · R04-004） |
| [r04-nrf-cross-porting-001.md](./r04-nrf-cross-porting-001.md) | 移植/验证 | nrf-cross | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——直流电机 PWM/DIR 驱动（迁移与回归）（nRF52 ↔ nRF5340 · R04-001） |
| [r04-nrf-cross-porting-002.md](./r04-nrf-cross-porting-002.md) | 移植/验证 | nrf-cross | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——H 桥互补 PWM 与死区（迁移与回归）（nRF52 ↔ nRF54 · R04-002） |
| [r04-nrf-cross-porting-003.md](./r04-nrf-cross-porting-003.md) | 移植/验证 | nrf-cross | 电机/执行器：步进电机脉冲与方向（迁移与回归） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——步进电机脉冲与方向（迁移与回归）（nRF5340 ↔ nRF54 · R04-003） |
| [r04-nrf52-pinout-001.md](./r04-nrf52-pinout-001.md) | 引脚映射 | nrf52 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | nRF52 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（nRF52840-DK · R04-001） |
| [r04-nrf52-pinout-002.md](./r04-nrf52-pinout-002.md) | 引脚映射 | nrf52 | 电机/执行器：电机电流采样（引脚与电气） | nRF52 引脚映射速查表：电机电流采样（引脚与电气）（nRF52840 Dongle · R04-002） |
| [r04-nrf52-pinout-003.md](./r04-nrf52-pinout-003.md) | 引脚映射 | nrf52 | 电机/执行器：限位开关与急停输入（引脚与电气） | nRF52 引脚映射速查表：限位开关与急停输入（引脚与电气）（nRF52832-DK · R04-003） |
| [r04-nrf52-pinout-004.md](./r04-nrf52-pinout-004.md) | 引脚映射 | nrf52 | 电机/执行器：舵机供电与 PWM（引脚与电气） | nRF52 引脚映射速查表：舵机供电与 PWM（引脚与电气）（nRF52833-DK · R04-004） |
| [r04-nrf52-pinout-005.md](./r04-nrf52-pinout-005.md) | 引脚映射 | nrf52 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | nRF52 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（Seeed XIAO nRF52840 · R04-005） |
| [r04-nrf52-pinout-006.md](./r04-nrf52-pinout-006.md) | 引脚映射 | nrf52 | 电池/充电管理：电池电压采样与分压（引脚与电气） | nRF52 引脚映射速查表：电池电压采样与分压（引脚与电气）（Adafruit Feather nRF52840 · R04-006） |
| [r04-nrf52-pinout-007.md](./r04-nrf52-pinout-007.md) | 引脚映射 | nrf52 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | nRF52 引脚映射速查表：充电芯片使能与状态（引脚与电气）（nRF52840-DK · R04-007） |
| [r04-nrf52-pinout-008.md](./r04-nrf52-pinout-008.md) | 引脚映射 | nrf52 | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | nRF52 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（nRF52840 Dongle · R04-008） |
| [r04-nrf52-pinout-009.md](./r04-nrf52-pinout-009.md) | 引脚映射 | nrf52 | 电池/充电管理：NTC 温度采样（引脚与电气） | nRF52 引脚映射速查表：NTC 温度采样（引脚与电气）（nRF52832-DK · R04-009） |
| [r04-nrf52-pinout-010.md](./r04-nrf52-pinout-010.md) | 引脚映射 | nrf52 | 电池/充电管理：欠压与过流保护（引脚与电气） | nRF52 引脚映射速查表：欠压与过流保护（引脚与电气）（nRF52833-DK · R04-010） |
| [r04-nrf52-pinout-011.md](./r04-nrf52-pinout-011.md) | 引脚映射 | nrf52 | 电池/充电管理：电池保护板与均衡（引脚与电气） | nRF52 引脚映射速查表：电池保护板与均衡（引脚与电气）（Seeed XIAO nRF52840 · R04-011） |
| [r04-nrf52-pinout-012.md](./r04-nrf52-pinout-012.md) | 引脚映射 | nrf52 | 电池/充电管理：电源路径与 USB 电池切换（引脚与电气） | nRF52 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（Adafruit Feather nRF52840 · R04-012） |
| [r04-nrf52-pinout-013.md](./r04-nrf52-pinout-013.md) | 引脚映射 | nrf52 | 电池/充电管理：低功耗续航与休眠（引脚与电气） | nRF52 引脚映射速查表：低功耗续航与休眠（引脚与电气）（nRF52840-DK · R04-013） |
| [r04-nrf52-pinout-014.md](./r04-nrf52-pinout-014.md) | 引脚映射 | nrf52 | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | nRF52 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（nRF52840 Dongle · R04-014） |
| [r04-nrf52-pinout-015.md](./r04-nrf52-pinout-015.md) | 引脚映射 | nrf52 | ADC/模拟采样：ADC 参考电压与去耦（引脚与电气） | nRF52 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（nRF52832-DK · R04-015） |
| [r04-nrf52-pinout-016.md](./r04-nrf52-pinout-016.md) | 引脚映射 | nrf52 | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | nRF52 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（nRF52833-DK · R04-016） |
| [r04-nrf52-pinout-017.md](./r04-nrf52-pinout-017.md) | 引脚映射 | nrf52 | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | nRF52 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（Seeed XIAO nRF52840 · R04-017） |
| [r04-nrf52-pinout-018.md](./r04-nrf52-pinout-018.md) | 引脚映射 | nrf52 | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | nRF52 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（Adafruit Feather nRF52840 · R04-018） |
| [r04-nrf52-pinout-019.md](./r04-nrf52-pinout-019.md) | 引脚映射 | nrf52 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | nRF52 引脚映射速查表：ADC 校准与线性化（引脚与电气）（nRF52840-DK · R04-019） |
| [r04-nrf52-pinout-020.md](./r04-nrf52-pinout-020.md) | 引脚映射 | nrf52 | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | nRF52 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（nRF52840 Dongle · R04-020） |
| [r04-nrf52-pinout-021.md](./r04-nrf52-pinout-021.md) | 引脚映射 | nrf52 | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | nRF52 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（nRF52832-DK · R04-021） |
| [r04-nrf52-pinout-022.md](./r04-nrf52-pinout-022.md) | 引脚映射 | nrf52 | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | nRF52 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（nRF52833-DK · R04-022） |
| [r04-nrf52-pinout-023.md](./r04-nrf52-pinout-023.md) | 引脚映射 | nrf52 | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | nRF52 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（Seeed XIAO nRF52840 · R04-023） |
| [r04-nrf52-pinout-024.md](./r04-nrf52-pinout-024.md) | 引脚映射 | nrf52 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | nRF52 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（Adafruit Feather nRF52840 · R04-024） |
| [r04-nrf52-pinout-025.md](./r04-nrf52-pinout-025.md) | 引脚映射 | nrf52 | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | nRF52 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（nRF52840-DK · R04-025） |
| [r04-nrf52-pinout-026.md](./r04-nrf52-pinout-026.md) | 引脚映射 | nrf52 | PWM/定时输出：PWM 调光与限流（引脚与电气） | nRF52 引脚映射速查表：PWM 调光与限流（引脚与电气）（nRF52840 Dongle · R04-026） |
| [r04-nrf52-pinout-027.md](./r04-nrf52-pinout-027.md) | 引脚映射 | nrf52 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | nRF52 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（nRF52832-DK · R04-027） |
| [r04-nrf52-periph-001.md](./r04-nrf52-periph-001.md) | 外设/寄存器 | nrf52 | 电机/执行器：限位开关与急停输入（寄存器与配置） | nRF52 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（nRF52840-DK · R04-001） |
| [r04-nrf52-periph-002.md](./r04-nrf52-periph-002.md) | 外设/寄存器 | nrf52 | 电机/执行器：舵机供电与 PWM（寄存器与配置） | nRF52 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（nRF52840 Dongle · R04-002） |
| [r04-nrf52-periph-003.md](./r04-nrf52-periph-003.md) | 外设/寄存器 | nrf52 | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | nRF52 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（nRF52832-DK · R04-003） |
| [r04-nrf52-periph-004.md](./r04-nrf52-periph-004.md) | 外设/寄存器 | nrf52 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | nRF52 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（nRF52833-DK · R04-004） |
| [r04-nrf52-periph-005.md](./r04-nrf52-periph-005.md) | 外设/寄存器 | nrf52 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | nRF52 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（Seeed XIAO nRF52840 · R04-005） |
| [r04-nrf52-periph-006.md](./r04-nrf52-periph-006.md) | 外设/寄存器 | nrf52 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | nRF52 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Adafruit Feather nRF52840 · R04-006） |
| [r04-nrf52-periph-007.md](./r04-nrf52-periph-007.md) | 外设/寄存器 | nrf52 | 电池/充电管理：NTC 温度采样（寄存器与配置） | nRF52 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF52840-DK · R04-007） |
| [r04-nrf52-periph-008.md](./r04-nrf52-periph-008.md) | 外设/寄存器 | nrf52 | 电池/充电管理：欠压与过流保护（寄存器与配置） | nRF52 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（nRF52840 Dongle · R04-008） |
| [r04-nrf52-periph-009.md](./r04-nrf52-periph-009.md) | 外设/寄存器 | nrf52 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | nRF52 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（nRF52832-DK · R04-009） |
| [r04-nrf52-periph-010.md](./r04-nrf52-periph-010.md) | 外设/寄存器 | nrf52 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | nRF52 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（nRF52833-DK · R04-010） |
| [r04-nrf52-periph-011.md](./r04-nrf52-periph-011.md) | 外设/寄存器 | nrf52 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | nRF52 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（Seeed XIAO nRF52840 · R04-011） |
| [r04-nrf52-periph-012.md](./r04-nrf52-periph-012.md) | 外设/寄存器 | nrf52 | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | nRF52 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（Adafruit Feather nRF52840 · R04-012） |
| [r04-nrf52-periph-013.md](./r04-nrf52-periph-013.md) | 外设/寄存器 | nrf52 | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | nRF52 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（nRF52840-DK · R04-013） |
| [r04-nrf52-periph-014.md](./r04-nrf52-periph-014.md) | 外设/寄存器 | nrf52 | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | nRF52 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（nRF52840 Dongle · R04-014） |
| [r04-nrf52-periph-015.md](./r04-nrf52-periph-015.md) | 外设/寄存器 | nrf52 | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | nRF52 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（nRF52832-DK · R04-015） |
| [r04-nrf52-periph-016.md](./r04-nrf52-periph-016.md) | 外设/寄存器 | nrf52 | ADC/模拟采样：ADC 多通道扫描与 DMA（寄存器与配置） | nRF52 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（nRF52833-DK · R04-016） |
| [r04-nrf52-periph-017.md](./r04-nrf52-periph-017.md) | 外设/寄存器 | nrf52 | ADC/模拟采样：ADC 校准与线性化（寄存器与配置） | nRF52 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（Seeed XIAO nRF52840 · R04-017） |
| [r04-nrf52-periph-018.md](./r04-nrf52-periph-018.md) | 外设/寄存器 | nrf52 | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | nRF52 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（Adafruit Feather nRF52840 · R04-018） |
| [r04-nrf52-periph-019.md](./r04-nrf52-periph-019.md) | 外设/寄存器 | nrf52 | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | nRF52 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（nRF52840-DK · R04-019） |
| [r04-nrf52-periph-020.md](./r04-nrf52-periph-020.md) | 外设/寄存器 | nrf52 | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | nRF52 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（nRF52840 Dongle · R04-020） |
| [r04-nrf52-periph-021.md](./r04-nrf52-periph-021.md) | 外设/寄存器 | nrf52 | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | nRF52 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（nRF52832-DK · R04-021） |
| [r04-nrf52-periph-022.md](./r04-nrf52-periph-022.md) | 外设/寄存器 | nrf52 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | nRF52 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（nRF52833-DK · R04-022） |
| [r04-nrf52-periph-023.md](./r04-nrf52-periph-023.md) | 外设/寄存器 | nrf52 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | nRF52 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（Seeed XIAO nRF52840 · R04-023） |
| [r04-nrf52-periph-024.md](./r04-nrf52-periph-024.md) | 外设/寄存器 | nrf52 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | nRF52 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（Adafruit Feather nRF52840 · R04-024） |
| [r04-nrf52-periph-025.md](./r04-nrf52-periph-025.md) | 外设/寄存器 | nrf52 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | nRF52 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（nRF52840-DK · R04-025） |
| [r04-nrf52-periph-026.md](./r04-nrf52-periph-026.md) | 外设/寄存器 | nrf52 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | nRF52 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（nRF52840 Dongle · R04-026） |
| [r04-nrf52-wiring-001.md](./r04-nrf52-wiring-001.md) | 模块接线 | nrf52 | PWM/定时输出：PWM 调光与限流（接线与保护） | nRF52 模块接线速查表：PWM 调光与限流（接线与保护）（nRF52840-DK · R04-001） |
| [r04-nrf52-wiring-002.md](./r04-nrf52-wiring-002.md) | 模块接线 | nrf52 | PWM/定时输出：PWM 输入捕获与编码器（接线与保护） | nRF52 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（nRF52840 Dongle · R04-002） |
| [r04-nrf52-wiring-003.md](./r04-nrf52-wiring-003.md) | 模块接线 | nrf52 | PWM/定时输出：PWM 刹车与急停保护（接线与保护） | nRF52 模块接线速查表：PWM 刹车与急停保护（接线与保护）（nRF52832-DK · R04-003） |
| [r04-nrf52-wiring-004.md](./r04-nrf52-wiring-004.md) | 模块接线 | nrf52 | PWM/定时输出：PWM 高频驱动与走线（接线与保护） | nRF52 模块接线速查表：PWM 高频驱动与走线（接线与保护）（nRF52833-DK · R04-004） |
| [r04-nrf52-wiring-005.md](./r04-nrf52-wiring-005.md) | 模块接线 | nrf52 | 电源/低功耗：主电源输入与稳压（接线与保护） | nRF52 模块接线速查表：主电源输入与稳压（接线与保护）（Seeed XIAO nRF52840 · R04-005） |
| [r04-nrf52-wiring-006.md](./r04-nrf52-wiring-006.md) | 模块接线 | nrf52 | 电源/低功耗：电源去耦与地回流（接线与保护） | nRF52 模块接线速查表：电源去耦与地回流（接线与保护）（Adafruit Feather nRF52840 · R04-006） |
| [r04-nrf52-wiring-007.md](./r04-nrf52-wiring-007.md) | 模块接线 | nrf52 | 电源/低功耗：复位与上电时序（接线与保护） | nRF52 模块接线速查表：复位与上电时序（接线与保护）（nRF52840-DK · R04-007） |
| [r04-nrf52-wiring-008.md](./r04-nrf52-wiring-008.md) | 模块接线 | nrf52 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | nRF52 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（nRF52840 Dongle · R04-008） |
| [r04-nrf52-wiring-009.md](./r04-nrf52-wiring-009.md) | 模块接线 | nrf52 | 电源/低功耗：低功耗模式与唤醒（接线与保护） | nRF52 模块接线速查表：低功耗模式与唤醒（接线与保护）（nRF52832-DK · R04-009） |
| [r04-nrf52-wiring-010.md](./r04-nrf52-wiring-010.md) | 模块接线 | nrf52 | 电源/低功耗：核心电压与电源域（接线与保护） | nRF52 模块接线速查表：核心电压与电源域（接线与保护）（nRF52833-DK · R04-010） |
| [r04-nrf52-wiring-011.md](./r04-nrf52-wiring-011.md) | 模块接线 | nrf52 | 电源/低功耗：电流采样与功耗测量（接线与保护） | nRF52 模块接线速查表：电流采样与功耗测量（接线与保护）（Seeed XIAO nRF52840 · R04-011） |
| [r04-nrf52-wiring-012.md](./r04-nrf52-wiring-012.md) | 模块接线 | nrf52 | 电源/低功耗：保险丝与反接保护（接线与保护） | nRF52 模块接线速查表：保险丝与反接保护（接线与保护）（Adafruit Feather nRF52840 · R04-012） |
| [r04-nrf52-wiring-013.md](./r04-nrf52-wiring-013.md) | 模块接线 | nrf52 | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | nRF52 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（nRF52840-DK · R04-013） |
| [r04-nrf52-toolchain-001.md](./r04-nrf52-toolchain-001.md) | 工具链命令 | nrf52 | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | nRF52 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（nRF52840-DK · R04-001） |
| [r04-nrf52-toolchain-002.md](./r04-nrf52-toolchain-002.md) | 工具链命令 | nrf52 | 电机/执行器：步进电机脉冲与方向（命令与验证） | nRF52 工具链命令速查表：步进电机脉冲与方向（命令与验证）（nRF52840 Dongle · R04-002） |
| [r04-nrf52-toolchain-003.md](./r04-nrf52-toolchain-003.md) | 工具链命令 | nrf52 | 电机/执行器：编码器 A/B 相输入（命令与验证） | nRF52 工具链命令速查表：编码器 A/B 相输入（命令与验证）（nRF52832-DK · R04-003） |
| [r04-nrf52-toolchain-004.md](./r04-nrf52-toolchain-004.md) | 工具链命令 | nrf52 | 电机/执行器：电机电流采样（命令与验证） | nRF52 工具链命令速查表：电机电流采样（命令与验证）（nRF52833-DK · R04-004） |
| [r04-nrf52-toolchain-005.md](./r04-nrf52-toolchain-005.md) | 工具链命令 | nrf52 | 电机/执行器：限位开关与急停输入（命令与验证） | nRF52 工具链命令速查表：限位开关与急停输入（命令与验证）（Seeed XIAO nRF52840 · R04-005） |
| [r04-nrf52-toolchain-006.md](./r04-nrf52-toolchain-006.md) | 工具链命令 | nrf52 | 电机/执行器：舵机供电与 PWM（命令与验证） | nRF52 工具链命令速查表：舵机供电与 PWM（命令与验证）（Adafruit Feather nRF52840 · R04-006） |
| [r04-nrf52-toolchain-007.md](./r04-nrf52-toolchain-007.md) | 工具链命令 | nrf52 | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | nRF52 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（nRF52840-DK · R04-007） |
| [r04-nrf52-toolchain-008.md](./r04-nrf52-toolchain-008.md) | 工具链命令 | nrf52 | 电池/充电管理：电池电压采样与分压（命令与验证） | nRF52 工具链命令速查表：电池电压采样与分压（命令与验证）（nRF52840 Dongle · R04-008） |
| [r04-nrf52-toolchain-009.md](./r04-nrf52-toolchain-009.md) | 工具链命令 | nrf52 | 电池/充电管理：充电芯片使能与状态（命令与验证） | nRF52 工具链命令速查表：充电芯片使能与状态（命令与验证）（nRF52832-DK · R04-009） |
| [r04-nrf52-toolchain-010.md](./r04-nrf52-toolchain-010.md) | 工具链命令 | nrf52 | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | nRF52 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（nRF52833-DK · R04-010） |
| [r04-nrf52-toolchain-011.md](./r04-nrf52-toolchain-011.md) | 工具链命令 | nrf52 | 电池/充电管理：NTC 温度采样（命令与验证） | nRF52 工具链命令速查表：NTC 温度采样（命令与验证）（Seeed XIAO nRF52840 · R04-011） |
| [r04-nrf52-toolchain-012.md](./r04-nrf52-toolchain-012.md) | 工具链命令 | nrf52 | 电池/充电管理：欠压与过流保护（命令与验证） | nRF52 工具链命令速查表：欠压与过流保护（命令与验证）（Adafruit Feather nRF52840 · R04-012） |
| [r04-nrf52-toolchain-013.md](./r04-nrf52-toolchain-013.md) | 工具链命令 | nrf52 | 电池/充电管理：电池保护板与均衡（命令与验证） | nRF52 工具链命令速查表：电池保护板与均衡（命令与验证）（nRF52840-DK · R04-013） |
| [r04-nrf52-toolchain-014.md](./r04-nrf52-toolchain-014.md) | 工具链命令 | nrf52 | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | nRF52 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（nRF52840 Dongle · R04-014） |
| [r04-nrf52-toolchain-015.md](./r04-nrf52-toolchain-015.md) | 工具链命令 | nrf52 | 电池/充电管理：低功耗续航与休眠（命令与验证） | nRF52 工具链命令速查表：低功耗续航与休眠（命令与验证）（nRF52832-DK · R04-015） |
| [r04-nrf52-toolchain-016.md](./r04-nrf52-toolchain-016.md) | 工具链命令 | nrf52 | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | nRF52 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（nRF52833-DK · R04-016） |
| [r04-nrf52-toolchain-017.md](./r04-nrf52-toolchain-017.md) | 工具链命令 | nrf52 | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | nRF52 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（Seeed XIAO nRF52840 · R04-017） |
| [r04-nrf52-toolchain-018.md](./r04-nrf52-toolchain-018.md) | 工具链命令 | nrf52 | ADC/模拟采样：ADC 采样时间与输入阻抗（命令与验证） | nRF52 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（Adafruit Feather nRF52840 · R04-018） |
| [r04-nrf52-toolchain-019.md](./r04-nrf52-toolchain-019.md) | 工具链命令 | nrf52 | ADC/模拟采样：ADC 分压采样与量程换算（命令与验证） | nRF52 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（nRF52840-DK · R04-019） |
| [r04-nrf52-toolchain-020.md](./r04-nrf52-toolchain-020.md) | 工具链命令 | nrf52 | ADC/模拟采样：ADC 多通道扫描与 DMA（命令与验证） | nRF52 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（nRF52840 Dongle · R04-020） |
| [r04-nrf52-toolchain-021.md](./r04-nrf52-toolchain-021.md) | 工具链命令 | nrf52 | ADC/模拟采样：ADC 校准与线性化（命令与验证） | nRF52 工具链命令速查表：ADC 校准与线性化（命令与验证）（nRF52832-DK · R04-021） |
| [r04-nrf52-error-001.md](./r04-nrf52-error-001.md) | 错误码 | nrf52 | 电源/低功耗：保险丝与反接保护（定位与恢复） | nRF52 错误码速查表：保险丝与反接保护（定位与恢复）（nRF52840-DK · R04-001） |
| [r04-nrf52-error-002.md](./r04-nrf52-error-002.md) | 错误码 | nrf52 | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | nRF52 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（nRF52840 Dongle · R04-002） |
| [r04-nrf52-error-003.md](./r04-nrf52-error-003.md) | 错误码 | nrf52 | 电机/执行器：H 桥互补 PWM 与死区（定位与恢复） | nRF52 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（nRF52832-DK · R04-003） |
| [r04-nrf52-error-004.md](./r04-nrf52-error-004.md) | 错误码 | nrf52 | 电机/执行器：步进电机脉冲与方向（定位与恢复） | nRF52 错误码速查表：步进电机脉冲与方向（定位与恢复）（nRF52833-DK · R04-004） |
| [r04-nrf52-error-005.md](./r04-nrf52-error-005.md) | 错误码 | nrf52 | 电机/执行器：编码器 A/B 相输入（定位与恢复） | nRF52 错误码速查表：编码器 A/B 相输入（定位与恢复）（Seeed XIAO nRF52840 · R04-005） |
| [r04-nrf52-error-006.md](./r04-nrf52-error-006.md) | 错误码 | nrf52 | 电机/执行器：电机电流采样（定位与恢复） | nRF52 错误码速查表：电机电流采样（定位与恢复）（Adafruit Feather nRF52840 · R04-006） |
| [r04-nrf52-error-007.md](./r04-nrf52-error-007.md) | 错误码 | nrf52 | 电机/执行器：限位开关与急停输入（定位与恢复） | nRF52 错误码速查表：限位开关与急停输入（定位与恢复）（nRF52840-DK · R04-007） |
| [r04-nrf52-error-008.md](./r04-nrf52-error-008.md) | 错误码 | nrf52 | 电机/执行器：舵机供电与 PWM（定位与恢复） | nRF52 错误码速查表：舵机供电与 PWM（定位与恢复）（nRF52840 Dongle · R04-008） |
| [r04-nrf52-error-009.md](./r04-nrf52-error-009.md) | 错误码 | nrf52 | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | nRF52 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（nRF52832-DK · R04-009） |
| [r04-nrf52-error-010.md](./r04-nrf52-error-010.md) | 错误码 | nrf52 | 电池/充电管理：电池电压采样与分压（定位与恢复） | nRF52 错误码速查表：电池电压采样与分压（定位与恢复）（nRF52833-DK · R04-010） |
| [r04-nrf52-error-011.md](./r04-nrf52-error-011.md) | 错误码 | nrf52 | 电池/充电管理：充电芯片使能与状态（定位与恢复） | nRF52 错误码速查表：充电芯片使能与状态（定位与恢复）（Seeed XIAO nRF52840 · R04-011） |
| [r04-nrf52-error-012.md](./r04-nrf52-error-012.md) | 错误码 | nrf52 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | nRF52 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（Adafruit Feather nRF52840 · R04-012） |
| [r04-nrf52-error-013.md](./r04-nrf52-error-013.md) | 错误码 | nrf52 | 电池/充电管理：NTC 温度采样（定位与恢复） | nRF52 错误码速查表：NTC 温度采样（定位与恢复）（nRF52840-DK · R04-013） |
| [r04-nrf52-error-014.md](./r04-nrf52-error-014.md) | 错误码 | nrf52 | 电池/充电管理：欠压与过流保护（定位与恢复） | nRF52 错误码速查表：欠压与过流保护（定位与恢复）（nRF52840 Dongle · R04-014） |
| [r04-nrf52-error-015.md](./r04-nrf52-error-015.md) | 错误码 | nrf52 | 电池/充电管理：电池保护板与均衡（定位与恢复） | nRF52 错误码速查表：电池保护板与均衡（定位与恢复）（nRF52832-DK · R04-015） |
| [r04-nrf52-api-001.md](./r04-nrf52-api-001.md) | API 对照 | nrf52 | 电源/低功耗：核心电压与电源域（API 与寄存器） | nRF52 API 对照速查表：核心电压与电源域（API 与寄存器）（nRF52840-DK · R04-001） |
| [r04-nrf52-api-002.md](./r04-nrf52-api-002.md) | API 对照 | nrf52 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | nRF52 API 对照速查表：电流采样与功耗测量（API 与寄存器）（nRF52840 Dongle · R04-002） |
| [r04-nrf52-api-003.md](./r04-nrf52-api-003.md) | API 对照 | nrf52 | 电源/低功耗：保险丝与反接保护（API 与寄存器） | nRF52 API 对照速查表：保险丝与反接保护（API 与寄存器）（nRF52832-DK · R04-003） |
| [r04-nrf52-api-004.md](./r04-nrf52-api-004.md) | API 对照 | nrf52 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | nRF52 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（nRF52833-DK · R04-004） |
| [r04-nrf52-api-005.md](./r04-nrf52-api-005.md) | API 对照 | nrf52 | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | nRF52 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（Seeed XIAO nRF52840 · R04-005） |
| [r04-nrf52-api-006.md](./r04-nrf52-api-006.md) | API 对照 | nrf52 | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | nRF52 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（Adafruit Feather nRF52840 · R04-006） |
| [r04-nrf52-api-007.md](./r04-nrf52-api-007.md) | API 对照 | nrf52 | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | nRF52 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（nRF52840-DK · R04-007） |
| [r04-nrf52-api-008.md](./r04-nrf52-api-008.md) | API 对照 | nrf52 | 电机/执行器：电机电流采样（API 与寄存器） | nRF52 API 对照速查表：电机电流采样（API 与寄存器）（nRF52840 Dongle · R04-008） |
| [r04-nrf52-api-009.md](./r04-nrf52-api-009.md) | API 对照 | nrf52 | 电机/执行器：限位开关与急停输入（API 与寄存器） | nRF52 API 对照速查表：限位开关与急停输入（API 与寄存器）（nRF52832-DK · R04-009） |
| [r04-nrf52-api-010.md](./r04-nrf52-api-010.md) | API 对照 | nrf52 | 电机/执行器：舵机供电与 PWM（API 与寄存器） | nRF52 API 对照速查表：舵机供电与 PWM（API 与寄存器）（nRF52833-DK · R04-010） |
| [r04-nrf52-api-011.md](./r04-nrf52-api-011.md) | API 对照 | nrf52 | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | nRF52 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（Seeed XIAO nRF52840 · R04-011） |
| [r04-nrf52-api-012.md](./r04-nrf52-api-012.md) | API 对照 | nrf52 | 电池/充电管理：电池电压采样与分压（API 与寄存器） | nRF52 API 对照速查表：电池电压采样与分压（API 与寄存器）（Adafruit Feather nRF52840 · R04-012） |
| [r04-nrf52-api-013.md](./r04-nrf52-api-013.md) | API 对照 | nrf52 | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | nRF52 API 对照速查表：充电芯片使能与状态（API 与寄存器）（nRF52840-DK · R04-013） |
| [r04-nrf52-api-014.md](./r04-nrf52-api-014.md) | API 对照 | nrf52 | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | nRF52 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（nRF52840 Dongle · R04-014） |
| [r04-nrf52-api-015.md](./r04-nrf52-api-015.md) | API 对照 | nrf52 | 电池/充电管理：NTC 温度采样（API 与寄存器） | nRF52 API 对照速查表：NTC 温度采样（API 与寄存器）（nRF52832-DK · R04-015） |
| [r04-nrf52-porting-001.md](./r04-nrf52-porting-001.md) | 移植/验证 | nrf52 | PWM/定时输出：PWM 调光与限流（迁移与回归） | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——PWM 调光与限流（迁移与回归）（nRF5340 → nRF52 · R04-001） |
| [r04-nrf52-porting-002.md](./r04-nrf52-porting-002.md) | 移植/验证 | nrf52 | PWM/定时输出：PWM 输入捕获与编码器（迁移与回归） | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——PWM 输入捕获与编码器（迁移与回归）（STM32F4 → nRF52 · R04-002） |
| [r04-nrf52-porting-003.md](./r04-nrf52-porting-003.md) | 移植/验证 | nrf52 | PWM/定时输出：PWM 刹车与急停保护（迁移与回归） | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——PWM 刹车与急停保护（迁移与回归）（nRF54 → nRF52 · R04-003） |
| [r04-nrf52-porting-004.md](./r04-nrf52-porting-004.md) | 移植/验证 | nrf52 | PWM/定时输出：PWM 高频驱动与走线（迁移与回归） | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——PWM 高频驱动与走线（迁移与回归）（nRF54 → nRF52 · R04-004） |
| [r04-nrf52-porting-005.md](./r04-nrf52-porting-005.md) | 移植/验证 | nrf52 | 电源/低功耗：主电源输入与稳压（迁移与回归） | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——主电源输入与稳压（迁移与回归）（STM32F4 → nRF52 · R04-005） |
| [r04-nrf52-porting-006.md](./r04-nrf52-porting-006.md) | 移植/验证 | nrf52 | 电源/低功耗：电源去耦与地回流（迁移与回归） | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——电源去耦与地回流（迁移与回归）（nRF5340 → nRF52 · R04-006） |
| [r04-nrf52-porting-007.md](./r04-nrf52-porting-007.md) | 移植/验证 | nrf52 | 电源/低功耗：复位与上电时序（迁移与回归） | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——复位与上电时序（迁移与回归）（nRF5340 → nRF52 · R04-007） |
| [r04-nrf52-porting-008.md](./r04-nrf52-porting-008.md) | 移植/验证 | nrf52 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——模拟电源 AVCC/VDDA 与参考（迁移与回归）（nRF54 → nRF52 · R04-008） |
| [r04-nrf52-porting-009.md](./r04-nrf52-porting-009.md) | 移植/验证 | nrf52 | 电源/低功耗：低功耗模式与唤醒（迁移与回归） | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——低功耗模式与唤醒（迁移与回归）（ESP32-S3 → nRF52 · R04-009） |
| [r04-nrf52-porting-010.md](./r04-nrf52-porting-010.md) | 移植/验证 | nrf52 | 电源/低功耗：核心电压与电源域（迁移与回归） | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——核心电压与电源域（迁移与回归）（STM32F4 → nRF52 · R04-010） |
| [r04-nrf52-porting-011.md](./r04-nrf52-porting-011.md) | 移植/验证 | nrf52 | 电源/低功耗：电流采样与功耗测量（迁移与回归） | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——电流采样与功耗测量（迁移与回归）（STM32F4 → nRF52 · R04-011） |
| [r04-nrf52-porting-012.md](./r04-nrf52-porting-012.md) | 移植/验证 | nrf52 | 电源/低功耗：保险丝与反接保护（迁移与回归） | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——保险丝与反接保护（迁移与回归）（nRF5340 → nRF52 · R04-012） |
| [r04-nrf52-porting-013.md](./r04-nrf52-porting-013.md) | 移植/验证 | nrf52 | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——直流电机 PWM/DIR 驱动（迁移与回归）（nRF54 → nRF52 · R04-013） |
| [r04-nrf53-pinout-001.md](./r04-nrf53-pinout-001.md) | 引脚映射 | nrf53 | 电源/低功耗：核心电压与电源域（引脚与电气） | nRF5340 引脚映射速查表：核心电压与电源域（引脚与电气）（nRF5340-DK · R04-001） |
| [r04-nrf53-pinout-002.md](./r04-nrf53-pinout-002.md) | 引脚映射 | nrf53 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | nRF5340 引脚映射速查表：电流采样与功耗测量（引脚与电气）（nRF5340 Audio DK · R04-002） |
| [r04-nrf53-pinout-003.md](./r04-nrf53-pinout-003.md) | 引脚映射 | nrf53 | 电源/低功耗：保险丝与反接保护（引脚与电气） | nRF5340 引脚映射速查表：保险丝与反接保护（引脚与电气）（nRF5340 Dongle · R04-003） |
| [r04-nrf53-pinout-004.md](./r04-nrf53-pinout-004.md) | 引脚映射 | nrf53 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | nRF5340 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Nordic Thingy:53 · R04-004） |
| [r04-nrf53-pinout-005.md](./r04-nrf53-pinout-005.md) | 引脚映射 | nrf53 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | nRF5340 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（nRF5340 SoC（QKAA） · R04-005） |
| [r04-nrf53-pinout-006.md](./r04-nrf53-pinout-006.md) | 引脚映射 | nrf53 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | nRF5340 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（nRF5340-DK · R04-006） |
| [r04-nrf53-pinout-007.md](./r04-nrf53-pinout-007.md) | 引脚映射 | nrf53 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | nRF5340 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（nRF5340 Audio DK · R04-007） |
| [r04-nrf53-pinout-008.md](./r04-nrf53-pinout-008.md) | 引脚映射 | nrf53 | 电机/执行器：电机电流采样（引脚与电气） | nRF5340 引脚映射速查表：电机电流采样（引脚与电气）（nRF5340 Dongle · R04-008） |
| [r04-nrf53-pinout-009.md](./r04-nrf53-pinout-009.md) | 引脚映射 | nrf53 | 电机/执行器：限位开关与急停输入（引脚与电气） | nRF5340 引脚映射速查表：限位开关与急停输入（引脚与电气）（Nordic Thingy:53 · R04-009） |
| [r04-nrf53-pinout-010.md](./r04-nrf53-pinout-010.md) | 引脚映射 | nrf53 | 电机/执行器：舵机供电与 PWM（引脚与电气） | nRF5340 引脚映射速查表：舵机供电与 PWM（引脚与电气）（nRF5340 SoC（QKAA） · R04-010） |
| [r04-nrf53-periph-001.md](./r04-nrf53-periph-001.md) | 外设/寄存器 | nrf53 | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | nRF5340 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（nRF5340-DK · R04-001） |
| [r04-nrf53-periph-002.md](./r04-nrf53-periph-002.md) | 外设/寄存器 | nrf53 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | nRF5340 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（nRF5340 Audio DK · R04-002） |
| [r04-nrf53-periph-003.md](./r04-nrf53-periph-003.md) | 外设/寄存器 | nrf53 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | nRF5340 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（nRF5340 Dongle · R04-003） |
| [r04-nrf53-periph-004.md](./r04-nrf53-periph-004.md) | 外设/寄存器 | nrf53 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | nRF5340 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Nordic Thingy:53 · R04-004） |
| [r04-nrf53-periph-005.md](./r04-nrf53-periph-005.md) | 外设/寄存器 | nrf53 | 电池/充电管理：NTC 温度采样（寄存器与配置） | nRF5340 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF5340 SoC（QKAA） · R04-005） |
| [r04-nrf53-periph-006.md](./r04-nrf53-periph-006.md) | 外设/寄存器 | nrf53 | 电池/充电管理：欠压与过流保护（寄存器与配置） | nRF5340 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（nRF5340-DK · R04-006） |
| [r04-nrf53-periph-007.md](./r04-nrf53-periph-007.md) | 外设/寄存器 | nrf53 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | nRF5340 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（nRF5340 Audio DK · R04-007） |
| [r04-nrf53-periph-008.md](./r04-nrf53-periph-008.md) | 外设/寄存器 | nrf53 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | nRF5340 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（nRF5340 Dongle · R04-008） |
| [r04-nrf53-periph-009.md](./r04-nrf53-periph-009.md) | 外设/寄存器 | nrf53 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | nRF5340 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（Nordic Thingy:53 · R04-009） |
| [r04-nrf53-periph-010.md](./r04-nrf53-periph-010.md) | 外设/寄存器 | nrf53 | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | nRF5340 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（nRF5340 SoC（QKAA） · R04-010） |
| [r04-nrf53-wiring-001.md](./r04-nrf53-wiring-001.md) | 模块接线 | nrf53 | PWM/定时输出：PWM 定时器与输出通道（接线与保护） | nRF5340 模块接线速查表：PWM 定时器与输出通道（接线与保护）（nRF5340-DK · R04-001） |
| [r04-nrf53-wiring-002.md](./r04-nrf53-wiring-002.md) | 模块接线 | nrf53 | PWM/定时输出：PWM 频率与占空比计算（接线与保护） | nRF5340 模块接线速查表：PWM 频率与占空比计算（接线与保护）（nRF5340 Audio DK · R04-002） |
| [r04-nrf53-wiring-003.md](./r04-nrf53-wiring-003.md) | 模块接线 | nrf53 | PWM/定时输出：PWM 互补输出与死区（接线与保护） | nRF5340 模块接线速查表：PWM 互补输出与死区（接线与保护）（nRF5340 Dongle · R04-003） |
| [r04-nrf53-wiring-004.md](./r04-nrf53-wiring-004.md) | 模块接线 | nrf53 | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | nRF5340 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（Nordic Thingy:53 · R04-004） |
| [r04-nrf53-wiring-005.md](./r04-nrf53-wiring-005.md) | 模块接线 | nrf53 | PWM/定时输出：PWM 调光与限流（接线与保护） | nRF5340 模块接线速查表：PWM 调光与限流（接线与保护）（nRF5340 SoC（QKAA） · R04-005） |
| [r04-nrf53-toolchain-001.md](./r04-nrf53-toolchain-001.md) | 工具链命令 | nrf53 | 电池/充电管理：NTC 温度采样（命令与验证） | nRF5340 工具链命令速查表：NTC 温度采样（命令与验证）（nRF5340-DK · R04-001） |
| [r04-nrf53-toolchain-002.md](./r04-nrf53-toolchain-002.md) | 工具链命令 | nrf53 | 电池/充电管理：欠压与过流保护（命令与验证） | nRF5340 工具链命令速查表：欠压与过流保护（命令与验证）（nRF5340 Audio DK · R04-002） |
| [r04-nrf53-toolchain-003.md](./r04-nrf53-toolchain-003.md) | 工具链命令 | nrf53 | 电池/充电管理：电池保护板与均衡（命令与验证） | nRF5340 工具链命令速查表：电池保护板与均衡（命令与验证）（nRF5340 Dongle · R04-003） |
| [r04-nrf53-toolchain-004.md](./r04-nrf53-toolchain-004.md) | 工具链命令 | nrf53 | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | nRF5340 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（Nordic Thingy:53 · R04-004） |
| [r04-nrf53-toolchain-005.md](./r04-nrf53-toolchain-005.md) | 工具链命令 | nrf53 | 电池/充电管理：低功耗续航与休眠（命令与验证） | nRF5340 工具链命令速查表：低功耗续航与休眠（命令与验证）（nRF5340 SoC（QKAA） · R04-005） |
| [r04-nrf53-toolchain-006.md](./r04-nrf53-toolchain-006.md) | 工具链命令 | nrf53 | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | nRF5340 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（nRF5340-DK · R04-006） |
| [r04-nrf53-toolchain-007.md](./r04-nrf53-toolchain-007.md) | 工具链命令 | nrf53 | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | nRF5340 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（nRF5340 Audio DK · R04-007） |
| [r04-nrf53-toolchain-008.md](./r04-nrf53-toolchain-008.md) | 工具链命令 | nrf53 | ADC/模拟采样：ADC 采样时间与输入阻抗（命令与验证） | nRF5340 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（nRF5340 Dongle · R04-008） |
| [r04-nrf53-error-001.md](./r04-nrf53-error-001.md) | 错误码 | nrf53 | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | nRF5340 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（nRF5340-DK · R04-001） |
| [r04-nrf53-error-002.md](./r04-nrf53-error-002.md) | 错误码 | nrf53 | PWM/定时输出：PWM 调光与限流（定位与恢复） | nRF5340 错误码速查表：PWM 调光与限流（定位与恢复）（nRF5340 Audio DK · R04-002） |
| [r04-nrf53-error-003.md](./r04-nrf53-error-003.md) | 错误码 | nrf53 | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | nRF5340 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（nRF5340 Dongle · R04-003） |
| [r04-nrf53-error-004.md](./r04-nrf53-error-004.md) | 错误码 | nrf53 | PWM/定时输出：PWM 刹车与急停保护（定位与恢复） | nRF5340 错误码速查表：PWM 刹车与急停保护（定位与恢复）（Nordic Thingy:53 · R04-004） |
| [r04-nrf53-error-005.md](./r04-nrf53-error-005.md) | 错误码 | nrf53 | PWM/定时输出：PWM 高频驱动与走线（定位与恢复） | nRF5340 错误码速查表：PWM 高频驱动与走线（定位与恢复）（nRF5340 SoC（QKAA） · R04-005） |
| [r04-nrf53-error-006.md](./r04-nrf53-error-006.md) | 错误码 | nrf53 | 电源/低功耗：主电源输入与稳压（定位与恢复） | nRF5340 错误码速查表：主电源输入与稳压（定位与恢复）（nRF5340-DK · R04-006） |
| [r04-nrf53-api-001.md](./r04-nrf53-api-001.md) | API 对照 | nrf53 | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | nRF5340 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（nRF5340-DK · R04-001） |
| [r04-nrf53-api-002.md](./r04-nrf53-api-002.md) | API 对照 | nrf53 | 电源/低功耗：核心电压与电源域（API 与寄存器） | nRF5340 API 对照速查表：核心电压与电源域（API 与寄存器）（nRF5340 Audio DK · R04-002） |
| [r04-nrf53-api-003.md](./r04-nrf53-api-003.md) | API 对照 | nrf53 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | nRF5340 API 对照速查表：电流采样与功耗测量（API 与寄存器）（nRF5340 Dongle · R04-003） |
| [r04-nrf53-api-004.md](./r04-nrf53-api-004.md) | API 对照 | nrf53 | 电源/低功耗：保险丝与反接保护（API 与寄存器） | nRF5340 API 对照速查表：保险丝与反接保护（API 与寄存器）（Nordic Thingy:53 · R04-004） |
| [r04-nrf53-api-005.md](./r04-nrf53-api-005.md) | API 对照 | nrf53 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | nRF5340 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（nRF5340 SoC（QKAA） · R04-005） |
| [r04-nrf53-api-006.md](./r04-nrf53-api-006.md) | API 对照 | nrf53 | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | nRF5340 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（nRF5340-DK · R04-006） |
| [r04-nrf53-porting-001.md](./r04-nrf53-porting-001.md) | 移植/验证 | nrf53 | 电机/执行器：限位开关与急停输入（迁移与回归） | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——限位开关与急停输入（迁移与回归）（nRF52 → nRF5340 · R04-001） |
| [r04-nrf53-porting-002.md](./r04-nrf53-porting-002.md) | 移植/验证 | nrf53 | 电机/执行器：舵机供电与 PWM（迁移与回归） | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——舵机供电与 PWM（迁移与回归）（STM32F4 → nRF5340 · R04-002） |
| [r04-nrf53-porting-003.md](./r04-nrf53-porting-003.md) | 移植/验证 | nrf53 | 电机/执行器：MOSFET 栅极驱动与续流（迁移与回归） | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——MOSFET 栅极驱动与续流（迁移与回归）（ESP32-S3 → nRF5340 · R04-003） |
| [r04-nrf53-porting-004.md](./r04-nrf53-porting-004.md) | 移植/验证 | nrf53 | 电池/充电管理：电池电压采样与分压（迁移与回归） | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——电池电压采样与分压（迁移与回归）（nRF52 → nRF5340 · R04-004） |
| [r04-nrf53-porting-005.md](./r04-nrf53-porting-005.md) | 移植/验证 | nrf53 | 电池/充电管理：充电芯片使能与状态（迁移与回归） | nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——充电芯片使能与状态（迁移与回归）（nRF54 → nRF5340 · R04-005） |
| [r04-nrf54-pinout-001.md](./r04-nrf54-pinout-001.md) | 引脚映射 | nrf54 | 电源/低功耗：核心电压与电源域（引脚与电气） | nRF54 引脚映射速查表：核心电压与电源域（引脚与电气）（nRF54L15 DK · R04-001） |
| [r04-nrf54-pinout-002.md](./r04-nrf54-pinout-002.md) | 引脚映射 | nrf54 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | nRF54 引脚映射速查表：电流采样与功耗测量（引脚与电气）（nRF54L15（QFN/USB） · R04-002） |
| [r04-nrf54-pinout-003.md](./r04-nrf54-pinout-003.md) | 引脚映射 | nrf54 | 电源/低功耗：保险丝与反接保护（引脚与电气） | nRF54 引脚映射速查表：保险丝与反接保护（引脚与电气）（nRF54H20 DK · R04-003） |
| [r04-nrf54-pinout-004.md](./r04-nrf54-pinout-004.md) | 引脚映射 | nrf54 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | nRF54 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（nRF54L10 · R04-004） |
| [r04-nrf54-pinout-005.md](./r04-nrf54-pinout-005.md) | 引脚映射 | nrf54 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | nRF54 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（Seeed XIAO nRF54L15 · R04-005） |
| [r04-nrf54-pinout-006.md](./r04-nrf54-pinout-006.md) | 引脚映射 | nrf54 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | nRF54 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（nRF54L15 DK · R04-006） |
| [r04-nrf54-pinout-007.md](./r04-nrf54-pinout-007.md) | 引脚映射 | nrf54 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | nRF54 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（nRF54L15（QFN/USB） · R04-007） |
| [r04-nrf54-pinout-008.md](./r04-nrf54-pinout-008.md) | 引脚映射 | nrf54 | 电机/执行器：电机电流采样（引脚与电气） | nRF54 引脚映射速查表：电机电流采样（引脚与电气）（nRF54H20 DK · R04-008） |
| [r04-nrf54-periph-001.md](./r04-nrf54-periph-001.md) | 外设/寄存器 | nrf54 | 电机/执行器：舵机供电与 PWM（寄存器与配置） | nRF54 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（nRF54L15 DK · R04-001） |
| [r04-nrf54-periph-002.md](./r04-nrf54-periph-002.md) | 外设/寄存器 | nrf54 | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | nRF54 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（nRF54L15（QFN/USB） · R04-002） |
| [r04-nrf54-periph-003.md](./r04-nrf54-periph-003.md) | 外设/寄存器 | nrf54 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | nRF54 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（nRF54H20 DK · R04-003） |
| [r04-nrf54-periph-004.md](./r04-nrf54-periph-004.md) | 外设/寄存器 | nrf54 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | nRF54 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（nRF54L10 · R04-004） |
| [r04-nrf54-periph-005.md](./r04-nrf54-periph-005.md) | 外设/寄存器 | nrf54 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | nRF54 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Seeed XIAO nRF54L15 · R04-005） |
| [r04-nrf54-periph-006.md](./r04-nrf54-periph-006.md) | 外设/寄存器 | nrf54 | 电池/充电管理：NTC 温度采样（寄存器与配置） | nRF54 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF54L15 DK · R04-006） |
| [r04-nrf54-periph-007.md](./r04-nrf54-periph-007.md) | 外设/寄存器 | nrf54 | 电池/充电管理：欠压与过流保护（寄存器与配置） | nRF54 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（nRF54L15（QFN/USB） · R04-007） |
| [r04-nrf54-periph-008.md](./r04-nrf54-periph-008.md) | 外设/寄存器 | nrf54 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | nRF54 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（nRF54H20 DK · R04-008） |
| [r04-nrf54-wiring-001.md](./r04-nrf54-wiring-001.md) | 模块接线 | nrf54 | 电源/低功耗：主电源输入与稳压（接线与保护） | nRF54 模块接线速查表：主电源输入与稳压（接线与保护）（nRF54L15 DK · R04-001） |
| [r04-nrf54-wiring-002.md](./r04-nrf54-wiring-002.md) | 模块接线 | nrf54 | 电源/低功耗：电源去耦与地回流（接线与保护） | nRF54 模块接线速查表：电源去耦与地回流（接线与保护）（nRF54L15（QFN/USB） · R04-002） |
| [r04-nrf54-wiring-003.md](./r04-nrf54-wiring-003.md) | 模块接线 | nrf54 | 电源/低功耗：复位与上电时序（接线与保护） | nRF54 模块接线速查表：复位与上电时序（接线与保护）（nRF54H20 DK · R04-003） |
| [r04-nrf54-wiring-004.md](./r04-nrf54-wiring-004.md) | 模块接线 | nrf54 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | nRF54 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（nRF54L10 · R04-004） |
| [r04-nrf54-toolchain-001.md](./r04-nrf54-toolchain-001.md) | 工具链命令 | nrf54 | 电源/低功耗：保险丝与反接保护（命令与验证） | nRF54 工具链命令速查表：保险丝与反接保护（命令与验证）（nRF54L15 DK · R04-001） |
| [r04-nrf54-toolchain-002.md](./r04-nrf54-toolchain-002.md) | 工具链命令 | nrf54 | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | nRF54 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（nRF54L15（QFN/USB） · R04-002） |
| [r04-nrf54-toolchain-003.md](./r04-nrf54-toolchain-003.md) | 工具链命令 | nrf54 | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | nRF54 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（nRF54H20 DK · R04-003） |
| [r04-nrf54-toolchain-004.md](./r04-nrf54-toolchain-004.md) | 工具链命令 | nrf54 | 电机/执行器：步进电机脉冲与方向（命令与验证） | nRF54 工具链命令速查表：步进电机脉冲与方向（命令与验证）（nRF54L10 · R04-004） |
| [r04-nrf54-toolchain-005.md](./r04-nrf54-toolchain-005.md) | 工具链命令 | nrf54 | 电机/执行器：编码器 A/B 相输入（命令与验证） | nRF54 工具链命令速查表：编码器 A/B 相输入（命令与验证）（Seeed XIAO nRF54L15 · R04-005） |
| [r04-nrf54-toolchain-006.md](./r04-nrf54-toolchain-006.md) | 工具链命令 | nrf54 | 电机/执行器：电机电流采样（命令与验证） | nRF54 工具链命令速查表：电机电流采样（命令与验证）（nRF54L15 DK · R04-006） |
| [r04-nrf54-error-001.md](./r04-nrf54-error-001.md) | 错误码 | nrf54 | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | nRF54 错误码速查表：PWM 定时器与输出通道（定位与恢复）（nRF54L15 DK · R04-001） |
| [r04-nrf54-error-002.md](./r04-nrf54-error-002.md) | 错误码 | nrf54 | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | nRF54 错误码速查表：PWM 频率与占空比计算（定位与恢复）（nRF54L15（QFN/USB） · R04-002） |
| [r04-nrf54-error-003.md](./r04-nrf54-error-003.md) | 错误码 | nrf54 | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | nRF54 错误码速查表：PWM 互补输出与死区（定位与恢复）（nRF54H20 DK · R04-003） |
| [r04-nrf54-error-004.md](./r04-nrf54-error-004.md) | 错误码 | nrf54 | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | nRF54 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（nRF54L10 · R04-004） |
| [r04-nrf54-error-005.md](./r04-nrf54-error-005.md) | 错误码 | nrf54 | PWM/定时输出：PWM 调光与限流（定位与恢复） | nRF54 错误码速查表：PWM 调光与限流（定位与恢复）（Seeed XIAO nRF54L15 · R04-005） |
| [r04-nrf54-api-001.md](./r04-nrf54-api-001.md) | API 对照 | nrf54 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | nRF54 API 对照速查表：电流采样与功耗测量（API 与寄存器）（nRF54L15 DK · R04-001） |
| [r04-nrf54-api-002.md](./r04-nrf54-api-002.md) | API 对照 | nrf54 | 电源/低功耗：保险丝与反接保护（API 与寄存器） | nRF54 API 对照速查表：保险丝与反接保护（API 与寄存器）（nRF54L15（QFN/USB） · R04-002） |
| [r04-nrf54-api-003.md](./r04-nrf54-api-003.md) | API 对照 | nrf54 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | nRF54 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（nRF54H20 DK · R04-003） |
| [r04-nrf54-api-004.md](./r04-nrf54-api-004.md) | API 对照 | nrf54 | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | nRF54 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（nRF54L10 · R04-004） |
| [r04-nrf54-api-005.md](./r04-nrf54-api-005.md) | API 对照 | nrf54 | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | nRF54 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（Seeed XIAO nRF54L15 · R04-005） |
| [r04-nrf54-porting-001.md](./r04-nrf54-porting-001.md) | 移植/验证 | nrf54 | 电源/低功耗：主电源输入与稳压（迁移与回归） | nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——主电源输入与稳压（迁移与回归）（nRF5340 → nRF54 · R04-001） |
| [r04-nrf54-porting-002.md](./r04-nrf54-porting-002.md) | 移植/验证 | nrf54 | 电源/低功耗：电源去耦与地回流（迁移与回归） | nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——电源去耦与地回流（迁移与回归）（nRF52 → nRF54 · R04-002） |
| [r04-nrf54-porting-003.md](./r04-nrf54-porting-003.md) | 移植/验证 | nrf54 | 电源/低功耗：复位与上电时序（迁移与回归） | nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——复位与上电时序（迁移与回归）（nRF5340 → nRF54 · R04-003） |
| [r04-nrf54-porting-004.md](./r04-nrf54-porting-004.md) | 移植/验证 | nrf54 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——模拟电源 AVCC/VDDA 与参考（迁移与回归）（nRF5340 → nRF54 · R04-004） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 250 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 4 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 30 |
| BLE/蓝牙低功耗（`ble`） | 30 |
| 以太网/LwIP（`ethernet`） | 31 |
| Thread/Zigbee/802.15.4（`thread`） | 30 |
| LoRaWAN/Sub-GHz（`lorawan`） | 33 |
| MQTT/HTTP/应用协议（`mqtt`） | 32 |
| TLS/DTLS/安全连接（`tls`） | 33 |
| TCP/UDP/IP/网络调试（`network`） | 31 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| nrf52 | 130 | 引脚映射 27、外设/寄存器 26、模块接线 13、工具链命令 21、错误码 15、API 对照 15、移植/验证 13 |
| nrf53 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |
| nrf54 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 4、工具链命令 6、错误码 5、API 对照 5、移植/验证 4 |
| nrf-cross | 30 | 引脚映射 5、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-nrf-cross-pinout-001.md](./r05-nrf-cross-pinout-001.md) | 引脚映射 | nrf-cross | BLE/蓝牙低功耗：BLE 广播与扫描（GAP） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：BLE 广播与扫描（GAP）（nRF52 ↔ nRF5340 · R05-001） |
| [r05-nrf-cross-pinout-002.md](./r05-nrf-cross-pinout-002.md) | 引脚映射 | nrf-cross | 以太网/LwIP：PHY 复位与地址（MDIO） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：PHY 复位与地址（MDIO）（nRF52 ↔ nRF54 · R05-002） |
| [r05-nrf-cross-pinout-003.md](./r05-nrf-cross-pinout-003.md) | 引脚映射 | nrf-cross | Thread/Zigbee/802.15.4：Thread 网络参数（PAN ID/Channel/Master Key） | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：Thread 网络参数（PAN ID/Channel/Master Key）（nRF5340 ↔ nRF54 · R05-003） |
| [r05-nrf-cross-pinout-004.md](./r05-nrf-cross-pinout-004.md) | 引脚映射 | nrf-cross | LoRaWAN/Sub-GHz：LoRaWAN 发送占空比与空中时间 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：LoRaWAN 发送占空比与空中时间（nRF52 ↔ nRF5340 · R05-004） |
| [r05-nrf-cross-pinout-005.md](./r05-nrf-cross-pinout-005.md) | 引脚映射 | nrf-cross | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：MQTT Keep Alive 与 PINGREQ（nRF52 ↔ nRF54 · R05-005） |
| [r05-nrf-cross-periph-001.md](./r05-nrf-cross-periph-001.md) | 外设/寄存器 | nrf-cross | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：LoRa 点对点/中继（nRF5340 ↔ nRF54 · R05-001） |
| [r05-nrf-cross-periph-002.md](./r05-nrf-cross-periph-002.md) | 外设/寄存器 | nrf-cross | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：AT 模组 MQTT 指令（nRF52 ↔ nRF5340 · R05-002） |
| [r05-nrf-cross-periph-003.md](./r05-nrf-cross-periph-003.md) | 外设/寄存器 | nrf-cross | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：TLS 抓包与密钥日志（nRF52 ↔ nRF54 · R05-003） |
| [r05-nrf-cross-periph-004.md](./r05-nrf-cross-periph-004.md) | 外设/寄存器 | nrf-cross | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：网络命名空间/容器网络（nRF5340 ↔ nRF54 · R05-004） |
| [r05-nrf-cross-periph-005.md](./r05-nrf-cross-periph-005.md) | 外设/寄存器 | nrf-cross | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：Wi-Fi OTA 下载与校验（nRF52 ↔ nRF5340 · R05-005） |
| [r05-nrf-cross-periph-006.md](./r05-nrf-cross-periph-006.md) | 外设/寄存器 | nrf-cross | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：BLE 抓包（Sniffer/btmon）（nRF52 ↔ nRF54 · R05-006） |
| [r05-nrf-cross-wiring-001.md](./r05-nrf-cross-wiring-001.md) | 模块接线 | nrf-cross | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：Wi-Fi 2.4 GHz 频段选择（nRF52 ↔ nRF54 · R05-001） |
| [r05-nrf-cross-wiring-002.md](./r05-nrf-cross-wiring-002.md) | 模块接线 | nrf-cross | BLE/蓝牙低功耗：BLE OTA/DFU | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：BLE OTA/DFU（nRF5340 ↔ nRF54 · R05-002） |
| [r05-nrf-cross-wiring-003.md](./r05-nrf-cross-wiring-003.md) | 模块接线 | nrf-cross | 以太网/LwIP：以太网变压器与 RJ45 接线 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：以太网变压器与 RJ45 接线（nRF52 ↔ nRF5340 · R05-003） |
| [r05-nrf-cross-toolchain-001.md](./r05-nrf-cross-toolchain-001.md) | 工具链命令 | nrf-cross | BLE/蓝牙低功耗：BLE 天线匹配与净空 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：BLE 天线匹配与净空（nRF52 ↔ nRF5340 · R05-001） |
| [r05-nrf-cross-toolchain-002.md](./r05-nrf-cross-toolchain-002.md) | 工具链命令 | nrf-cross | 以太网/LwIP：以太网低功耗/唤醒（按型号） | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：以太网低功耗/唤醒（按型号）（nRF52 ↔ nRF54 · R05-002） |
| [r05-nrf-cross-toolchain-003.md](./r05-nrf-cross-toolchain-003.md) | 工具链命令 | nrf-cross | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：Thread 安全与密钥轮换（nRF5340 ↔ nRF54 · R05-003） |
| [r05-nrf-cross-toolchain-004.md](./r05-nrf-cross-toolchain-004.md) | 工具链命令 | nrf-cross | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：LoRaWAN 固件 OTA（按支持）（nRF52 ↔ nRF5340 · R05-004） |
| [r05-nrf-cross-toolchain-005.md](./r05-nrf-cross-toolchain-005.md) | 工具链命令 | nrf-cross | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：MQTT CONNECT 与 Clean Session（nRF52 ↔ nRF54 · R05-005） |
| [r05-nrf-cross-error-001.md](./r05-nrf-cross-error-001.md) | 错误码 | nrf-cross | BLE/蓝牙低功耗：BLE 多连接与连接调度 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：BLE 多连接与连接调度（nRF5340 ↔ nRF54 · R05-001） |
| [r05-nrf-cross-error-002.md](./r05-nrf-cross-error-002.md) | 错误码 | nrf-cross | 以太网/LwIP：MAC 地址与协议栈配置 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：MAC 地址与协议栈配置（nRF52 ↔ nRF5340 · R05-002） |
| [r05-nrf-cross-error-003.md](./r05-nrf-cross-error-003.md) | 错误码 | nrf-cross | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 错误码速查表：Thread 边界路由器防火墙/前缀（nRF52 ↔ nRF54 · R05-003） |
| [r05-nrf-cross-error-004.md](./r05-nrf-cross-error-004.md) | 错误码 | nrf-cross | LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：LoRaWAN 入网 OTAA/ABP（nRF5340 ↔ nRF54 · R05-004） |
| [r05-nrf-cross-api-001.md](./r05-nrf-cross-api-001.md) | API 对照 | nrf-cross | LoRaWAN/Sub-GHz：LoRaWAN 频段与信道计划 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：LoRaWAN 频段与信道计划（nRF52 ↔ nRF54 · R05-001） |
| [r05-nrf-cross-api-002.md](./r05-nrf-cross-api-002.md) | API 对照 | nrf-cross | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 API 对照速查表：MQTT SUBSCRIBE 与主题通配符（nRF5340 ↔ nRF54 · R05-002） |
| [r05-nrf-cross-api-003.md](./r05-nrf-cross-api-003.md) | API 对照 | nrf-cross | TLS/DTLS/安全连接：SNI 与主机名校验 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：SNI 与主机名校验（nRF52 ↔ nRF5340 · R05-003） |
| [r05-nrf-cross-api-004.md](./r05-nrf-cross-api-004.md) | API 对照 | nrf-cross | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：ICMP ping 与连通性（nRF52 ↔ nRF54 · R05-004） |
| [r05-nrf-cross-porting-001.md](./r05-nrf-cross-porting-001.md) | 移植/验证 | nrf-cross | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——PSA Crypto/硬件加密加速（按型号）（R05-001） |
| [r05-nrf-cross-porting-002.md](./r05-nrf-cross-porting-002.md) | 移植/验证 | nrf-cross | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——网络抓包 tcpdump/Wireshark（R05-002） |
| [r05-nrf-cross-porting-003.md](./r05-nrf-cross-porting-003.md) | 移植/验证 | nrf-cross | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（R05-003） |
| [r05-nrf52-pinout-001.md](./r05-nrf52-pinout-001.md) | 引脚映射 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | nRF52 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（nRF52840-DK · R05-001） |
| [r05-nrf52-pinout-002.md](./r05-nrf52-pinout-002.md) | 引脚映射 | nrf52 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | nRF52 引脚映射速查表：MQTT 主题设计与 QoS 选择（nRF52840 Dongle · R05-002） |
| [r05-nrf52-pinout-003.md](./r05-nrf52-pinout-003.md) | 引脚映射 | nrf52 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | nRF52 引脚映射速查表：外接 AT 网关：随机数熵源与 RNG（nRF52832-DK · R05-003） |
| [r05-nrf52-pinout-004.md](./r05-nrf52-pinout-004.md) | 引脚映射 | nrf52 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | nRF52 引脚映射速查表：弱网/丢包/延迟模拟 tc netem（nRF52833-DK · R05-004） |
| [r05-nrf52-pinout-005.md](./r05-nrf52-pinout-005.md) | 引脚映射 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | nRF52 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（Seeed XIAO nRF52840 · R05-005） |
| [r05-nrf52-pinout-006.md](./r05-nrf52-pinout-006.md) | 引脚映射 | nrf52 | BLE/蓝牙低功耗：BLE 连接参数与 MTU | nRF52 引脚映射速查表：BLE 连接参数与 MTU（Adafruit Feather nRF52840 · R05-006） |
| [r05-nrf52-pinout-007.md](./r05-nrf52-pinout-007.md) | 引脚映射 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | nRF52 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（nRF52840-DK · R05-007） |
| [r05-nrf52-pinout-008.md](./r05-nrf52-pinout-008.md) | 引脚映射 | nrf52 | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | nRF52 引脚映射速查表：Thread 入网与 Commissioner（nRF52840 Dongle · R05-008） |
| [r05-nrf52-pinout-009.md](./r05-nrf52-pinout-009.md) | 引脚映射 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | nRF52 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（nRF52832-DK · R05-009） |
| [r05-nrf52-pinout-010.md](./r05-nrf52-pinout-010.md) | 引脚映射 | nrf52 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | nRF52 引脚映射速查表：MQTT 断线重连与退避（nRF52833-DK · R05-010） |
| [r05-nrf52-pinout-011.md](./r05-nrf52-pinout-011.md) | 引脚映射 | nrf52 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | nRF52 引脚映射速查表：DTLS 与 UDP 安全（Seeed XIAO nRF52840 · R05-011） |
| [r05-nrf52-pinout-012.md](./r05-nrf52-pinout-012.md) | 引脚映射 | nrf52 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | nRF52 引脚映射速查表：LwIP 内存与 pbuf 调优（Adafruit Feather nRF52840 · R05-012） |
| [r05-nrf52-pinout-013.md](./r05-nrf52-pinout-013.md) | 引脚映射 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | nRF52 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（nRF52840-DK · R05-013） |
| [r05-nrf52-pinout-014.md](./r05-nrf52-pinout-014.md) | 引脚映射 | nrf52 | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | nRF52 引脚映射速查表：BLE 网关桥接 MQTT（nRF52840 Dongle · R05-014） |
| [r05-nrf52-pinout-015.md](./r05-nrf52-pinout-015.md) | 引脚映射 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | nRF52 引脚映射速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（nRF52832-DK · R05-015） |
| [r05-nrf52-pinout-016.md](./r05-nrf52-pinout-016.md) | 引脚映射 | nrf52 | Thread/Zigbee/802.15.4：Matter over Thread 配网 | nRF52 引脚映射速查表：Matter over Thread 配网（nRF52833-DK · R05-016） |
| [r05-nrf52-pinout-017.md](./r05-nrf52-pinout-017.md) | 引脚映射 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | nRF52 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（Seeed XIAO nRF52840 · R05-017） |
| [r05-nrf52-pinout-018.md](./r05-nrf52-pinout-018.md) | 引脚映射 | nrf52 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | nRF52 引脚映射速查表：MQTT 主题设计与 QoS 选择（Adafruit Feather nRF52840 · R05-018） |
| [r05-nrf52-pinout-019.md](./r05-nrf52-pinout-019.md) | 引脚映射 | nrf52 | TLS/DTLS/安全连接：随机数熵源与 RNG | nRF52 引脚映射速查表：随机数熵源与 RNG（nRF52840-DK · R05-019） |
| [r05-nrf52-pinout-020.md](./r05-nrf52-pinout-020.md) | 引脚映射 | nrf52 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | nRF52 引脚映射速查表：弱网/丢包/延迟模拟 tc netem（nRF52840 Dongle · R05-020） |
| [r05-nrf52-pinout-021.md](./r05-nrf52-pinout-021.md) | 引脚映射 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | nRF52 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（nRF52832-DK · R05-021） |
| [r05-nrf52-pinout-022.md](./r05-nrf52-pinout-022.md) | 引脚映射 | nrf52 | BLE/蓝牙低功耗：BLE 连接参数与 MTU | nRF52 引脚映射速查表：BLE 连接参数与 MTU（nRF52833-DK · R05-022） |
| [r05-nrf52-pinout-023.md](./r05-nrf52-pinout-023.md) | 引脚映射 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | nRF52 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（Seeed XIAO nRF52840 · R05-023） |
| [r05-nrf52-pinout-024.md](./r05-nrf52-pinout-024.md) | 引脚映射 | nrf52 | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | nRF52 引脚映射速查表：Thread 入网与 Commissioner（Adafruit Feather nRF52840 · R05-024） |
| [r05-nrf52-pinout-025.md](./r05-nrf52-pinout-025.md) | 引脚映射 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | nRF52 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（nRF52840-DK · R05-025） |
| [r05-nrf52-pinout-026.md](./r05-nrf52-pinout-026.md) | 引脚映射 | nrf52 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | nRF52 引脚映射速查表：MQTT 断线重连与退避（nRF52840 Dongle · R05-026） |
| [r05-nrf52-pinout-027.md](./r05-nrf52-pinout-027.md) | 引脚映射 | nrf52 | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | nRF52 引脚映射速查表：外接 AT 网关：DTLS 与 UDP 安全（nRF52832-DK · R05-027） |
| [r05-nrf52-periph-001.md](./r05-nrf52-periph-001.md) | 外设/寄存器 | nrf52 | Thread/Zigbee/802.15.4：Matter over Thread 配网 | nRF52 外设/寄存器速查表：Matter over Thread 配网（nRF52840 Dongle · R05-001） |
| [r05-nrf52-periph-002.md](./r05-nrf52-periph-002.md) | 外设/寄存器 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | nRF52 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（nRF52832-DK · R05-002） |
| [r05-nrf52-periph-003.md](./r05-nrf52-periph-003.md) | 外设/寄存器 | nrf52 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | nRF52 外设/寄存器速查表：MQTT 主题设计与 QoS 选择（nRF52833-DK · R05-003） |
| [r05-nrf52-periph-004.md](./r05-nrf52-periph-004.md) | 外设/寄存器 | nrf52 | TLS/DTLS/安全连接：随机数熵源与 RNG | nRF52 外设/寄存器速查表：随机数熵源与 RNG（Seeed XIAO nRF52840 · R05-004） |
| [r05-nrf52-periph-005.md](./r05-nrf52-periph-005.md) | 外设/寄存器 | nrf52 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | nRF52 外设/寄存器速查表：弱网/丢包/延迟模拟 tc netem（Adafruit Feather nRF52840 · R05-005） |
| [r05-nrf52-periph-006.md](./r05-nrf52-periph-006.md) | 外设/寄存器 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | nRF52 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（nRF52840-DK · R05-006） |
| [r05-nrf52-periph-007.md](./r05-nrf52-periph-007.md) | 外设/寄存器 | nrf52 | BLE/蓝牙低功耗：BLE 连接参数与 MTU | nRF52 外设/寄存器速查表：BLE 连接参数与 MTU（nRF52840 Dongle · R05-007） |
| [r05-nrf52-periph-008.md](./r05-nrf52-periph-008.md) | 外设/寄存器 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | nRF52 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（nRF52832-DK · R05-008） |
| [r05-nrf52-periph-009.md](./r05-nrf52-periph-009.md) | 外设/寄存器 | nrf52 | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | nRF52 外设/寄存器速查表：Thread 入网与 Commissioner（nRF52833-DK · R05-009） |
| [r05-nrf52-periph-010.md](./r05-nrf52-periph-010.md) | 外设/寄存器 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | nRF52 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（Seeed XIAO nRF52840 · R05-010） |
| [r05-nrf52-periph-011.md](./r05-nrf52-periph-011.md) | 外设/寄存器 | nrf52 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | nRF52 外设/寄存器速查表：MQTT 断线重连与退避（Adafruit Feather nRF52840 · R05-011） |
| [r05-nrf52-periph-012.md](./r05-nrf52-periph-012.md) | 外设/寄存器 | nrf52 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | nRF52 外设/寄存器速查表：DTLS 与 UDP 安全（nRF52840-DK · R05-012） |
| [r05-nrf52-periph-013.md](./r05-nrf52-periph-013.md) | 外设/寄存器 | nrf52 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | nRF52 外设/寄存器速查表：LwIP 内存与 pbuf 调优（nRF52840 Dongle · R05-013） |
| [r05-nrf52-periph-014.md](./r05-nrf52-periph-014.md) | 外设/寄存器 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | nRF52 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（nRF52832-DK · R05-014） |
| [r05-nrf52-periph-015.md](./r05-nrf52-periph-015.md) | 外设/寄存器 | nrf52 | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | nRF52 外设/寄存器速查表：BLE 网关桥接 MQTT（nRF52833-DK · R05-015） |
| [r05-nrf52-periph-016.md](./r05-nrf52-periph-016.md) | 外设/寄存器 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | nRF52 外设/寄存器速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（Seeed XIAO nRF52840 · R05-016） |
| [r05-nrf52-periph-017.md](./r05-nrf52-periph-017.md) | 外设/寄存器 | nrf52 | Thread/Zigbee/802.15.4：Matter over Thread 配网 | nRF52 外设/寄存器速查表：Matter over Thread 配网（Adafruit Feather nRF52840 · R05-017） |
| [r05-nrf52-periph-018.md](./r05-nrf52-periph-018.md) | 外设/寄存器 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | nRF52 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（nRF52840-DK · R05-018） |
| [r05-nrf52-periph-019.md](./r05-nrf52-periph-019.md) | 外设/寄存器 | nrf52 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | nRF52 外设/寄存器速查表：MQTT 主题设计与 QoS 选择（nRF52840 Dongle · R05-019） |
| [r05-nrf52-periph-020.md](./r05-nrf52-periph-020.md) | 外设/寄存器 | nrf52 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | nRF52 外设/寄存器速查表：外接 AT 网关：随机数熵源与 RNG（nRF52832-DK · R05-020） |
| [r05-nrf52-periph-021.md](./r05-nrf52-periph-021.md) | 外设/寄存器 | nrf52 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | nRF52 外设/寄存器速查表：弱网/丢包/延迟模拟 tc netem（nRF52833-DK · R05-021） |
| [r05-nrf52-periph-022.md](./r05-nrf52-periph-022.md) | 外设/寄存器 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | nRF52 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（Seeed XIAO nRF52840 · R05-022） |
| [r05-nrf52-periph-023.md](./r05-nrf52-periph-023.md) | 外设/寄存器 | nrf52 | BLE/蓝牙低功耗：BLE 连接参数与 MTU | nRF52 外设/寄存器速查表：BLE 连接参数与 MTU（Adafruit Feather nRF52840 · R05-023） |
| [r05-nrf52-periph-024.md](./r05-nrf52-periph-024.md) | 外设/寄存器 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | nRF52 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（nRF52840-DK · R05-024） |
| [r05-nrf52-periph-025.md](./r05-nrf52-periph-025.md) | 外设/寄存器 | nrf52 | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | nRF52 外设/寄存器速查表：Thread 入网与 Commissioner（nRF52840 Dongle · R05-025） |
| [r05-nrf52-periph-026.md](./r05-nrf52-periph-026.md) | 外设/寄存器 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | nRF52 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（nRF52832-DK · R05-026） |
| [r05-nrf52-wiring-001.md](./r05-nrf52-wiring-001.md) | 模块接线 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | nRF52 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（nRF52832-DK · R05-001） |
| [r05-nrf52-wiring-002.md](./r05-nrf52-wiring-002.md) | 模块接线 | nrf52 | BLE/蓝牙低功耗：BLE Notify/Indicate 通知 | nRF52 模块接线速查表：BLE Notify/Indicate 通知（nRF52833-DK · R05-002） |
| [r05-nrf52-wiring-003.md](./r05-nrf52-wiring-003.md) | 模块接线 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | nRF52 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（Seeed XIAO nRF52840 · R05-003） |
| [r05-nrf52-wiring-004.md](./r05-nrf52-wiring-004.md) | 模块接线 | nrf52 | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | nRF52 模块接线速查表：Thread IPv6 地址与 SRP（Adafruit Feather nRF52840 · R05-004） |
| [r05-nrf52-wiring-005.md](./r05-nrf52-wiring-005.md) | 模块接线 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | nRF52 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（nRF52840-DK · R05-005） |
| [r05-nrf52-wiring-006.md](./r05-nrf52-wiring-006.md) | 模块接线 | nrf52 | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | nRF52 模块接线速查表：MQTT 客户端 ID 冲突（nRF52840 Dongle · R05-006） |
| [r05-nrf52-wiring-007.md](./r05-nrf52-wiring-007.md) | 模块接线 | nrf52 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | nRF52 模块接线速查表：AT 模组 SSL 配置（AT+CIPSSL）（nRF52832-DK · R05-007） |
| [r05-nrf52-wiring-008.md](./r05-nrf52-wiring-008.md) | 模块接线 | nrf52 | TCP/UDP/IP/网络调试：路由与默认网关 | nRF52 模块接线速查表：路由与默认网关（nRF52833-DK · R05-008） |
| [r05-nrf52-wiring-009.md](./r05-nrf52-wiring-009.md) | 模块接线 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | nRF52 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（Seeed XIAO nRF52840 · R05-009） |
| [r05-nrf52-wiring-010.md](./r05-nrf52-wiring-010.md) | 模块接线 | nrf52 | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | nRF52 模块接线速查表：BLE 低功耗连接间隔（Adafruit Feather nRF52840 · R05-010） |
| [r05-nrf52-wiring-011.md](./r05-nrf52-wiring-011.md) | 模块接线 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | nRF52 模块接线速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（nRF52840-DK · R05-011） |
| [r05-nrf52-wiring-012.md](./r05-nrf52-wiring-012.md) | 模块接线 | nrf52 | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | nRF52 模块接线速查表：Thread 抓包（802.15.4 Sniffer）（nRF52840 Dongle · R05-012） |
| [r05-nrf52-wiring-013.md](./r05-nrf52-wiring-013.md) | 模块接线 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | nRF52 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（nRF52832-DK · R05-013） |
| [r05-nrf52-toolchain-001.md](./r05-nrf52-toolchain-001.md) | 工具链命令 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | nRF52 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（nRF52833-DK · R05-001） |
| [r05-nrf52-toolchain-002.md](./r05-nrf52-toolchain-002.md) | 工具链命令 | nrf52 | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | nRF52 工具链命令速查表：MQTT 遗嘱消息与 Retain（Seeed XIAO nRF52840 · R05-002） |
| [r05-nrf52-toolchain-003.md](./r05-nrf52-toolchain-003.md) | 工具链命令 | nrf52 | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | nRF52 工具链命令速查表：双向认证 mTLS 客户端证书（Adafruit Feather nRF52840 · R05-003） |
| [r05-nrf52-toolchain-004.md](./r05-nrf52-toolchain-004.md) | 工具链命令 | nrf52 | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | nRF52 工具链命令速查表：Socket 非阻塞与超时（nRF52840-DK · R05-004） |
| [r05-nrf52-toolchain-005.md](./r05-nrf52-toolchain-005.md) | 工具链命令 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | nRF52 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（nRF52840 Dongle · R05-005） |
| [r05-nrf52-toolchain-006.md](./r05-nrf52-toolchain-006.md) | 工具链命令 | nrf52 | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | nRF52 工具链命令速查表：BLE 广播数据格式（AD Structure）（nRF52832-DK · R05-006） |
| [r05-nrf52-toolchain-007.md](./r05-nrf52-toolchain-007.md) | 工具链命令 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | nRF52 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（nRF52833-DK · R05-007） |
| [r05-nrf52-toolchain-008.md](./r05-nrf52-toolchain-008.md) | 工具链命令 | nrf52 | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | nRF52 工具链命令速查表：802.15.4 信道与发射功率（Seeed XIAO nRF52840 · R05-008） |
| [r05-nrf52-toolchain-009.md](./r05-nrf52-toolchain-009.md) | 工具链命令 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | nRF52 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（Adafruit Feather nRF52840 · R05-009） |
| [r05-nrf52-toolchain-010.md](./r05-nrf52-toolchain-010.md) | 工具链命令 | nrf52 | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | nRF52 工具链命令速查表：AT 模组 MQTT 指令（nRF52840-DK · R05-010） |
| [r05-nrf52-toolchain-011.md](./r05-nrf52-toolchain-011.md) | 工具链命令 | nrf52 | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | nRF52 工具链命令速查表：TLS 抓包与密钥日志（nRF52840 Dongle · R05-011） |
| [r05-nrf52-toolchain-012.md](./r05-nrf52-toolchain-012.md) | 工具链命令 | nrf52 | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | nRF52 工具链命令速查表：外接 AT 网关：网络命名空间/容器网络（nRF52832-DK · R05-012） |
| [r05-nrf52-toolchain-013.md](./r05-nrf52-toolchain-013.md) | 工具链命令 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | nRF52 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（nRF52833-DK · R05-013） |
| [r05-nrf52-toolchain-014.md](./r05-nrf52-toolchain-014.md) | 工具链命令 | nrf52 | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | nRF52 工具链命令速查表：BLE 抓包（Sniffer/btmon）（Seeed XIAO nRF52840 · R05-014） |
| [r05-nrf52-toolchain-015.md](./r05-nrf52-toolchain-015.md) | 工具链命令 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | nRF52 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（Adafruit Feather nRF52840 · R05-015） |
| [r05-nrf52-toolchain-016.md](./r05-nrf52-toolchain-016.md) | 工具链命令 | nrf52 | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | nRF52 工具链命令速查表：Thread 节点角色（Leader/Router/Child）（nRF52840-DK · R05-016） |
| [r05-nrf52-toolchain-017.md](./r05-nrf52-toolchain-017.md) | 工具链命令 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | nRF52 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（nRF52840 Dongle · R05-017） |
| [r05-nrf52-toolchain-018.md](./r05-nrf52-toolchain-018.md) | 工具链命令 | nrf52 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | nRF52 工具链命令速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain（nRF52832-DK · R05-018） |
| [r05-nrf52-toolchain-019.md](./r05-nrf52-toolchain-019.md) | 工具链命令 | nrf52 | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | nRF52 工具链命令速查表：双向认证 mTLS 客户端证书（nRF52833-DK · R05-019） |
| [r05-nrf52-toolchain-020.md](./r05-nrf52-toolchain-020.md) | 工具链命令 | nrf52 | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | nRF52 工具链命令速查表：Socket 非阻塞与超时（Seeed XIAO nRF52840 · R05-020） |
| [r05-nrf52-toolchain-021.md](./r05-nrf52-toolchain-021.md) | 工具链命令 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | nRF52 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（Adafruit Feather nRF52840 · R05-021） |
| [r05-nrf52-error-001.md](./r05-nrf52-error-001.md) | 错误码 | nrf52 | TLS/DTLS/安全连接：CA 证书与时间校验 | nRF52 错误码速查表：CA 证书与时间校验（Seeed XIAO nRF52840 · R05-001） |
| [r05-nrf52-error-002.md](./r05-nrf52-error-002.md) | 错误码 | nrf52 | TCP/UDP/IP/网络调试：DNS 解析与缓存 | nRF52 错误码速查表：DNS 解析与缓存（Adafruit Feather nRF52840 · R05-002） |
| [r05-nrf52-error-003.md](./r05-nrf52-error-003.md) | 错误码 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | nRF52 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（nRF52840-DK · R05-003） |
| [r05-nrf52-error-004.md](./r05-nrf52-error-004.md) | 错误码 | nrf52 | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | nRF52 错误码速查表：BLE 安全连接 LE Secure Connections（nRF52840 Dongle · R05-004） |
| [r05-nrf52-error-005.md](./r05-nrf52-error-005.md) | 错误码 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | nRF52 错误码速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（nRF52832-DK · R05-005） |
| [r05-nrf52-error-006.md](./r05-nrf52-error-006.md) | 错误码 | nrf52 | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | nRF52 错误码速查表：Zigbee 协调器与路由（nRF52833-DK · R05-006） |
| [r05-nrf52-error-007.md](./r05-nrf52-error-007.md) | 错误码 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | nRF52 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（Seeed XIAO nRF52840 · R05-007） |
| [r05-nrf52-error-008.md](./r05-nrf52-error-008.md) | 错误码 | nrf52 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | nRF52 错误码速查表：CoAP 请求/响应与 Observe（Adafruit Feather nRF52840 · R05-008） |
| [r05-nrf52-error-009.md](./r05-nrf52-error-009.md) | 错误码 | nrf52 | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | nRF52 错误码速查表：MQTT over TLS 端口 8883（nRF52840-DK · R05-009） |
| [r05-nrf52-error-010.md](./r05-nrf52-error-010.md) | 错误码 | nrf52 | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | nRF52 错误码速查表：防火墙 nftables/iptables（nRF52840 Dongle · R05-010） |
| [r05-nrf52-error-011.md](./r05-nrf52-error-011.md) | 错误码 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | nRF52 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（nRF52832-DK · R05-011） |
| [r05-nrf52-error-012.md](./r05-nrf52-error-012.md) | 错误码 | nrf52 | BLE/蓝牙低功耗：BLE 多连接与连接调度 | nRF52 错误码速查表：BLE 多连接与连接调度（nRF52833-DK · R05-012） |
| [r05-nrf52-error-013.md](./r05-nrf52-error-013.md) | 错误码 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | nRF52 错误码速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（Seeed XIAO nRF52840 · R05-013） |
| [r05-nrf52-error-014.md](./r05-nrf52-error-014.md) | 错误码 | nrf52 | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | nRF52 错误码速查表：Thread 边界路由器防火墙/前缀（Adafruit Feather nRF52840 · R05-014） |
| [r05-nrf52-error-015.md](./r05-nrf52-error-015.md) | 错误码 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | nRF52 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（nRF52840-DK · R05-015） |
| [r05-nrf52-api-001.md](./r05-nrf52-api-001.md) | API 对照 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | nRF52 API 对照速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（Adafruit Feather nRF52840 · R05-001） |
| [r05-nrf52-api-002.md](./r05-nrf52-api-002.md) | API 对照 | nrf52 | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | nRF52 API 对照速查表：Thread 入网与 Commissioner（nRF52840-DK · R05-002） |
| [r05-nrf52-api-003.md](./r05-nrf52-api-003.md) | API 对照 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | nRF52 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（nRF52840 Dongle · R05-003） |
| [r05-nrf52-api-004.md](./r05-nrf52-api-004.md) | API 对照 | nrf52 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | nRF52 API 对照速查表：外接 AT 网关：MQTT 断线重连与退避（nRF52832-DK · R05-004） |
| [r05-nrf52-api-005.md](./r05-nrf52-api-005.md) | API 对照 | nrf52 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | nRF52 API 对照速查表：DTLS 与 UDP 安全（nRF52833-DK · R05-005） |
| [r05-nrf52-api-006.md](./r05-nrf52-api-006.md) | API 对照 | nrf52 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | nRF52 API 对照速查表：LwIP 内存与 pbuf 调优（Seeed XIAO nRF52840 · R05-006） |
| [r05-nrf52-api-007.md](./r05-nrf52-api-007.md) | API 对照 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | nRF52 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（Adafruit Feather nRF52840 · R05-007） |
| [r05-nrf52-api-008.md](./r05-nrf52-api-008.md) | API 对照 | nrf52 | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | nRF52 API 对照速查表：BLE 网关桥接 MQTT（nRF52840-DK · R05-008） |
| [r05-nrf52-api-009.md](./r05-nrf52-api-009.md) | API 对照 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | nRF52 API 对照速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（nRF52840 Dongle · R05-009） |
| [r05-nrf52-api-010.md](./r05-nrf52-api-010.md) | API 对照 | nrf52 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | nRF52 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（nRF52832-DK · R05-010） |
| [r05-nrf52-api-011.md](./r05-nrf52-api-011.md) | API 对照 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | nRF52 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（nRF52833-DK · R05-011） |
| [r05-nrf52-api-012.md](./r05-nrf52-api-012.md) | API 对照 | nrf52 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | nRF52 API 对照速查表：MQTT 主题设计与 QoS 选择（Seeed XIAO nRF52840 · R05-012） |
| [r05-nrf52-api-013.md](./r05-nrf52-api-013.md) | API 对照 | nrf52 | TLS/DTLS/安全连接：随机数熵源与 RNG | nRF52 API 对照速查表：随机数熵源与 RNG（Adafruit Feather nRF52840 · R05-013） |
| [r05-nrf52-api-014.md](./r05-nrf52-api-014.md) | API 对照 | nrf52 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | nRF52 API 对照速查表：弱网/丢包/延迟模拟 tc netem（nRF52840-DK · R05-014） |
| [r05-nrf52-api-015.md](./r05-nrf52-api-015.md) | API 对照 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | nRF52 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（nRF52840 Dongle · R05-015） |
| [r05-nrf52-porting-001.md](./r05-nrf52-porting-001.md) | 移植/验证 | nrf52 | BLE/蓝牙低功耗：BLE GATT 服务与特征值 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——BLE GATT 服务与特征值（nRF5340 → nRF52 · R05-001） |
| [r05-nrf52-porting-002.md](./r05-nrf52-porting-002.md) | 移植/验证 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（STM32F4 → nRF52 · R05-002） |
| [r05-nrf52-porting-003.md](./r05-nrf52-porting-003.md) | 移植/验证 | nrf52 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（nRF54 → nRF52 · R05-003） |
| [r05-nrf52-porting-004.md](./r05-nrf52-porting-004.md) | 移植/验证 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（nRF54 → nRF52 · R05-004） |
| [r05-nrf52-porting-005.md](./r05-nrf52-porting-005.md) | 移植/验证 | nrf52 | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——MQTT over TLS 与 8883（STM32F4 → nRF52 · R05-005） |
| [r05-nrf52-porting-006.md](./r05-nrf52-porting-006.md) | 移植/验证 | nrf52 | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——PSA Crypto/硬件加密加速（按型号）（nRF54 → nRF52 · R05-006） |
| [r05-nrf52-porting-007.md](./r05-nrf52-porting-007.md) | 移植/验证 | nrf52 | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——网络抓包 tcpdump/Wireshark（nRF54 → nRF52 · R05-007） |
| [r05-nrf52-porting-008.md](./r05-nrf52-porting-008.md) | 移植/验证 | nrf52 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（ESP32-S3 → nRF52 · R05-008） |
| [r05-nrf52-porting-009.md](./r05-nrf52-porting-009.md) | 移植/验证 | nrf52 | BLE/蓝牙低功耗：BLE OTA/DFU | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——BLE OTA/DFU（nRF5340 → nRF52 · R05-009） |
| [r05-nrf52-porting-010.md](./r05-nrf52-porting-010.md) | 移植/验证 | nrf52 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（STM32F4 → nRF52 · R05-010） |
| [r05-nrf52-porting-011.md](./r05-nrf52-porting-011.md) | 移植/验证 | nrf52 | Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——Thread 与 Wi-Fi 共存（ESP32-S3 → nRF52 · R05-011） |
| [r05-nrf52-porting-012.md](./r05-nrf52-porting-012.md) | 移植/验证 | nrf52 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（nRF5340 → nRF52 · R05-012） |
| [r05-nrf52-porting-013.md](./r05-nrf52-porting-013.md) | 移植/验证 | nrf52 | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——MQTT 抓包（Wireshark/tshark）（nRF5340 → nRF52 · R05-013） |
| [r05-nrf53-pinout-001.md](./r05-nrf53-pinout-001.md) | 引脚映射 | nrf53 | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | nRF5340 引脚映射速查表：双向认证 mTLS 客户端证书（nRF5340-DK · R05-001） |
| [r05-nrf53-pinout-002.md](./r05-nrf53-pinout-002.md) | 引脚映射 | nrf53 | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | nRF5340 引脚映射速查表：Socket 非阻塞与超时（nRF5340 Audio DK · R05-002） |
| [r05-nrf53-pinout-003.md](./r05-nrf53-pinout-003.md) | 引脚映射 | nrf53 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | nRF5340 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（nRF5340 Dongle · R05-003） |
| [r05-nrf53-pinout-004.md](./r05-nrf53-pinout-004.md) | 引脚映射 | nrf53 | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | nRF5340 引脚映射速查表：BLE 广播数据格式（AD Structure）（Nordic Thingy:53 · R05-004） |
| [r05-nrf53-pinout-005.md](./r05-nrf53-pinout-005.md) | 引脚映射 | nrf53 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | nRF5340 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（nRF5340 SoC（QKAA） · R05-005） |
| [r05-nrf53-pinout-006.md](./r05-nrf53-pinout-006.md) | 引脚映射 | nrf53 | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | nRF5340 引脚映射速查表：802.15.4 信道与发射功率（nRF5340-DK · R05-006） |
| [r05-nrf53-pinout-007.md](./r05-nrf53-pinout-007.md) | 引脚映射 | nrf53 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | nRF5340 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（nRF5340 Audio DK · R05-007） |
| [r05-nrf53-pinout-008.md](./r05-nrf53-pinout-008.md) | 引脚映射 | nrf53 | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | nRF5340 引脚映射速查表：AT 模组 MQTT 指令（nRF5340 Dongle · R05-008） |
| [r05-nrf53-pinout-009.md](./r05-nrf53-pinout-009.md) | 引脚映射 | nrf53 | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | nRF5340 引脚映射速查表：TLS 抓包与密钥日志（Nordic Thingy:53 · R05-009） |
| [r05-nrf53-pinout-010.md](./r05-nrf53-pinout-010.md) | 引脚映射 | nrf53 | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | nRF5340 引脚映射速查表：网络命名空间/容器网络（nRF5340 SoC（QKAA） · R05-010） |
| [r05-nrf53-periph-001.md](./r05-nrf53-periph-001.md) | 外设/寄存器 | nrf53 | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | nRF5340 外设/寄存器速查表：MQTT over TLS 与 8883（nRF5340 Audio DK · R05-001） |
| [r05-nrf53-periph-002.md](./r05-nrf53-periph-002.md) | 外设/寄存器 | nrf53 | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | nRF5340 外设/寄存器速查表：PSA Crypto/硬件加密加速（按型号）（nRF5340 Dongle · R05-002） |
| [r05-nrf53-periph-003.md](./r05-nrf53-periph-003.md) | 外设/寄存器 | nrf53 | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | nRF5340 外设/寄存器速查表：网络抓包 tcpdump/Wireshark（Nordic Thingy:53 · R05-003） |
| [r05-nrf53-periph-004.md](./r05-nrf53-periph-004.md) | 外设/寄存器 | nrf53 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | nRF5340 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（nRF5340 SoC（QKAA） · R05-004） |
| [r05-nrf53-periph-005.md](./r05-nrf53-periph-005.md) | 外设/寄存器 | nrf53 | BLE/蓝牙低功耗：BLE OTA/DFU | nRF5340 外设/寄存器速查表：BLE OTA/DFU（nRF5340-DK · R05-005） |
| [r05-nrf53-periph-006.md](./r05-nrf53-periph-006.md) | 外设/寄存器 | nrf53 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | nRF5340 外设/寄存器速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（nRF5340 Audio DK · R05-006） |
| [r05-nrf53-periph-007.md](./r05-nrf53-periph-007.md) | 外设/寄存器 | nrf53 | Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存 | nRF5340 外设/寄存器速查表：Thread 与 Wi-Fi 共存（nRF5340 Dongle · R05-007） |
| [r05-nrf53-periph-008.md](./r05-nrf53-periph-008.md) | 外设/寄存器 | nrf53 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | nRF5340 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（Nordic Thingy:53 · R05-008） |
| [r05-nrf53-periph-009.md](./r05-nrf53-periph-009.md) | 外设/寄存器 | nrf53 | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | nRF5340 外设/寄存器速查表：MQTT 抓包（Wireshark/tshark）（nRF5340 SoC（QKAA） · R05-009） |
| [r05-nrf53-periph-010.md](./r05-nrf53-periph-010.md) | 外设/寄存器 | nrf53 | TLS/DTLS/安全连接：安全启动与密钥存储 | nRF5340 外设/寄存器速查表：安全启动与密钥存储（nRF5340-DK · R05-010） |
| [r05-nrf53-wiring-001.md](./r05-nrf53-wiring-001.md) | 模块接线 | nrf53 | Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR） | nRF5340 模块接线速查表：Thread 边界路由器（OTBR）（nRF5340 Dongle · R05-001） |
| [r05-nrf53-wiring-002.md](./r05-nrf53-wiring-002.md) | 模块接线 | nrf53 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | nRF5340 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（Nordic Thingy:53 · R05-002） |
| [r05-nrf53-wiring-003.md](./r05-nrf53-wiring-003.md) | 模块接线 | nrf53 | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | nRF5340 模块接线速查表：MQTT SUBSCRIBE 与主题通配符（nRF5340 SoC（QKAA） · R05-003） |
| [r05-nrf53-wiring-004.md](./r05-nrf53-wiring-004.md) | 模块接线 | nrf53 | TLS/DTLS/安全连接：SNI 与主机名校验 | nRF5340 模块接线速查表：SNI 与主机名校验（nRF5340-DK · R05-004） |
| [r05-nrf53-wiring-005.md](./r05-nrf53-wiring-005.md) | 模块接线 | nrf53 | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | nRF5340 模块接线速查表：ICMP ping 与连通性（nRF5340 Audio DK · R05-005） |
| [r05-nrf53-toolchain-001.md](./r05-nrf53-toolchain-001.md) | 工具链命令 | nrf53 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | nRF5340 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（Nordic Thingy:53 · R05-001） |
| [r05-nrf53-toolchain-002.md](./r05-nrf53-toolchain-002.md) | 工具链命令 | nrf53 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | nRF5340 工具链命令速查表：WebSocket 与即时消息（nRF5340 SoC（QKAA） · R05-002） |
| [r05-nrf53-toolchain-003.md](./r05-nrf53-toolchain-003.md) | 工具链命令 | nrf53 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | nRF5340 工具链命令速查表：HTTPS OTA 签名与防回滚（nRF5340-DK · R05-003） |
| [r05-nrf53-toolchain-004.md](./r05-nrf53-toolchain-004.md) | 工具链命令 | nrf53 | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | nRF5340 工具链命令速查表：iperf3 吞吐与丢包（nRF5340 Audio DK · R05-004） |
| [r05-nrf53-toolchain-005.md](./r05-nrf53-toolchain-005.md) | 工具链命令 | nrf53 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | nRF5340 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（nRF5340 Dongle · R05-005） |
| [r05-nrf53-toolchain-006.md](./r05-nrf53-toolchain-006.md) | 工具链命令 | nrf53 | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | nRF5340 工具链命令速查表：BLE Mesh/Thread 共存（Nordic Thingy:53 · R05-006） |
| [r05-nrf53-toolchain-007.md](./r05-nrf53-toolchain-007.md) | 工具链命令 | nrf53 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | nRF5340 工具链命令速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（nRF5340 SoC（QKAA） · R05-007） |
| [r05-nrf53-toolchain-008.md](./r05-nrf53-toolchain-008.md) | 工具链命令 | nrf53 | Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR） | nRF5340 工具链命令速查表：Thread 边界路由器（OTBR）（nRF5340-DK · R05-008） |
| [r05-nrf53-error-001.md](./r05-nrf53-error-001.md) | 错误码 | nrf53 | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | nRF5340 错误码速查表：MQTT 客户端 ID 冲突（nRF5340 SoC（QKAA） · R05-001） |
| [r05-nrf53-error-002.md](./r05-nrf53-error-002.md) | 错误码 | nrf53 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | nRF5340 错误码速查表：AT 模组 SSL 配置（AT+CIPSSL）（nRF5340-DK · R05-002） |
| [r05-nrf53-error-003.md](./r05-nrf53-error-003.md) | 错误码 | nrf53 | TCP/UDP/IP/网络调试：路由与默认网关 | nRF5340 错误码速查表：路由与默认网关（nRF5340 Audio DK · R05-003） |
| [r05-nrf53-error-004.md](./r05-nrf53-error-004.md) | 错误码 | nrf53 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | nRF5340 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（nRF5340 Dongle · R05-004） |
| [r05-nrf53-error-005.md](./r05-nrf53-error-005.md) | 错误码 | nrf53 | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | nRF5340 错误码速查表：BLE 低功耗连接间隔（Nordic Thingy:53 · R05-005） |
| [r05-nrf53-error-006.md](./r05-nrf53-error-006.md) | 错误码 | nrf53 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | nRF5340 错误码速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（nRF5340 SoC（QKAA） · R05-006） |
| [r05-nrf53-api-001.md](./r05-nrf53-api-001.md) | API 对照 | nrf53 | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | nRF5340 API 对照速查表：MQTT PUBLISH QoS0/1/2（nRF5340-DK · R05-001） |
| [r05-nrf53-api-002.md](./r05-nrf53-api-002.md) | API 对照 | nrf53 | TLS/DTLS/安全连接：CA 证书与时间校验 | nRF5340 API 对照速查表：CA 证书与时间校验（nRF5340 Audio DK · R05-002） |
| [r05-nrf53-api-003.md](./r05-nrf53-api-003.md) | API 对照 | nrf53 | TCP/UDP/IP/网络调试：DNS 解析与缓存 | nRF5340 API 对照速查表：DNS 解析与缓存（nRF5340 Dongle · R05-003） |
| [r05-nrf53-api-004.md](./r05-nrf53-api-004.md) | API 对照 | nrf53 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | nRF5340 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（Nordic Thingy:53 · R05-004） |
| [r05-nrf53-api-005.md](./r05-nrf53-api-005.md) | API 对照 | nrf53 | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | nRF5340 API 对照速查表：BLE 安全连接 LE Secure Connections（nRF5340 SoC（QKAA） · R05-005） |
| [r05-nrf53-api-006.md](./r05-nrf53-api-006.md) | API 对照 | nrf53 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | nRF5340 API 对照速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（nRF5340-DK · R05-006） |
| [r05-nrf53-porting-001.md](./r05-nrf53-porting-001.md) | 移植/验证 | nrf53 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——DTLS 与 UDP 安全（STM32F4 → nRF5340 · R05-001） |
| [r05-nrf53-porting-002.md](./r05-nrf53-porting-002.md) | 移植/验证 | nrf53 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——LwIP 内存与 pbuf 调优（STM32F4 → nRF5340 · R05-002） |
| [r05-nrf53-porting-003.md](./r05-nrf53-porting-003.md) | 移植/验证 | nrf53 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（nRF52 → nRF5340 · R05-003） |
| [r05-nrf53-porting-004.md](./r05-nrf53-porting-004.md) | 移植/验证 | nrf53 | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——BLE 网关桥接 MQTT（nRF54 → nRF5340 · R05-004） |
| [r05-nrf53-porting-005.md](./r05-nrf53-porting-005.md) | 移植/验证 | nrf53 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——外接以太网控制器（SPI W5500）：PoE 供电与隔离（nRF52 → nRF5340 · R05-005） |
| [r05-nrf54-pinout-001.md](./r05-nrf54-pinout-001.md) | 引脚映射 | nrf54 | TLS/DTLS/安全连接：SNI 与主机名校验 | nRF54 引脚映射速查表：SNI 与主机名校验（nRF54L15 DK · R05-001） |
| [r05-nrf54-pinout-002.md](./r05-nrf54-pinout-002.md) | 引脚映射 | nrf54 | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | nRF54 引脚映射速查表：ICMP ping 与连通性（nRF54L15（QFN/USB） · R05-002） |
| [r05-nrf54-pinout-003.md](./r05-nrf54-pinout-003.md) | 引脚映射 | nrf54 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | nRF54 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（nRF54H20 DK · R05-003） |
| [r05-nrf54-pinout-004.md](./r05-nrf54-pinout-004.md) | 引脚映射 | nrf54 | BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY | nRF54 引脚映射速查表：BLE 2M PHY 与 Coded PHY（nRF54L10 · R05-004） |
| [r05-nrf54-pinout-005.md](./r05-nrf54-pinout-005.md) | 引脚映射 | nrf54 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | nRF54 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（Seeed XIAO nRF54L15 · R05-005） |
| [r05-nrf54-pinout-006.md](./r05-nrf54-pinout-006.md) | 引脚映射 | nrf54 | Thread/Zigbee/802.15.4：Zigbee 应用层 ZCL 簇 | nRF54 引脚映射速查表：Zigbee 应用层 ZCL 簇（nRF54L15 DK · R05-006） |
| [r05-nrf54-pinout-007.md](./r05-nrf54-pinout-007.md) | 引脚映射 | nrf54 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | nRF54 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（nRF54L15（QFN/USB） · R05-007） |
| [r05-nrf54-pinout-008.md](./r05-nrf54-pinout-008.md) | 引脚映射 | nrf54 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | nRF54 引脚映射速查表：WebSocket 与即时消息（nRF54H20 DK · R05-008） |
| [r05-nrf54-periph-001.md](./r05-nrf54-periph-001.md) | 外设/寄存器 | nrf54 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | nRF54 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（nRF54L15（QFN/USB） · R05-001） |
| [r05-nrf54-periph-002.md](./r05-nrf54-periph-002.md) | 外设/寄存器 | nrf54 | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | nRF54 外设/寄存器速查表：Zigbee 协调器与路由（nRF54H20 DK · R05-002） |
| [r05-nrf54-periph-003.md](./r05-nrf54-periph-003.md) | 外设/寄存器 | nrf54 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | nRF54 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（nRF54L10 · R05-003） |
| [r05-nrf54-periph-004.md](./r05-nrf54-periph-004.md) | 外设/寄存器 | nrf54 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | nRF54 外设/寄存器速查表：CoAP 请求/响应与 Observe（Seeed XIAO nRF54L15 · R05-004） |
| [r05-nrf54-periph-005.md](./r05-nrf54-periph-005.md) | 外设/寄存器 | nrf54 | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | nRF54 外设/寄存器速查表：MQTT over TLS 端口 8883（nRF54L15 DK · R05-005） |
| [r05-nrf54-periph-006.md](./r05-nrf54-periph-006.md) | 外设/寄存器 | nrf54 | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | nRF54 外设/寄存器速查表：防火墙 nftables/iptables（nRF54L15（QFN/USB） · R05-006） |
| [r05-nrf54-periph-007.md](./r05-nrf54-periph-007.md) | 外设/寄存器 | nrf54 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | nRF54 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（nRF54H20 DK · R05-007） |
| [r05-nrf54-periph-008.md](./r05-nrf54-periph-008.md) | 外设/寄存器 | nrf54 | BLE/蓝牙低功耗：BLE 多连接与连接调度 | nRF54 外设/寄存器速查表：BLE 多连接与连接调度（nRF54L10 · R05-008） |
| [r05-nrf54-wiring-001.md](./r05-nrf54-wiring-001.md) | 模块接线 | nrf54 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持） | nRF54 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持）（nRF54H20 DK · R05-001） |
| [r05-nrf54-wiring-002.md](./r05-nrf54-wiring-002.md) | 模块接线 | nrf54 | BLE/蓝牙低功耗：BLE GATT 服务与特征值 | nRF54 模块接线速查表：BLE GATT 服务与特征值（nRF54L10 · R05-002） |
| [r05-nrf54-wiring-003.md](./r05-nrf54-wiring-003.md) | 模块接线 | nrf54 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | nRF54 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（Seeed XIAO nRF54L15 · R05-003） |
| [r05-nrf54-wiring-004.md](./r05-nrf54-wiring-004.md) | 模块接线 | nrf54 | Thread/Zigbee/802.15.4：Thread UDP/CoAP 通信 | nRF54 模块接线速查表：Thread UDP/CoAP 通信（nRF54L15 DK · R05-004） |
| [r05-nrf54-toolchain-001.md](./r05-nrf54-toolchain-001.md) | 工具链命令 | nrf54 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | nRF54 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（nRF54L10 · R05-001） |
| [r05-nrf54-toolchain-002.md](./r05-nrf54-toolchain-002.md) | 工具链命令 | nrf54 | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | nRF54 工具链命令速查表：Thread 入网与 Commissioner（Seeed XIAO nRF54L15 · R05-002） |
| [r05-nrf54-toolchain-003.md](./r05-nrf54-toolchain-003.md) | 工具链命令 | nrf54 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | nRF54 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（nRF54L15 DK · R05-003） |
| [r05-nrf54-toolchain-004.md](./r05-nrf54-toolchain-004.md) | 工具链命令 | nrf54 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | nRF54 工具链命令速查表：MQTT 断线重连与退避（nRF54L15（QFN/USB） · R05-004） |
| [r05-nrf54-toolchain-005.md](./r05-nrf54-toolchain-005.md) | 工具链命令 | nrf54 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | nRF54 工具链命令速查表：DTLS 与 UDP 安全（nRF54H20 DK · R05-005） |
| [r05-nrf54-toolchain-006.md](./r05-nrf54-toolchain-006.md) | 工具链命令 | nrf54 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | nRF54 工具链命令速查表：LwIP 内存与 pbuf 调优（nRF54L10 · R05-006） |
| [r05-nrf54-error-001.md](./r05-nrf54-error-001.md) | 错误码 | nrf54 | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | nRF54 错误码速查表：ICMP ping 与连通性（Seeed XIAO nRF54L15 · R05-001） |
| [r05-nrf54-error-002.md](./r05-nrf54-error-002.md) | 错误码 | nrf54 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | nRF54 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（nRF54L15 DK · R05-002） |
| [r05-nrf54-error-003.md](./r05-nrf54-error-003.md) | 错误码 | nrf54 | BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY | nRF54 错误码速查表：BLE 2M PHY 与 Coded PHY（nRF54L15（QFN/USB） · R05-003） |
| [r05-nrf54-error-004.md](./r05-nrf54-error-004.md) | 错误码 | nrf54 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | nRF54 错误码速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（nRF54H20 DK · R05-004） |
| [r05-nrf54-error-005.md](./r05-nrf54-error-005.md) | 错误码 | nrf54 | Thread/Zigbee/802.15.4：Zigbee 应用层 ZCL 簇 | nRF54 错误码速查表：Zigbee 应用层 ZCL 簇（nRF54L10 · R05-005） |
| [r05-nrf54-api-001.md](./r05-nrf54-api-001.md) | API 对照 | nrf54 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | nRF54 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（nRF54L15 DK · R05-001） |
| [r05-nrf54-api-002.md](./r05-nrf54-api-002.md) | API 对照 | nrf54 | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | nRF54 API 对照速查表：MQTT SUBSCRIBE 与主题通配符（nRF54L15（QFN/USB） · R05-002） |
| [r05-nrf54-api-003.md](./r05-nrf54-api-003.md) | API 对照 | nrf54 | TLS/DTLS/安全连接：SNI 与主机名校验 | nRF54 API 对照速查表：SNI 与主机名校验（nRF54H20 DK · R05-003） |
| [r05-nrf54-api-004.md](./r05-nrf54-api-004.md) | API 对照 | nrf54 | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | nRF54 API 对照速查表：ICMP ping 与连通性（nRF54L10 · R05-004） |
| [r05-nrf54-api-005.md](./r05-nrf54-api-005.md) | API 对照 | nrf54 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | nRF54 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（Seeed XIAO nRF54L15 · R05-005） |
| [r05-nrf54-porting-001.md](./r05-nrf54-porting-001.md) | 移植/验证 | nrf54 | Thread/Zigbee/802.15.4：Matter over Thread 配网 | nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——Matter over Thread 配网（ESP32-S3 → nRF54 · R05-001） |
| [r05-nrf54-porting-002.md](./r05-nrf54-porting-002.md) | 移植/验证 | nrf54 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（nRF52 → nRF54 · R05-002） |
| [r05-nrf54-porting-003.md](./r05-nrf54-porting-003.md) | 移植/验证 | nrf54 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——MQTT 主题设计与 QoS 选择（ESP32-S3 → nRF54 · R05-003） |
| [r05-nrf54-porting-004.md](./r05-nrf54-porting-004.md) | 移植/验证 | nrf54 | TLS/DTLS/安全连接：随机数熵源与 RNG | nRF54 移植/验证速查表：从 STM32F4 迁到 nRF54——随机数熵源与 RNG（STM32F4 → nRF54 · R05-004） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 250 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 4 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 50 |
| 中断优先级与响应（`interrupt`） | 49 |
| 时钟树与定时源（`clock`） | 50 |
| 看门狗与复位安全（`watchdog`） | 53 |
| 调度与实时性（`scheduling`） | 48 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| nrf52 | 130 | 引脚映射 27、外设/寄存器 26、模块接线 13、工具链命令 21、错误码 15、API 对照 15、移植/验证 13 |
| nrf53 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |
| nrf54 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 4、工具链命令 6、错误码 5、API 对照 5、移植/验证 4 |
| nrf-cross | 30 | 引脚映射 5、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-nrf-cross-pinout-001.md](./r06-nrf-cross-pinout-001.md) | 引脚映射 | nrf-cross | RTOS 内核与并发：二值信号量与计数信号量 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：二值信号量与计数信号量（nRF52 ↔ nRF5340 · R06-001） |
| [r06-nrf-cross-pinout-002.md](./r06-nrf-cross-pinout-002.md) | 引脚映射 | nrf-cross | 中断优先级与响应：向量表重定位与 Bootloader | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 引脚映射速查表：向量表重定位与 Bootloader（nRF52 ↔ nRF54L15 · R06-002） |
| [r06-nrf-cross-pinout-003.md](./r06-nrf-cross-pinout-003.md) | 引脚映射 | nrf-cross | 时钟树与定时源：时钟失效检测与安全切换 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 引脚映射速查表：时钟失效检测与安全切换（nRF5340 ↔ nRF54L15 · R06-003） |
| [r06-nrf-cross-pinout-004.md](./r06-nrf-cross-pinout-004.md) | 引脚映射 | nrf-cross | 看门狗与复位安全：看门狗与调试冻结 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：看门狗与调试冻结（nRF52 ↔ nRF5340 · R06-004） |
| [r06-nrf-cross-pinout-005.md](./r06-nrf-cross-pinout-005.md) | 引脚映射 | nrf-cross | 调度与实时性：抖动测量与周期抖动 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 引脚映射速查表：抖动测量与周期抖动（nRF52 ↔ nRF54L15 · R06-005） |
| [r06-nrf-cross-periph-001.md](./r06-nrf-cross-periph-001.md) | 外设/寄存器 | nrf-cross | 看门狗与复位安全：独立看门狗超时计算 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 外设/寄存器速查表：独立看门狗超时计算（nRF5340 ↔ nRF54L15 · R06-001） |
| [r06-nrf-cross-periph-002.md](./r06-nrf-cross-periph-002.md) | 外设/寄存器 | nrf-cross | 调度与实时性：优先级调度与就绪队列 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：优先级调度与就绪队列（nRF52 ↔ nRF5340 · R06-002） |
| [r06-nrf-cross-periph-003.md](./r06-nrf-cross-periph-003.md) | 外设/寄存器 | nrf-cross | RTOS 内核与并发：任务栈大小与高水位线 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：任务栈大小与高水位线（nRF52 ↔ nRF54L15 · R06-003） |
| [r06-nrf-cross-periph-004.md](./r06-nrf-cross-periph-004.md) | 外设/寄存器 | nrf-cross | 中断优先级与响应：中断嵌套与优先级屏蔽 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 外设/寄存器速查表：中断嵌套与优先级屏蔽（nRF5340 ↔ nRF54L15 · R06-004） |
| [r06-nrf-cross-periph-005.md](./r06-nrf-cross-periph-005.md) | 外设/寄存器 | nrf-cross | 时钟树与定时源：RTC 时钟源与低频时钟校准 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：RTC 时钟源与低频时钟校准（nRF52 ↔ nRF5340 · R06-005） |
| [r06-nrf-cross-periph-006.md](./r06-nrf-cross-periph-006.md) | 外设/寄存器 | nrf-cross | 看门狗与复位安全：看门狗复位标志与原因 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：看门狗复位标志与原因（nRF52 ↔ nRF54L15 · R06-006） |
| [r06-nrf-cross-wiring-001.md](./r06-nrf-cross-wiring-001.md) | 模块接线 | nrf-cross | 调度与实时性：抖动测量与周期抖动 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 模块接线速查表：抖动测量与周期抖动（nRF52 ↔ nRF54L15 · R06-001） |
| [r06-nrf-cross-wiring-002.md](./r06-nrf-cross-wiring-002.md) | 模块接线 | nrf-cross | RTOS 内核与并发：流缓冲区与消息缓冲区 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 模块接线速查表：流缓冲区与消息缓冲区（nRF5340 ↔ nRF54L15 · R06-002） |
| [r06-nrf-cross-wiring-003.md](./r06-nrf-cross-wiring-003.md) | 模块接线 | nrf-cross | 中断优先级与响应：ISR 最小化与延迟处理 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：ISR 最小化与延迟处理（nRF52 ↔ nRF5340 · R06-003） |
| [r06-nrf-cross-toolchain-001.md](./r06-nrf-cross-toolchain-001.md) | 工具链命令 | nrf-cross | 看门狗与复位安全：看门狗间隔定时模式 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：看门狗间隔定时模式（nRF52 ↔ nRF5340 · R06-001） |
| [r06-nrf-cross-toolchain-002.md](./r06-nrf-cross-toolchain-002.md) | 工具链命令 | nrf-cross | 调度与实时性：调度延迟与抖动测量方法 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 工具链命令速查表：调度延迟与抖动测量方法（nRF52 ↔ nRF54L15 · R06-002） |
| [r06-nrf-cross-toolchain-003.md](./r06-nrf-cross-toolchain-003.md) | 工具链命令 | nrf-cross | RTOS 内核与并发：RTOS IPC 与消息缓冲对照 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 工具链命令速查表：RTOS IPC 与消息缓冲对照（nRF5340 ↔ nRF54L15 · R06-003） |
| [r06-nrf-cross-toolchain-004.md](./r06-nrf-cross-toolchain-004.md) | 工具链命令 | nrf-cross | 中断优先级与响应：硬件异常/故障现场定位 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：硬件异常/故障现场定位（nRF52 ↔ nRF5340 · R06-004） |
| [r06-nrf-cross-toolchain-005.md](./r06-nrf-cross-toolchain-005.md) | 工具链命令 | nrf-cross | 时钟树与定时源：外部 32.768 kHz 晶振 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 工具链命令速查表：外部 32.768 kHz 晶振（nRF52 ↔ nRF54L15 · R06-005） |
| [r06-nrf-cross-error-001.md](./r06-nrf-cross-error-001.md) | 错误码 | nrf-cross | 时钟树与定时源：系统节拍定时器时钟与重载值 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：系统节拍定时器时钟与重载值（nRF5340 ↔ nRF54L15 · R06-001） |
| [r06-nrf-cross-error-002.md](./r06-nrf-cross-error-002.md) | 错误码 | nrf-cross | 看门狗与复位安全：RTC 看门狗与深睡 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：RTC 看门狗与深睡（nRF52 ↔ nRF5340 · R06-002） |
| [r06-nrf-cross-error-003.md](./r06-nrf-cross-error-003.md) | 错误码 | nrf-cross | 调度与实时性：上下文切换时间测量 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 错误码速查表：上下文切换时间测量（nRF52 ↔ nRF54L15 · R06-003） |
| [r06-nrf-cross-error-004.md](./r06-nrf-cross-error-004.md) | 错误码 | nrf-cross | RTOS 内核与并发：递归互斥量与临界区 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：递归互斥量与临界区（nRF5340 ↔ nRF54L15 · R06-004） |
| [r06-nrf-cross-api-001.md](./r06-nrf-cross-api-001.md) | API 对照 | nrf-cross | RTOS 内核与并发：空闲任务与空闲钩子 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：空闲任务与空闲钩子（nRF52 ↔ nRF54L15 · R06-001） |
| [r06-nrf-cross-api-002.md](./r06-nrf-cross-api-002.md) | API 对照 | nrf-cross | 中断优先级与响应：软件中断/异常与上下文切换机制 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 API 对照速查表：软件中断/异常与上下文切换机制（nRF5340 ↔ nRF54L15 · R06-002） |
| [r06-nrf-cross-api-003.md](./r06-nrf-cross-api-003.md) | API 对照 | nrf-cross | 时钟树与定时源：双核时钟域与门控 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：双核时钟域与门控（nRF52 ↔ nRF5340 · R06-003） |
| [r06-nrf-cross-api-004.md](./r06-nrf-cross-api-004.md) | API 对照 | nrf-cross | 看门狗与复位安全：看门狗状态查询与复位原因 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：看门狗状态查询与复位原因（nRF52 ↔ nRF54L15 · R06-004） |
| [r06-nrf-cross-porting-001.md](./r06-nrf-cross-porting-001.md) | 移植/验证 | nrf-cross | 时钟树与定时源：双核时钟域与门控 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——双核时钟域与门控（R06-001） |
| [r06-nrf-cross-porting-002.md](./r06-nrf-cross-porting-002.md) | 移植/验证 | nrf-cross | 看门狗与复位安全：看门狗状态查询与复位原因 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——看门狗状态查询与复位原因（R06-002） |
| [r06-nrf-cross-porting-003.md](./r06-nrf-cross-porting-003.md) | 移植/验证 | nrf-cross | 调度与实时性：CPU 隔离与中断亲和 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——CPU 隔离与中断亲和（R06-003） |
| [r06-nrf52-pinout-001.md](./r06-nrf52-pinout-001.md) | 引脚映射 | nrf52 | RTOS 内核与并发：Zephyr ISR 安全 API 规则 | nRF52 引脚映射速查表：Zephyr ISR 安全 API 规则（nRF52840-DK · R06-001） |
| [r06-nrf52-pinout-002.md](./r06-nrf52-pinout-002.md) | 引脚映射 | nrf52 | 中断优先级与响应：Cortex-M NVIC 优先级与抢占 | nRF52 引脚映射速查表：Cortex-M NVIC 优先级与抢占（nRF52840 Dongle · R06-002） |
| [r06-nrf52-pinout-003.md](./r06-nrf52-pinout-003.md) | 引脚映射 | nrf52 | 时钟树与定时源：PLL 倍频与分频配置 | nRF52 引脚映射速查表：PLL 倍频与分频配置（nRF52832-DK · R06-003） |
| [r06-nrf52-pinout-004.md](./r06-nrf52-pinout-004.md) | 引脚映射 | nrf52 | 看门狗与复位安全：看门狗线程与喂狗策略 | nRF52 引脚映射速查表：看门狗线程与喂狗策略（nRF52833-DK · R06-004） |
| [r06-nrf52-pinout-005.md](./r06-nrf52-pinout-005.md) | 引脚映射 | nrf52 | 调度与实时性：最早截止优先 EDF | nRF52 引脚映射速查表：最早截止优先 EDF（Seeed XIAO nRF52840 · R06-005） |
| [r06-nrf52-pinout-006.md](./r06-nrf52-pinout-006.md) | 引脚映射 | nrf52 | RTOS 内核与并发：Zephyr k_sem 信号量 | nRF52 引脚映射速查表：Zephyr k_sem 信号量（Adafruit Feather nRF52840 · R06-006） |
| [r06-nrf52-pinout-007.md](./r06-nrf52-pinout-007.md) | 引脚映射 | nrf52 | 中断优先级与响应：向量表重定位与 Bootloader | nRF52 引脚映射速查表：向量表重定位与 Bootloader（nRF52840-DK · R06-007） |
| [r06-nrf52-pinout-008.md](./r06-nrf52-pinout-008.md) | 引脚映射 | nrf52 | 时钟树与定时源：LFCLK 失效检测与回退 | nRF52 引脚映射速查表：LFCLK 失效检测与回退（nRF52840 Dongle · R06-008） |
| [r06-nrf52-pinout-009.md](./r06-nrf52-pinout-009.md) | 引脚映射 | nrf52 | 看门狗与复位安全：看门狗与调试冻结 | nRF52 引脚映射速查表：看门狗与调试冻结（nRF52832-DK · R06-009） |
| [r06-nrf52-pinout-010.md](./r06-nrf52-pinout-010.md) | 引脚映射 | nrf52 | 调度与实时性：抖动测量与周期抖动 | nRF52 引脚映射速查表：抖动测量与周期抖动（nRF52833-DK · R06-010） |
| [r06-nrf52-pinout-011.md](./r06-nrf52-pinout-011.md) | 引脚映射 | nrf52 | RTOS 内核与并发：Zephyr k_fifo/k_lifo 与环形缓冲 | nRF52 引脚映射速查表：Zephyr k_fifo/k_lifo 与环形缓冲（Seeed XIAO nRF52840 · R06-011） |
| [r06-nrf52-pinout-012.md](./r06-nrf52-pinout-012.md) | 引脚映射 | nrf52 | 中断优先级与响应：ISR 最小化与延迟处理 | nRF52 引脚映射速查表：ISR 最小化与延迟处理（Adafruit Feather nRF52840 · R06-012） |
| [r06-nrf52-pinout-013.md](./r06-nrf52-pinout-013.md) | 引脚映射 | nrf52 | 时钟树与定时源：晶振频偏与负载电容 | nRF52 引脚映射速查表：晶振频偏与负载电容（nRF52840-DK · R06-013） |
| [r06-nrf52-pinout-014.md](./r06-nrf52-pinout-014.md) | 引脚映射 | nrf52 | 看门狗与复位安全：看门狗设备与喂狗 | nRF52 引脚映射速查表：看门狗设备与喂狗（nRF52840 Dongle · R06-014） |
| [r06-nrf52-pinout-015.md](./r06-nrf52-pinout-015.md) | 引脚映射 | nrf52 | 调度与实时性：Zephyr 协作/抢占线程优先级 | nRF52 引脚映射速查表：Zephyr 协作/抢占线程优先级（nRF52832-DK · R06-015） |
| [r06-nrf52-pinout-016.md](./r06-nrf52-pinout-016.md) | 引脚映射 | nrf52 | RTOS 内核与并发：单核任务优先级与抢占配置 | nRF52 引脚映射速查表：单核任务优先级与抢占配置（nRF52833-DK · R06-016） |
| [r06-nrf52-pinout-017.md](./r06-nrf52-pinout-017.md) | 引脚映射 | nrf52 | 中断优先级与响应：GIC 中断分发与亲和 | nRF52 引脚映射速查表：GIC 中断分发与亲和（Seeed XIAO nRF52840 · R06-017） |
| [r06-nrf52-pinout-018.md](./r06-nrf52-pinout-018.md) | 引脚映射 | nrf52 | 时钟树与定时源：System ON Idle 与功耗模式 | nRF52 引脚映射速查表：System ON Idle 与功耗模式（Adafruit Feather nRF52840 · R06-018） |
| [r06-nrf52-pinout-019.md](./r06-nrf52-pinout-019.md) | 引脚映射 | nrf52 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | nRF52 引脚映射速查表：8051 WDT_CONTR 喂狗（nRF52840-DK · R06-019） |
| [r06-nrf52-pinout-020.md](./r06-nrf52-pinout-020.md) | 引脚映射 | nrf52 | 调度与实时性：中断优先级与负载分配 | nRF52 引脚映射速查表：中断优先级与负载分配（nRF52840 Dongle · R06-020） |
| [r06-nrf52-pinout-021.md](./r06-nrf52-pinout-021.md) | 引脚映射 | nrf52 | RTOS 内核与并发：Zephyr 启动流程与内核初始化 | nRF52 引脚映射速查表：Zephyr 启动流程与内核初始化（nRF52832-DK · R06-021） |
| [r06-nrf52-pinout-022.md](./r06-nrf52-pinout-022.md) | 引脚映射 | nrf52 | 中断优先级与响应：串口接收中断与环形缓冲 | nRF52 引脚映射速查表：串口接收中断与环形缓冲（nRF52833-DK · R06-022） |
| [r06-nrf52-pinout-023.md](./r06-nrf52-pinout-023.md) | 引脚映射 | nrf52 | 时钟树与定时源：内部 RC 时钟校准 | nRF52 引脚映射速查表：内部 RC 时钟校准（Seeed XIAO nRF52840 · R06-023） |
| [r06-nrf52-pinout-024.md](./r06-nrf52-pinout-024.md) | 引脚映射 | nrf52 | 看门狗与复位安全：看门狗复位后的状态恢复 | nRF52 引脚映射速查表：看门狗复位后的状态恢复（Adafruit Feather nRF52840 · R06-024） |
| [r06-nrf52-pinout-025.md](./r06-nrf52-pinout-025.md) | 引脚映射 | nrf52 | 调度与实时性：调度追踪与运行统计 | nRF52 引脚映射速查表：调度追踪与运行统计（nRF52840-DK · R06-025） |
| [r06-nrf52-pinout-026.md](./r06-nrf52-pinout-026.md) | 引脚映射 | nrf52 | RTOS 内核与并发：Zephyr 线程创建与优先级 | nRF52 引脚映射速查表：Zephyr 线程创建与优先级（nRF52840 Dongle · R06-026） |
| [r06-nrf52-pinout-027.md](./r06-nrf52-pinout-027.md) | 引脚映射 | nrf52 | 中断优先级与响应：抢占优先级与子优先级 | nRF52 引脚映射速查表：抢占优先级与子优先级（nRF52832-DK · R06-027） |
| [r06-nrf52-periph-001.md](./r06-nrf52-periph-001.md) | 外设/寄存器 | nrf52 | 看门狗与复位安全：看门狗控制/重载寄存器 | nRF52 外设/寄存器速查表：看门狗控制/重载寄存器（nRF52840 Dongle · R06-001） |
| [r06-nrf52-periph-002.md](./r06-nrf52-periph-002.md) | 外设/寄存器 | nrf52 | 调度与实时性：栈水位与任务栈规划 | nRF52 外设/寄存器速查表：栈水位与任务栈规划（nRF52832-DK · R06-002） |
| [r06-nrf52-periph-003.md](./r06-nrf52-periph-003.md) | 外设/寄存器 | nrf52 | RTOS 内核与并发：Zephyr wdt 驱动与线程监控 | nRF52 外设/寄存器速查表：Zephyr wdt 驱动与线程监控（nRF52833-DK · R06-003） |
| [r06-nrf52-periph-004.md](./r06-nrf52-periph-004.md) | 外设/寄存器 | nrf52 | 中断优先级与响应：按键中断与任务通知 | nRF52 外设/寄存器速查表：按键中断与任务通知（Seeed XIAO nRF52840 · R06-004） |
| [r06-nrf52-periph-005.md](./r06-nrf52-periph-005.md) | 外设/寄存器 | nrf52 | 时钟树与定时源：时钟故障与复位标志 | nRF52 外设/寄存器速查表：时钟故障与复位标志（Adafruit Feather nRF52840 · R06-005） |
| [r06-nrf52-periph-006.md](./r06-nrf52-periph-006.md) | 外设/寄存器 | nrf52 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | nRF52 外设/寄存器速查表：独立看门狗 IWDG 超时计算（nRF52840-DK · R06-006） |
| [r06-nrf52-periph-007.md](./r06-nrf52-periph-007.md) | 外设/寄存器 | nrf52 | 调度与实时性：优先级调度与就绪队列 | nRF52 外设/寄存器速查表：优先级调度与就绪队列（nRF52840 Dongle · R06-007） |
| [r06-nrf52-periph-008.md](./r06-nrf52-periph-008.md) | 外设/寄存器 | nrf52 | RTOS 内核与并发：Zephyr 线程栈与栈水位检查 | nRF52 外设/寄存器速查表：Zephyr 线程栈与栈水位检查（nRF52832-DK · R06-008） |
| [r06-nrf52-periph-009.md](./r06-nrf52-periph-009.md) | 外设/寄存器 | nrf52 | 中断优先级与响应：中断嵌套与 BASEPRI 屏蔽 | nRF52 外设/寄存器速查表：中断嵌套与 BASEPRI 屏蔽（nRF52833-DK · R06-009） |
| [r06-nrf52-periph-010.md](./r06-nrf52-periph-010.md) | 外设/寄存器 | nrf52 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | nRF52 外设/寄存器速查表：RTC 时钟源 LSE 与 LSI 校准（Seeed XIAO nRF52840 · R06-010） |
| [r06-nrf52-periph-011.md](./r06-nrf52-periph-011.md) | 外设/寄存器 | nrf52 | 看门狗与复位安全：看门狗复位标志与原因 | nRF52 外设/寄存器速查表：看门狗复位标志与原因（Adafruit Feather nRF52840 · R06-011） |
| [r06-nrf52-periph-012.md](./r06-nrf52-periph-012.md) | 外设/寄存器 | nrf52 | 调度与实时性：CPU 负载与空闲任务统计 | nRF52 外设/寄存器速查表：CPU 负载与空闲任务统计（nRF52840-DK · R06-012） |
| [r06-nrf52-periph-013.md](./r06-nrf52-periph-013.md) | 外设/寄存器 | nrf52 | RTOS 内核与并发：Zephyr k_event 与多线程同步 | nRF52 外设/寄存器速查表：Zephyr k_event 与多线程同步（nRF52840 Dongle · R06-013） |
| [r06-nrf52-periph-014.md](./r06-nrf52-periph-014.md) | 外设/寄存器 | nrf52 | 中断优先级与响应：定时器更新与比较中断 | nRF52 外设/寄存器速查表：定时器更新与比较中断（nRF52832-DK · R06-014） |
| [r06-nrf52-periph-015.md](./r06-nrf52-periph-015.md) | 外设/寄存器 | nrf52 | 时钟树与定时源：看门狗 LFCLK 偏差 | nRF52 外设/寄存器速查表：看门狗 LFCLK 偏差（nRF52833-DK · R06-015） |
| [r06-nrf52-periph-016.md](./r06-nrf52-periph-016.md) | 外设/寄存器 | nrf52 | 看门狗与复位安全：看门狗超时与 LSI 公差 | nRF52 外设/寄存器速查表：看门狗超时与 LSI 公差（Seeed XIAO nRF52840 · R06-016） |
| [r06-nrf52-periph-017.md](./r06-nrf52-periph-017.md) | 外设/寄存器 | nrf52 | 调度与实时性：看门狗与调度健康监控 | nRF52 外设/寄存器速查表：看门狗与调度健康监控（Adafruit Feather nRF52840 · R06-017） |
| [r06-nrf52-periph-018.md](./r06-nrf52-periph-018.md) | 外设/寄存器 | nrf52 | RTOS 内核与并发：Zephyr tickless 与 System ON Idle | nRF52 外设/寄存器速查表：Zephyr tickless 与 System ON Idle（nRF52840-DK · R06-018） |
| [r06-nrf52-periph-019.md](./r06-nrf52-periph-019.md) | 外设/寄存器 | nrf52 | 中断优先级与响应：GPIOTE/PPI 中断与事件划分 | nRF52 外设/寄存器速查表：GPIOTE/PPI 中断与事件划分（nRF52840 Dongle · R06-019） |
| [r06-nrf52-periph-020.md](./r06-nrf52-periph-020.md) | 外设/寄存器 | nrf52 | 时钟树与定时源：时钟门控与外设使能 | nRF52 外设/寄存器速查表：时钟门控与外设使能（nRF52832-DK · R06-020） |
| [r06-nrf52-periph-021.md](./r06-nrf52-periph-021.md) | 外设/寄存器 | nrf52 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | nRF52 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（nRF52833-DK · R06-021） |
| [r06-nrf52-periph-022.md](./r06-nrf52-periph-022.md) | 外设/寄存器 | nrf52 | 调度与实时性：线程优先级与实验方法 | nRF52 外设/寄存器速查表：线程优先级与实验方法（Seeed XIAO nRF52840 · R06-022） |
| [r06-nrf52-periph-023.md](./r06-nrf52-periph-023.md) | 外设/寄存器 | nrf52 | RTOS 内核与并发：Zephyr 设备模型与静态资源定义 | nRF52 外设/寄存器速查表：Zephyr 设备模型与静态资源定义（Adafruit Feather nRF52840 · R06-023） |
| [r06-nrf52-periph-024.md](./r06-nrf52-periph-024.md) | 外设/寄存器 | nrf52 | 中断优先级与响应：共享中断与中断风暴 | nRF52 外设/寄存器速查表：共享中断与中断风暴（nRF52840-DK · R06-024） |
| [r06-nrf52-periph-025.md](./r06-nrf52-periph-025.md) | 外设/寄存器 | nrf52 | 时钟树与定时源：时钟树初始化顺序与回读 | nRF52 外设/寄存器速查表：时钟树初始化顺序与回读（nRF52840 Dongle · R06-025） |
| [r06-nrf52-periph-026.md](./r06-nrf52-periph-026.md) | 外设/寄存器 | nrf52 | 看门狗与复位安全：看门狗启动与关闭顺序 | nRF52 外设/寄存器速查表：看门狗启动与关闭顺序（nRF52832-DK · R06-026） |
| [r06-nrf52-wiring-001.md](./r06-nrf52-wiring-001.md) | 模块接线 | nrf52 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | nRF52 模块接线速查表：AVR WDT 超时与睡眠唤醒（nRF52832-DK · R06-001） |
| [r06-nrf52-wiring-002.md](./r06-nrf52-wiring-002.md) | 模块接线 | nrf52 | 调度与实时性：线程优先级与实验方法 | nRF52 模块接线速查表：线程优先级与实验方法（nRF52833-DK · R06-002） |
| [r06-nrf52-wiring-003.md](./r06-nrf52-wiring-003.md) | 模块接线 | nrf52 | RTOS 内核与并发：Zephyr 设备模型与静态资源定义 | nRF52 模块接线速查表：Zephyr 设备模型与静态资源定义（Seeed XIAO nRF52840 · R06-003） |
| [r06-nrf52-wiring-004.md](./r06-nrf52-wiring-004.md) | 模块接线 | nrf52 | 中断优先级与响应：共享中断与中断风暴 | nRF52 模块接线速查表：共享中断与中断风暴（Adafruit Feather nRF52840 · R06-004） |
| [r06-nrf52-wiring-005.md](./r06-nrf52-wiring-005.md) | 模块接线 | nrf52 | 时钟树与定时源：时钟树初始化顺序与回读 | nRF52 模块接线速查表：时钟树初始化顺序与回读（nRF52840-DK · R06-005） |
| [r06-nrf52-wiring-006.md](./r06-nrf52-wiring-006.md) | 模块接线 | nrf52 | 看门狗与复位安全：看门狗启动与关闭顺序 | nRF52 模块接线速查表：看门狗启动与关闭顺序（nRF52840 Dongle · R06-006） |
| [r06-nrf52-wiring-007.md](./r06-nrf52-wiring-007.md) | 模块接线 | nrf52 | 调度与实时性：死锁与锁顺序 | nRF52 模块接线速查表：死锁与锁顺序（nRF52832-DK · R06-007） |
| [r06-nrf52-wiring-008.md](./r06-nrf52-wiring-008.md) | 模块接线 | nrf52 | RTOS 内核与并发：Zephyr thread analyzer 与 tracing | nRF52 模块接线速查表：Zephyr thread analyzer 与 tracing（nRF52833-DK · R06-008） |
| [r06-nrf52-wiring-009.md](./r06-nrf52-wiring-009.md) | 模块接线 | nrf52 | 中断优先级与响应：中断向量命名与启动文件 | nRF52 模块接线速查表：中断向量命名与启动文件（Seeed XIAO nRF52840 · R06-009） |
| [r06-nrf52-wiring-010.md](./r06-nrf52-wiring-010.md) | 模块接线 | nrf52 | 时钟树与定时源：HFCLK 晶振与内部 RC 切换 | nRF52 模块接线速查表：HFCLK 晶振与内部 RC 切换（Adafruit Feather nRF52840 · R06-010） |
| [r06-nrf52-wiring-011.md](./r06-nrf52-wiring-011.md) | 模块接线 | nrf52 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | nRF52 模块接线速查表：窗口看门狗 WWDG 窗口（nRF52840-DK · R06-011） |
| [r06-nrf52-wiring-012.md](./r06-nrf52-wiring-012.md) | 模块接线 | nrf52 | 调度与实时性：速率单调调度 RMS | nRF52 模块接线速查表：速率单调调度 RMS（nRF52840 Dongle · R06-012） |
| [r06-nrf52-wiring-013.md](./r06-nrf52-wiring-013.md) | 模块接线 | nrf52 | RTOS 内核与并发：Zephyr k_msgq 与 k_sem 超时 | nRF52 模块接线速查表：Zephyr k_msgq 与 k_sem 超时（nRF52832-DK · R06-013） |
| [r06-nrf52-toolchain-001.md](./r06-nrf52-toolchain-001.md) | 工具链命令 | nrf52 | RTOS 内核与并发：Zephyr k_poll 与直接线程唤醒 | nRF52 工具链命令速查表：Zephyr k_poll 与直接线程唤醒（nRF52833-DK · R06-001） |
| [r06-nrf52-toolchain-002.md](./r06-nrf52-toolchain-002.md) | 工具链命令 | nrf52 | 中断优先级与响应：中断标志清除与重复进入 | nRF52 工具链命令速查表：中断标志清除与重复进入（Seeed XIAO nRF52840 · R06-002） |
| [r06-nrf52-toolchain-003.md](./r06-nrf52-toolchain-003.md) | 工具链命令 | nrf52 | 时钟树与定时源：定时器预分频与计数周期 | nRF52 工具链命令速查表：定时器预分频与计数周期（Adafruit Feather nRF52840 · R06-003） |
| [r06-nrf52-toolchain-004.md](./r06-nrf52-toolchain-004.md) | 工具链命令 | nrf52 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | nRF52 工具链命令速查表：看门狗在 Tickless 下的处理（nRF52840-DK · R06-004） |
| [r06-nrf52-toolchain-005.md](./r06-nrf52-toolchain-005.md) | 工具链命令 | nrf52 | 调度与实时性：单核负载与任务优先级规划 | nRF52 工具链命令速查表：单核负载与任务优先级规划（nRF52840 Dongle · R06-005） |
| [r06-nrf52-toolchain-006.md](./r06-nrf52-toolchain-006.md) | 工具链命令 | nrf52 | RTOS 内核与并发：Zephyr k_heap/k_malloc 内存配置 | nRF52 工具链命令速查表：Zephyr k_heap/k_malloc 内存配置（nRF52832-DK · R06-006） |
| [r06-nrf52-toolchain-007.md](./r06-nrf52-toolchain-007.md) | 工具链命令 | nrf52 | 中断优先级与响应：GPIOTE/PPI 事件与 NVIC 分发 | nRF52 工具链命令速查表：GPIOTE/PPI 事件与 NVIC 分发（nRF52833-DK · R06-007） |
| [r06-nrf52-toolchain-008.md](./r06-nrf52-toolchain-008.md) | 工具链命令 | nrf52 | 时钟树与定时源：k_cycle_get 与硬件时基对照 | nRF52 工具链命令速查表：k_cycle_get 与硬件时基对照（Seeed XIAO nRF52840 · R06-008） |
| [r06-nrf52-toolchain-009.md](./r06-nrf52-toolchain-009.md) | 工具链命令 | nrf52 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | nRF52 工具链命令速查表：MSP430 WDT_A 间隔模式（Adafruit Feather nRF52840 · R06-009） |
| [r06-nrf52-toolchain-010.md](./r06-nrf52-toolchain-010.md) | 工具链命令 | nrf52 | 调度与实时性：Zephyr 调度延迟与抖动测量 | nRF52 工具链命令速查表：Zephyr 调度延迟与抖动测量（nRF52840-DK · R06-010） |
| [r06-nrf52-toolchain-011.md](./r06-nrf52-toolchain-011.md) | 工具链命令 | nrf52 | RTOS 内核与并发：Zephyr IPC 与跨核通信 | nRF52 工具链命令速查表：Zephyr IPC 与跨核通信（nRF52840 Dongle · R06-011） |
| [r06-nrf52-toolchain-012.md](./r06-nrf52-toolchain-012.md) | 工具链命令 | nrf52 | 中断优先级与响应：HardFault 与故障异常定位 | nRF52 工具链命令速查表：HardFault 与故障异常定位（nRF52832-DK · R06-012） |
| [r06-nrf52-toolchain-013.md](./r06-nrf52-toolchain-013.md) | 工具链命令 | nrf52 | 时钟树与定时源：外部 32.768 kHz 晶振 | nRF52 工具链命令速查表：外部 32.768 kHz 晶振（nRF52833-DK · R06-013） |
| [r06-nrf52-toolchain-014.md](./r06-nrf52-toolchain-014.md) | 工具链命令 | nrf52 | 看门狗与复位安全：看门狗与 Bootloader 交接 | nRF52 工具链命令速查表：看门狗与 Bootloader 交接（Seeed XIAO nRF52840 · R06-014） |
| [r06-nrf52-toolchain-015.md](./r06-nrf52-toolchain-015.md) | 工具链命令 | nrf52 | 调度与实时性：优先级天花板协议 | nRF52 工具链命令速查表：优先级天花板协议（Adafruit Feather nRF52840 · R06-015） |
| [r06-nrf52-toolchain-016.md](./r06-nrf52-toolchain-016.md) | 工具链命令 | nrf52 | RTOS 内核与并发：Zephyr ISR 安全 API 规则 | nRF52 工具链命令速查表：Zephyr ISR 安全 API 规则（nRF52840-DK · R06-016） |
| [r06-nrf52-toolchain-017.md](./r06-nrf52-toolchain-017.md) | 工具链命令 | nrf52 | 中断优先级与响应：Cortex-M NVIC 优先级与抢占 | nRF52 工具链命令速查表：Cortex-M NVIC 优先级与抢占（nRF52840 Dongle · R06-017） |
| [r06-nrf52-toolchain-018.md](./r06-nrf52-toolchain-018.md) | 工具链命令 | nrf52 | 时钟树与定时源：PLL 倍频与分频配置 | nRF52 工具链命令速查表：PLL 倍频与分频配置（nRF52832-DK · R06-018） |
| [r06-nrf52-toolchain-019.md](./r06-nrf52-toolchain-019.md) | 工具链命令 | nrf52 | 看门狗与复位安全：看门狗线程与喂狗策略 | nRF52 工具链命令速查表：看门狗线程与喂狗策略（nRF52833-DK · R06-019） |
| [r06-nrf52-toolchain-020.md](./r06-nrf52-toolchain-020.md) | 工具链命令 | nrf52 | 调度与实时性：最早截止优先 EDF | nRF52 工具链命令速查表：最早截止优先 EDF（Seeed XIAO nRF52840 · R06-020） |
| [r06-nrf52-toolchain-021.md](./r06-nrf52-toolchain-021.md) | 工具链命令 | nrf52 | RTOS 内核与并发：Zephyr k_sem 信号量 | nRF52 工具链命令速查表：Zephyr k_sem 信号量（Adafruit Feather nRF52840 · R06-021） |
| [r06-nrf52-error-001.md](./r06-nrf52-error-001.md) | 错误码 | nrf52 | 时钟树与定时源：时钟故障与复位标志 | nRF52 错误码速查表：时钟故障与复位标志（Seeed XIAO nRF52840 · R06-001） |
| [r06-nrf52-error-002.md](./r06-nrf52-error-002.md) | 错误码 | nrf52 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | nRF52 错误码速查表：独立看门狗 IWDG 超时计算（Adafruit Feather nRF52840 · R06-002） |
| [r06-nrf52-error-003.md](./r06-nrf52-error-003.md) | 错误码 | nrf52 | 调度与实时性：优先级调度与就绪队列 | nRF52 错误码速查表：优先级调度与就绪队列（nRF52840-DK · R06-003） |
| [r06-nrf52-error-004.md](./r06-nrf52-error-004.md) | 错误码 | nrf52 | RTOS 内核与并发：Zephyr 线程栈与栈水位检查 | nRF52 错误码速查表：Zephyr 线程栈与栈水位检查（nRF52840 Dongle · R06-004） |
| [r06-nrf52-error-005.md](./r06-nrf52-error-005.md) | 错误码 | nrf52 | 中断优先级与响应：中断嵌套与 BASEPRI 屏蔽 | nRF52 错误码速查表：中断嵌套与 BASEPRI 屏蔽（nRF52832-DK · R06-005） |
| [r06-nrf52-error-006.md](./r06-nrf52-error-006.md) | 错误码 | nrf52 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | nRF52 错误码速查表：RTC 时钟源 LSE 与 LSI 校准（nRF52833-DK · R06-006） |
| [r06-nrf52-error-007.md](./r06-nrf52-error-007.md) | 错误码 | nrf52 | 看门狗与复位安全：看门狗复位标志与原因 | nRF52 错误码速查表：看门狗复位标志与原因（Seeed XIAO nRF52840 · R06-007） |
| [r06-nrf52-error-008.md](./r06-nrf52-error-008.md) | 错误码 | nrf52 | 调度与实时性：CPU 负载与空闲任务统计 | nRF52 错误码速查表：CPU 负载与空闲任务统计（Adafruit Feather nRF52840 · R06-008） |
| [r06-nrf52-error-009.md](./r06-nrf52-error-009.md) | 错误码 | nrf52 | RTOS 内核与并发：Zephyr k_event 与多线程同步 | nRF52 错误码速查表：Zephyr k_event 与多线程同步（nRF52840-DK · R06-009） |
| [r06-nrf52-error-010.md](./r06-nrf52-error-010.md) | 错误码 | nrf52 | 中断优先级与响应：定时器更新与比较中断 | nRF52 错误码速查表：定时器更新与比较中断（nRF52840 Dongle · R06-010） |
| [r06-nrf52-error-011.md](./r06-nrf52-error-011.md) | 错误码 | nrf52 | 时钟树与定时源：看门狗 LFCLK 偏差 | nRF52 错误码速查表：看门狗 LFCLK 偏差（nRF52832-DK · R06-011） |
| [r06-nrf52-error-012.md](./r06-nrf52-error-012.md) | 错误码 | nrf52 | 看门狗与复位安全：看门狗超时与 LSI 公差 | nRF52 错误码速查表：看门狗超时与 LSI 公差（nRF52833-DK · R06-012） |
| [r06-nrf52-error-013.md](./r06-nrf52-error-013.md) | 错误码 | nrf52 | 调度与实时性：看门狗与调度健康监控 | nRF52 错误码速查表：看门狗与调度健康监控（Seeed XIAO nRF52840 · R06-013） |
| [r06-nrf52-error-014.md](./r06-nrf52-error-014.md) | 错误码 | nrf52 | RTOS 内核与并发：Zephyr tickless 与 System ON Idle | nRF52 错误码速查表：Zephyr tickless 与 System ON Idle（Adafruit Feather nRF52840 · R06-014） |
| [r06-nrf52-error-015.md](./r06-nrf52-error-015.md) | 错误码 | nrf52 | 中断优先级与响应：GPIOTE/PPI 中断与事件划分 | nRF52 错误码速查表：GPIOTE/PPI 中断与事件划分（nRF52840-DK · R06-015） |
| [r06-nrf52-api-001.md](./r06-nrf52-api-001.md) | API 对照 | nrf52 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | nRF52 API 对照速查表：独立看门狗 IWDG 超时计算（Adafruit Feather nRF52840 · R06-001） |
| [r06-nrf52-api-002.md](./r06-nrf52-api-002.md) | API 对照 | nrf52 | 调度与实时性：优先级调度与就绪队列 | nRF52 API 对照速查表：优先级调度与就绪队列（nRF52840-DK · R06-002） |
| [r06-nrf52-api-003.md](./r06-nrf52-api-003.md) | API 对照 | nrf52 | RTOS 内核与并发：Zephyr 线程栈与栈水位检查 | nRF52 API 对照速查表：Zephyr 线程栈与栈水位检查（nRF52840 Dongle · R06-003） |
| [r06-nrf52-api-004.md](./r06-nrf52-api-004.md) | API 对照 | nrf52 | 中断优先级与响应：中断嵌套与 BASEPRI 屏蔽 | nRF52 API 对照速查表：中断嵌套与 BASEPRI 屏蔽（nRF52832-DK · R06-004） |
| [r06-nrf52-api-005.md](./r06-nrf52-api-005.md) | API 对照 | nrf52 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | nRF52 API 对照速查表：RTC 时钟源 LSE 与 LSI 校准（nRF52833-DK · R06-005） |
| [r06-nrf52-api-006.md](./r06-nrf52-api-006.md) | API 对照 | nrf52 | 看门狗与复位安全：看门狗复位标志与原因 | nRF52 API 对照速查表：看门狗复位标志与原因（Seeed XIAO nRF52840 · R06-006） |
| [r06-nrf52-api-007.md](./r06-nrf52-api-007.md) | API 对照 | nrf52 | 调度与实时性：CPU 负载与空闲任务统计 | nRF52 API 对照速查表：CPU 负载与空闲任务统计（Adafruit Feather nRF52840 · R06-007） |
| [r06-nrf52-api-008.md](./r06-nrf52-api-008.md) | API 对照 | nrf52 | RTOS 内核与并发：Zephyr k_event 与多线程同步 | nRF52 API 对照速查表：Zephyr k_event 与多线程同步（nRF52840-DK · R06-008） |
| [r06-nrf52-api-009.md](./r06-nrf52-api-009.md) | API 对照 | nrf52 | 中断优先级与响应：定时器更新与比较中断 | nRF52 API 对照速查表：定时器更新与比较中断（nRF52840 Dongle · R06-009） |
| [r06-nrf52-api-010.md](./r06-nrf52-api-010.md) | API 对照 | nrf52 | 时钟树与定时源：看门狗 LFCLK 偏差 | nRF52 API 对照速查表：看门狗 LFCLK 偏差（nRF52832-DK · R06-010） |
| [r06-nrf52-api-011.md](./r06-nrf52-api-011.md) | API 对照 | nrf52 | 看门狗与复位安全：看门狗超时与 LSI 公差 | nRF52 API 对照速查表：看门狗超时与 LSI 公差（nRF52833-DK · R06-011） |
| [r06-nrf52-api-012.md](./r06-nrf52-api-012.md) | API 对照 | nrf52 | 调度与实时性：看门狗与调度健康监控 | nRF52 API 对照速查表：看门狗与调度健康监控（Seeed XIAO nRF52840 · R06-012） |
| [r06-nrf52-api-013.md](./r06-nrf52-api-013.md) | API 对照 | nrf52 | RTOS 内核与并发：Zephyr tickless 与 System ON Idle | nRF52 API 对照速查表：Zephyr tickless 与 System ON Idle（Adafruit Feather nRF52840 · R06-013） |
| [r06-nrf52-api-014.md](./r06-nrf52-api-014.md) | API 对照 | nrf52 | 中断优先级与响应：GPIOTE/PPI 中断与事件划分 | nRF52 API 对照速查表：GPIOTE/PPI 中断与事件划分（nRF52840-DK · R06-014） |
| [r06-nrf52-api-015.md](./r06-nrf52-api-015.md) | API 对照 | nrf52 | 时钟树与定时源：时钟门控与外设使能 | nRF52 API 对照速查表：时钟门控与外设使能（nRF52840 Dongle · R06-015） |
| [r06-nrf52-porting-001.md](./r06-nrf52-porting-001.md) | 移植/验证 | nrf52 | 时钟树与定时源：k_cycle_get 与硬件时基对照 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——k_cycle_get 与硬件时基对照（STM32F4 → nRF52 · R06-001） |
| [r06-nrf52-porting-002.md](./r06-nrf52-porting-002.md) | 移植/验证 | nrf52 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——MSP430 WDT_A 间隔模式（nRF5340 → nRF52 · R06-002） |
| [r06-nrf52-porting-003.md](./r06-nrf52-porting-003.md) | 移植/验证 | nrf52 | 调度与实时性：Zephyr 调度延迟与抖动测量 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——Zephyr 调度延迟与抖动测量（ESP32-S3 → nRF52 · R06-003） |
| [r06-nrf52-porting-004.md](./r06-nrf52-porting-004.md) | 移植/验证 | nrf52 | RTOS 内核与并发：Zephyr IPC 与跨核通信 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——Zephyr IPC 与跨核通信（STM32F4 → nRF52 · R06-004） |
| [r06-nrf52-porting-005.md](./r06-nrf52-porting-005.md) | 移植/验证 | nrf52 | 中断优先级与响应：HardFault 与故障异常定位 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——HardFault 与故障异常定位（nRF54L15 → nRF52 · R06-005） |
| [r06-nrf52-porting-006.md](./r06-nrf52-porting-006.md) | 移植/验证 | nrf52 | 时钟树与定时源：外部 32.768 kHz 晶振 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外部 32.768 kHz 晶振（ESP32-S3 → nRF52 · R06-006） |
| [r06-nrf52-porting-007.md](./r06-nrf52-porting-007.md) | 移植/验证 | nrf52 | 看门狗与复位安全：看门狗与 Bootloader 交接 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——看门狗与 Bootloader 交接（ESP32-S3 → nRF52 · R06-007） |
| [r06-nrf52-porting-008.md](./r06-nrf52-porting-008.md) | 移植/验证 | nrf52 | 调度与实时性：优先级天花板协议 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——优先级天花板协议（nRF5340 → nRF52 · R06-008） |
| [r06-nrf52-porting-009.md](./r06-nrf52-porting-009.md) | 移植/验证 | nrf52 | RTOS 内核与并发：Zephyr ISR 安全 API 规则 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——Zephyr ISR 安全 API 规则（STM32F4 → nRF52 · R06-009） |
| [r06-nrf52-porting-010.md](./r06-nrf52-porting-010.md) | 移植/验证 | nrf52 | 中断优先级与响应：Cortex-M NVIC 优先级与抢占 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——Cortex-M NVIC 优先级与抢占（nRF54L15 → nRF52 · R06-010） |
| [r06-nrf52-porting-011.md](./r06-nrf52-porting-011.md) | 移植/验证 | nrf52 | 时钟树与定时源：PLL 倍频与分频配置 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——PLL 倍频与分频配置（STM32F4 → nRF52 · R06-011） |
| [r06-nrf52-porting-012.md](./r06-nrf52-porting-012.md) | 移植/验证 | nrf52 | 看门狗与复位安全：看门狗线程与喂狗策略 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——看门狗线程与喂狗策略（STM32F4 → nRF52 · R06-012） |
| [r06-nrf52-porting-013.md](./r06-nrf52-porting-013.md) | 移植/验证 | nrf52 | 调度与实时性：最早截止优先 EDF | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——最早截止优先 EDF（nRF54L15 → nRF52 · R06-013） |
| [r06-nrf53-pinout-001.md](./r06-nrf53-pinout-001.md) | 引脚映射 | nrf53 | 调度与实时性：调度追踪与运行统计 | nRF5340 引脚映射速查表：调度追踪与运行统计（nRF5340-DK · R06-001） |
| [r06-nrf53-pinout-002.md](./r06-nrf53-pinout-002.md) | 引脚映射 | nrf53 | RTOS 内核与并发：Zephyr 线程创建与优先级 | nRF5340 引脚映射速查表：Zephyr 线程创建与优先级（nRF5340 Audio DK · R06-002） |
| [r06-nrf53-pinout-003.md](./r06-nrf53-pinout-003.md) | 引脚映射 | nrf53 | 中断优先级与响应：抢占优先级与子优先级 | nRF5340 引脚映射速查表：抢占优先级与子优先级（nRF5340 Dongle · R06-003） |
| [r06-nrf53-pinout-004.md](./r06-nrf53-pinout-004.md) | 引脚映射 | nrf53 | 时钟树与定时源：HFCLK/LFCLK 与 TIMER 分频换算 | nRF5340 引脚映射速查表：HFCLK/LFCLK 与 TIMER 分频换算（Nordic Thingy:53 · R06-004） |
| [r06-nrf53-pinout-005.md](./r06-nrf53-pinout-005.md) | 引脚映射 | nrf53 | 看门狗与复位安全：中断看门狗 IWDT | nRF5340 引脚映射速查表：中断看门狗 IWDT（nRF5340 SoC（QKAA） · R06-005） |
| [r06-nrf53-pinout-006.md](./r06-nrf53-pinout-006.md) | 引脚映射 | nrf53 | 调度与实时性：优先级反转与继承 | nRF5340 引脚映射速查表：优先级反转与继承（nRF5340-DK · R06-006） |
| [r06-nrf53-pinout-007.md](./r06-nrf53-pinout-007.md) | 引脚映射 | nrf53 | RTOS 内核与并发：Zephyr k_mutex 与优先级继承 | nRF5340 引脚映射速查表：Zephyr k_mutex 与优先级继承（nRF5340 Audio DK · R06-007） |
| [r06-nrf53-pinout-008.md](./r06-nrf53-pinout-008.md) | 引脚映射 | nrf53 | 中断优先级与响应：GPIOTE/GPIO 中断与事件映射 | nRF5340 引脚映射速查表：GPIOTE/GPIO 中断与事件映射（nRF5340 Dongle · R06-008） |
| [r06-nrf53-pinout-009.md](./r06-nrf53-pinout-009.md) | 引脚映射 | nrf53 | 时钟树与定时源：GPIOTE 时钟/事件输出与测量 | nRF5340 引脚映射速查表：GPIOTE 时钟/事件输出与测量（Nordic Thingy:53 · R06-009） |
| [r06-nrf53-pinout-010.md](./r06-nrf53-pinout-010.md) | 引脚映射 | nrf53 | 看门狗与复位安全：低优先级任务喂狗风险 | nRF5340 引脚映射速查表：低优先级任务喂狗风险（nRF5340 SoC（QKAA） · R06-010） |
| [r06-nrf53-periph-001.md](./r06-nrf53-periph-001.md) | 外设/寄存器 | nrf53 | 时钟树与定时源：内部 RC 时钟校准 | nRF5340 外设/寄存器速查表：内部 RC 时钟校准（nRF5340 Audio DK · R06-001） |
| [r06-nrf53-periph-002.md](./r06-nrf53-periph-002.md) | 外设/寄存器 | nrf53 | 看门狗与复位安全：看门狗复位后的状态恢复 | nRF5340 外设/寄存器速查表：看门狗复位后的状态恢复（nRF5340 Dongle · R06-002） |
| [r06-nrf53-periph-003.md](./r06-nrf53-periph-003.md) | 外设/寄存器 | nrf53 | 调度与实时性：调度追踪与运行统计 | nRF5340 外设/寄存器速查表：调度追踪与运行统计（Nordic Thingy:53 · R06-003） |
| [r06-nrf53-periph-004.md](./r06-nrf53-periph-004.md) | 外设/寄存器 | nrf53 | RTOS 内核与并发：Zephyr 线程创建与优先级 | nRF5340 外设/寄存器速查表：Zephyr 线程创建与优先级（nRF5340 SoC（QKAA） · R06-004） |
| [r06-nrf53-periph-005.md](./r06-nrf53-periph-005.md) | 外设/寄存器 | nrf53 | 中断优先级与响应：抢占优先级与子优先级 | nRF5340 外设/寄存器速查表：抢占优先级与子优先级（nRF5340-DK · R06-005） |
| [r06-nrf53-periph-006.md](./r06-nrf53-periph-006.md) | 外设/寄存器 | nrf53 | 时钟树与定时源：HFCLK/LFCLK 与 TIMER 分频换算 | nRF5340 外设/寄存器速查表：HFCLK/LFCLK 与 TIMER 分频换算（nRF5340 Audio DK · R06-006） |
| [r06-nrf53-periph-007.md](./r06-nrf53-periph-007.md) | 外设/寄存器 | nrf53 | 看门狗与复位安全：中断看门狗 IWDT | nRF5340 外设/寄存器速查表：中断看门狗 IWDT（nRF5340 Dongle · R06-007） |
| [r06-nrf53-periph-008.md](./r06-nrf53-periph-008.md) | 外设/寄存器 | nrf53 | 调度与实时性：优先级反转与继承 | nRF5340 外设/寄存器速查表：优先级反转与继承（Nordic Thingy:53 · R06-008） |
| [r06-nrf53-periph-009.md](./r06-nrf53-periph-009.md) | 外设/寄存器 | nrf53 | RTOS 内核与并发：Zephyr k_mutex 与优先级继承 | nRF5340 外设/寄存器速查表：Zephyr k_mutex 与优先级继承（nRF5340 SoC（QKAA） · R06-009） |
| [r06-nrf53-periph-010.md](./r06-nrf53-periph-010.md) | 外设/寄存器 | nrf53 | 中断优先级与响应：GPIOTE/GPIO 中断与事件映射 | nRF5340 外设/寄存器速查表：GPIOTE/GPIO 中断与事件映射（nRF5340-DK · R06-010） |
| [r06-nrf53-wiring-001.md](./r06-nrf53-wiring-001.md) | 模块接线 | nrf53 | RTOS 内核与并发：Zephyr k_heap/k_malloc 内存配置 | nRF5340 模块接线速查表：Zephyr k_heap/k_malloc 内存配置（nRF5340 Dongle · R06-001） |
| [r06-nrf53-wiring-002.md](./r06-nrf53-wiring-002.md) | 模块接线 | nrf53 | 中断优先级与响应：GPIOTE/DPPIC 事件与 NVIC 分发 | nRF5340 模块接线速查表：GPIOTE/DPPIC 事件与 NVIC 分发（Nordic Thingy:53 · R06-002） |
| [r06-nrf53-wiring-003.md](./r06-nrf53-wiring-003.md) | 模块接线 | nrf53 | 时钟树与定时源：k_cycle_get 与硬件时基对照 | nRF5340 模块接线速查表：k_cycle_get 与硬件时基对照（nRF5340 SoC（QKAA） · R06-003） |
| [r06-nrf53-wiring-004.md](./r06-nrf53-wiring-004.md) | 模块接线 | nrf53 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | nRF5340 模块接线速查表：MSP430 WDT_A 间隔模式（nRF5340-DK · R06-004） |
| [r06-nrf53-wiring-005.md](./r06-nrf53-wiring-005.md) | 模块接线 | nrf53 | 调度与实时性：Zephyr 调度延迟与抖动测量 | nRF5340 模块接线速查表：Zephyr 调度延迟与抖动测量（nRF5340 Audio DK · R06-005） |
| [r06-nrf53-toolchain-001.md](./r06-nrf53-toolchain-001.md) | 工具链命令 | nrf53 | 调度与实时性：抢占式调度与时间片 | nRF5340 工具链命令速查表：抢占式调度与时间片（Nordic Thingy:53 · R06-001） |
| [r06-nrf53-toolchain-002.md](./r06-nrf53-toolchain-002.md) | 工具链命令 | nrf53 | RTOS 内核与并发：Zephyr K_THREAD_DEFINE 静态线程与栈预算 | nRF5340 工具链命令速查表：Zephyr K_THREAD_DEFINE 静态线程与栈预算（nRF5340 SoC（QKAA） · R06-002） |
| [r06-nrf53-toolchain-003.md](./r06-nrf53-toolchain-003.md) | 工具链命令 | nrf53 | 中断优先级与响应：中断延迟测量与抖动 | nRF5340 工具链命令速查表：中断延迟测量与抖动（nRF5340-DK · R06-003） |
| [r06-nrf53-toolchain-004.md](./r06-nrf53-toolchain-004.md) | 工具链命令 | nrf53 | 时钟树与定时源：Zephyr tick 时钟源与超时 | nRF5340 工具链命令速查表：Zephyr tick 时钟源与超时（nRF5340 Audio DK · R06-004） |
| [r06-nrf53-toolchain-005.md](./r06-nrf53-toolchain-005.md) | 工具链命令 | nrf53 | 看门狗与复位安全：RTC 看门狗与深睡 | nRF5340 工具链命令速查表：RTC 看门狗与深睡（nRF5340 Dongle · R06-005） |
| [r06-nrf53-toolchain-006.md](./r06-nrf53-toolchain-006.md) | 工具链命令 | nrf53 | 调度与实时性：上下文切换时间测量 | nRF5340 工具链命令速查表：上下文切换时间测量（Nordic Thingy:53 · R06-006） |
| [r06-nrf53-toolchain-007.md](./r06-nrf53-toolchain-007.md) | 工具链命令 | nrf53 | RTOS 内核与并发：Zephyr irq_lock 与互斥量 | nRF5340 工具链命令速查表：Zephyr irq_lock 与互斥量（nRF5340 SoC（QKAA） · R06-007） |
| [r06-nrf53-toolchain-008.md](./r06-nrf53-toolchain-008.md) | 工具链命令 | nrf53 | 中断优先级与响应：GPIO 中断去抖与清除 | nRF5340 工具链命令速查表：GPIO 中断去抖与清除（nRF5340-DK · R06-008） |
| [r06-nrf53-error-001.md](./r06-nrf53-error-001.md) | 错误码 | nrf53 | 看门狗与复位安全：运行时看门狗托管 | nRF5340 错误码速查表：运行时看门狗托管（nRF5340 SoC（QKAA） · R06-001） |
| [r06-nrf53-error-002.md](./r06-nrf53-error-002.md) | 错误码 | nrf53 | 调度与实时性：截止时间调度与可调度性分析 | nRF5340 错误码速查表：截止时间调度与可调度性分析（nRF5340-DK · R06-002） |
| [r06-nrf53-error-003.md](./r06-nrf53-error-003.md) | 错误码 | nrf53 | RTOS 内核与并发：Zephyr ISR 到 k_work 的延迟处理 | nRF5340 错误码速查表：Zephyr ISR 到 k_work 的延迟处理（nRF5340 Audio DK · R06-003） |
| [r06-nrf53-error-004.md](./r06-nrf53-error-004.md) | 错误码 | nrf53 | 中断优先级与响应：看门狗与唤醒中断 | nRF5340 错误码速查表：看门狗与唤醒中断（nRF5340 Dongle · R06-004） |
| [r06-nrf53-error-005.md](./r06-nrf53-error-005.md) | 错误码 | nrf53 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | nRF5340 错误码速查表：时钟精度与 RTOS tick 漂移（Nordic Thingy:53 · R06-005） |
| [r06-nrf53-error-006.md](./r06-nrf53-error-006.md) | 错误码 | nrf53 | 看门狗与复位安全：nRF WDT 重载与配置寄存器 | nRF5340 错误码速查表：nRF WDT 重载与配置寄存器（nRF5340 SoC（QKAA） · R06-006） |
| [r06-nrf53-api-001.md](./r06-nrf53-api-001.md) | API 对照 | nrf53 | 看门狗与复位安全：早期唤醒中断 EWI | nRF5340 API 对照速查表：早期唤醒中断 EWI（nRF5340-DK · R06-001） |
| [r06-nrf53-api-002.md](./r06-nrf53-api-002.md) | API 对照 | nrf53 | 调度与实时性：任务周期与截止时间 | nRF5340 API 对照速查表：任务周期与截止时间（nRF5340 Audio DK · R06-002） |
| [r06-nrf53-api-003.md](./r06-nrf53-api-003.md) | API 对照 | nrf53 | RTOS 内核与并发：Zephyr k_poll 与直接线程唤醒 | nRF5340 API 对照速查表：Zephyr k_poll 与直接线程唤醒（nRF5340 Dongle · R06-003） |
| [r06-nrf53-api-004.md](./r06-nrf53-api-004.md) | API 对照 | nrf53 | 中断优先级与响应：中断标志清除与重复进入 | nRF5340 API 对照速查表：中断标志清除与重复进入（Nordic Thingy:53 · R06-004） |
| [r06-nrf53-api-005.md](./r06-nrf53-api-005.md) | API 对照 | nrf53 | 时钟树与定时源：定时器预分频与计数周期 | nRF5340 API 对照速查表：定时器预分频与计数周期（nRF5340 SoC（QKAA） · R06-005） |
| [r06-nrf53-api-006.md](./r06-nrf53-api-006.md) | API 对照 | nrf53 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | nRF5340 API 对照速查表：看门狗在 Tickless 下的处理（nRF5340-DK · R06-006） |
| [r06-nrf53-porting-001.md](./r06-nrf53-porting-001.md) | 移植/验证 | nrf53 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——独立看门狗 IWDG 超时计算（STM32F4 → nRF5340 · R06-001） |
| [r06-nrf53-porting-002.md](./r06-nrf53-porting-002.md) | 移植/验证 | nrf53 | 调度与实时性：优先级调度与就绪队列 | nRF5340 移植/验证速查表：从 nRF54L15 迁到 nRF5340——优先级调度与就绪队列（nRF54L15 → nRF5340 · R06-002） |
| [r06-nrf53-porting-003.md](./r06-nrf53-porting-003.md) | 移植/验证 | nrf53 | RTOS 内核与并发：Zephyr 线程栈与栈水位检查 | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——Zephyr 线程栈与栈水位检查（nRF52 → nRF5340 · R06-003） |
| [r06-nrf53-porting-004.md](./r06-nrf53-porting-004.md) | 移植/验证 | nrf53 | 中断优先级与响应：中断嵌套与 BASEPRI 屏蔽 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——中断嵌套与 BASEPRI 屏蔽（ESP32-S3 → nRF5340 · R06-004） |
| [r06-nrf53-porting-005.md](./r06-nrf53-porting-005.md) | 移植/验证 | nrf53 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——RTC 时钟源 LSE 与 LSI 校准（STM32F4 → nRF5340 · R06-005） |
| [r06-nrf54-pinout-001.md](./r06-nrf54-pinout-001.md) | 引脚映射 | nrf54 | 中断优先级与响应：定时器更新与比较中断 | nRF54L15 引脚映射速查表：定时器更新与比较中断（nRF54L15 DK · R06-001） |
| [r06-nrf54-pinout-002.md](./r06-nrf54-pinout-002.md) | 引脚映射 | nrf54 | 时钟树与定时源：看门狗 LFCLK 偏差 | nRF54L15 引脚映射速查表：看门狗 LFCLK 偏差（nRF54L15（QFN/USB） · R06-002） |
| [r06-nrf54-pinout-003.md](./r06-nrf54-pinout-003.md) | 引脚映射 | nrf54 | 看门狗与复位安全：看门狗超时与 LSI 公差 | nRF54H20 引脚映射速查表：看门狗超时与 LSI 公差（nRF54H20 DK · R06-003） |
| [r06-nrf54-pinout-004.md](./r06-nrf54-pinout-004.md) | 引脚映射 | nrf54 | 调度与实时性：看门狗与调度健康监控 | nRF54L15 引脚映射速查表：看门狗与调度健康监控（nRF54L10 · R06-004） |
| [r06-nrf54-pinout-005.md](./r06-nrf54-pinout-005.md) | 引脚映射 | nrf54 | RTOS 内核与并发：Zephyr tickless 与 System ON Idle | nRF54L15 引脚映射速查表：Zephyr tickless 与 System ON Idle（Seeed XIAO nRF54L15 · R06-005） |
| [r06-nrf54-pinout-006.md](./r06-nrf54-pinout-006.md) | 引脚映射 | nrf54 | 中断优先级与响应：应用核/网络核中断划分 | nRF54L15 引脚映射速查表：应用核/网络核中断划分（nRF54L15 DK · R06-006） |
| [r06-nrf54-pinout-007.md](./r06-nrf54-pinout-007.md) | 引脚映射 | nrf54 | 时钟树与定时源：时钟门控与外设使能 | nRF54L15 引脚映射速查表：时钟门控与外设使能（nRF54L15（QFN/USB） · R06-007） |
| [r06-nrf54-pinout-008.md](./r06-nrf54-pinout-008.md) | 引脚映射 | nrf54 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | nRF54H20 引脚映射速查表：AVR WDT 超时与睡眠唤醒（nRF54H20 DK · R06-008） |
| [r06-nrf54-periph-001.md](./r06-nrf54-periph-001.md) | 外设/寄存器 | nrf54 | 中断优先级与响应：定时器更新与比较中断 | nRF54L15 外设/寄存器速查表：定时器更新与比较中断（nRF54L15（QFN/USB） · R06-001） |
| [r06-nrf54-periph-002.md](./r06-nrf54-periph-002.md) | 外设/寄存器 | nrf54 | 时钟树与定时源：看门狗 LFCLK 偏差 | nRF54H20 外设/寄存器速查表：看门狗 LFCLK 偏差（nRF54H20 DK · R06-002） |
| [r06-nrf54-periph-003.md](./r06-nrf54-periph-003.md) | 外设/寄存器 | nrf54 | 看门狗与复位安全：看门狗超时与 LSI 公差 | nRF54L15 外设/寄存器速查表：看门狗超时与 LSI 公差（nRF54L10 · R06-003） |
| [r06-nrf54-periph-004.md](./r06-nrf54-periph-004.md) | 外设/寄存器 | nrf54 | 调度与实时性：看门狗与调度健康监控 | nRF54L15 外设/寄存器速查表：看门狗与调度健康监控（Seeed XIAO nRF54L15 · R06-004） |
| [r06-nrf54-periph-005.md](./r06-nrf54-periph-005.md) | 外设/寄存器 | nrf54 | RTOS 内核与并发：Zephyr tickless 与 System ON Idle | nRF54L15 外设/寄存器速查表：Zephyr tickless 与 System ON Idle（nRF54L15 DK · R06-005） |
| [r06-nrf54-periph-006.md](./r06-nrf54-periph-006.md) | 外设/寄存器 | nrf54 | 中断优先级与响应：应用核/网络核中断划分 | nRF54L15 外设/寄存器速查表：应用核/网络核中断划分（nRF54L15（QFN/USB） · R06-006） |
| [r06-nrf54-periph-007.md](./r06-nrf54-periph-007.md) | 外设/寄存器 | nrf54 | 时钟树与定时源：时钟门控与外设使能 | nRF54H20 外设/寄存器速查表：时钟门控与外设使能（nRF54H20 DK · R06-007） |
| [r06-nrf54-periph-008.md](./r06-nrf54-periph-008.md) | 外设/寄存器 | nrf54 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | nRF54L15 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（nRF54L10 · R06-008） |
| [r06-nrf54-wiring-001.md](./r06-nrf54-wiring-001.md) | 模块接线 | nrf54 | RTOS 内核与并发：Zephyr idle thread 与电源管理钩子 | nRF54H20 模块接线速查表：Zephyr idle thread 与电源管理钩子（nRF54H20 DK · R06-001） |
| [r06-nrf54-wiring-002.md](./r06-nrf54-wiring-002.md) | 模块接线 | nrf54 | 中断优先级与响应：软件中断与 PendSV/SVC | nRF54L15 模块接线速查表：软件中断与 PendSV/SVC（nRF54L10 · R06-002） |
| [r06-nrf54-wiring-003.md](./r06-nrf54-wiring-003.md) | 模块接线 | nrf54 | 时钟树与定时源：双核时钟域与门控 | nRF54L15 模块接线速查表：双核时钟域与门控（Seeed XIAO nRF54L15 · R06-003） |
| [r06-nrf54-wiring-004.md](./r06-nrf54-wiring-004.md) | 模块接线 | nrf54 | 看门狗与复位安全：看门狗状态查询与复位原因 | nRF54L15 模块接线速查表：看门狗状态查询与复位原因（nRF54L15 DK · R06-004） |
| [r06-nrf54-toolchain-001.md](./r06-nrf54-toolchain-001.md) | 工具链命令 | nrf54 | 时钟树与定时源：Zephyr tick 时钟源与超时 | nRF54L15 工具链命令速查表：Zephyr tick 时钟源与超时（nRF54L10 · R06-001） |
| [r06-nrf54-toolchain-002.md](./r06-nrf54-toolchain-002.md) | 工具链命令 | nrf54 | 看门狗与复位安全：RTC 看门狗与深睡 | nRF54L15 工具链命令速查表：RTC 看门狗与深睡（Seeed XIAO nRF54L15 · R06-002） |
| [r06-nrf54-toolchain-003.md](./r06-nrf54-toolchain-003.md) | 工具链命令 | nrf54 | 调度与实时性：上下文切换时间测量 | nRF54L15 工具链命令速查表：上下文切换时间测量（nRF54L15 DK · R06-003） |
| [r06-nrf54-toolchain-004.md](./r06-nrf54-toolchain-004.md) | 工具链命令 | nrf54 | RTOS 内核与并发：Zephyr irq_lock 与互斥量 | nRF54L15 工具链命令速查表：Zephyr irq_lock 与互斥量（nRF54L15（QFN/USB） · R06-004） |
| [r06-nrf54-toolchain-005.md](./r06-nrf54-toolchain-005.md) | 工具链命令 | nrf54 | 中断优先级与响应：GPIO 中断去抖与清除 | nRF54H20 工具链命令速查表：GPIO 中断去抖与清除（nRF54H20 DK · R06-005） |
| [r06-nrf54-toolchain-006.md](./r06-nrf54-toolchain-006.md) | 工具链命令 | nrf54 | 时钟树与定时源：RTC/GRTC 低功耗定时时钟 | nRF54L15 工具链命令速查表：RTC/GRTC 低功耗定时时钟（nRF54L10 · R06-006） |
| [r06-nrf54-error-001.md](./r06-nrf54-error-001.md) | 错误码 | nrf54 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | nRF54L15 错误码速查表：窗口看门狗 WWDG 窗口（Seeed XIAO nRF54L15 · R06-001） |
| [r06-nrf54-error-002.md](./r06-nrf54-error-002.md) | 错误码 | nrf54 | 调度与实时性：速率单调调度 RMS | nRF54L15 错误码速查表：速率单调调度 RMS（nRF54L15 DK · R06-002） |
| [r06-nrf54-error-003.md](./r06-nrf54-error-003.md) | 错误码 | nrf54 | RTOS 内核与并发：Zephyr k_msgq 与 k_sem 超时 | nRF54L15 错误码速查表：Zephyr k_msgq 与 k_sem 超时（nRF54L15（QFN/USB） · R06-003） |
| [r06-nrf54-error-004.md](./r06-nrf54-error-004.md) | 错误码 | nrf54 | 中断优先级与响应：PRIMASK 与临界区保护 | nRF54H20 错误码速查表：PRIMASK 与临界区保护（nRF54H20 DK · R06-004） |
| [r06-nrf54-error-005.md](./r06-nrf54-error-005.md) | 错误码 | nrf54 | 时钟树与定时源：HFCLK 频率档位与时钟源 | nRF54L15 错误码速查表：HFCLK 频率档位与时钟源（nRF54L10 · R06-005） |
| [r06-nrf54-api-001.md](./r06-nrf54-api-001.md) | API 对照 | nrf54 | 时钟树与定时源：PLL 倍频与分频配置 | nRF54L15 API 对照速查表：PLL 倍频与分频配置（nRF54L15 DK · R06-001） |
| [r06-nrf54-api-002.md](./r06-nrf54-api-002.md) | API 对照 | nrf54 | 看门狗与复位安全：看门狗线程与喂狗策略 | nRF54L15 API 对照速查表：看门狗线程与喂狗策略（nRF54L15（QFN/USB） · R06-002） |
| [r06-nrf54-api-003.md](./r06-nrf54-api-003.md) | API 对照 | nrf54 | 调度与实时性：最早截止优先 EDF | nRF54H20 API 对照速查表：最早截止优先 EDF（nRF54H20 DK · R06-003） |
| [r06-nrf54-api-004.md](./r06-nrf54-api-004.md) | API 对照 | nrf54 | RTOS 内核与并发：Zephyr k_sem 信号量 | nRF54L15 API 对照速查表：Zephyr k_sem 信号量（nRF54L10 · R06-004） |
| [r06-nrf54-api-005.md](./r06-nrf54-api-005.md) | API 对照 | nrf54 | 中断优先级与响应：向量表重定位与 Bootloader | nRF54L15 API 对照速查表：向量表重定位与 Bootloader（Seeed XIAO nRF54L15 · R06-005） |
| [r06-nrf54-porting-001.md](./r06-nrf54-porting-001.md) | 移植/验证 | nrf54 | 调度与实时性：Zephyr 协作/抢占线程优先级 | nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——Zephyr 协作/抢占线程优先级（nRF52 → nRF54L15 · R06-001） |
| [r06-nrf54-porting-002.md](./r06-nrf54-porting-002.md) | 移植/验证 | nrf54 | RTOS 内核与并发：Zephyr 多核/协处理器任务划分 | nRF54H20 移植/验证速查表：从 ESP32-S3 迁到 nRF54H20——Zephyr 多核/协处理器任务划分（ESP32-S3 → nRF54H20 · R06-002） |
| [r06-nrf54-porting-003.md](./r06-nrf54-porting-003.md) | 移植/验证 | nrf54 | 中断优先级与响应：GIC 中断分发与亲和 | nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——GIC 中断分发与亲和（nRF5340 → nRF54L15 · R06-003） |
| [r06-nrf54-porting-004.md](./r06-nrf54-porting-004.md) | 移植/验证 | nrf54 | 时钟树与定时源：System ON Idle 与功耗模式 | nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——System ON Idle 与功耗模式（nRF52 → nRF54L15 · R06-004） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 250 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 4 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 50 |
| EEPROM/NVS 配置存储（`eeprom`） | 51 |
| OTA/DFU/IAP 固件升级（`ota`） | 51 |
| 分区表与启动布局（`partition`） | 49 |
| 文件系统与掉电一致性（`filesystem`） | 49 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| nrf52 | 130 | 引脚映射 27、外设/寄存器 26、模块接线 13、工具链命令 21、错误码 15、API 对照 15、移植/验证 13 |
| nrf53 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |
| nrf54 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 4、工具链命令 6、错误码 5、API 对照 5、移植/验证 4 |
| nrf-cross | 30 | 引脚映射 5、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-nrf-cross-pinout-001.md](./r07-nrf-cross-pinout-001.md) | 引脚映射 | nrf-cross | Flash 读写与擦除：SPI NOR 读 JEDEC ID | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：SPI NOR 读 JEDEC ID（nRF52 ↔ nRF5340 · R07-001） |
| [r07-nrf-cross-pinout-002.md](./r07-nrf-cross-pinout-002.md) | 引脚映射 | nrf-cross | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 引脚映射速查表：外置 EEPROM 页写与写周期（nRF52 ↔ nRF54L15 · R07-002） |
| [r07-nrf-cross-pinout-003.md](./r07-nrf-cross-pinout-003.md) | 引脚映射 | nrf-cross | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 引脚映射速查表：A/B 双分区 OTA（nRF5340 ↔ nRF54L15 · R07-003） |
| [r07-nrf-cross-pinout-004.md](./r07-nrf-cross-pinout-004.md) | 引脚映射 | nrf-cross | 分区表与启动布局：MBR/Bootloader 偏移与页对齐 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：MBR/Bootloader 偏移与页对齐（nRF52 ↔ nRF5340 · R07-004） |
| [r07-nrf-cross-pinout-005.md](./r07-nrf-cross-pinout-005.md) | 引脚映射 | nrf-cross | 文件系统与掉电一致性：LittleFS 挂载与恢复 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 引脚映射速查表：LittleFS 挂载与恢复（nRF52 ↔ nRF54L15 · R07-005） |
| [r07-nrf-cross-periph-001.md](./r07-nrf-cross-periph-001.md) | 外设/寄存器 | nrf-cross | OTA/DFU/IAP 固件升级：USB DFU 升级 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 外设/寄存器速查表：USB DFU 升级（nRF5340 ↔ nRF54L15 · R07-001） |
| [r07-nrf-cross-periph-002.md](./r07-nrf-cross-periph-002.md) | 外设/寄存器 | nrf-cross | 分区表与启动布局：MCUboot slot 与启动选择 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：MCUboot slot 与启动选择（nRF52 ↔ nRF5340 · R07-002） |
| [r07-nrf-cross-periph-003.md](./r07-nrf-cross-periph-003.md) | 外设/寄存器 | nrf-cross | 文件系统与掉电一致性：外置 QSPI 只读镜像 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：外置 QSPI 只读镜像（nRF52 ↔ nRF54L15 · R07-003） |
| [r07-nrf-cross-periph-004.md](./r07-nrf-cross-periph-004.md) | 外设/寄存器 | nrf-cross | Flash 读写与擦除：写保护与状态寄存器 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 外设/寄存器速查表：写保护与状态寄存器（nRF5340 ↔ nRF54L15 · R07-004） |
| [r07-nrf-cross-periph-005.md](./r07-nrf-cross-periph-005.md) | 外设/寄存器 | nrf-cross | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：I2C 地址偏移与 A2-A0（nRF52 ↔ nRF5340 · R07-005） |
| [r07-nrf-cross-periph-006.md](./r07-nrf-cross-periph-006.md) | 外设/寄存器 | nrf-cross | OTA/DFU/IAP 固件升级：UART IAP 升级 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：UART IAP 升级（nRF52 ↔ nRF54L15 · R07-006） |
| [r07-nrf-cross-wiring-001.md](./r07-nrf-cross-wiring-001.md) | 模块接线 | nrf-cross | 文件系统与掉电一致性：临时文件写后替换 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 模块接线速查表：临时文件写后替换（nRF52 ↔ nRF54L15 · R07-001） |
| [r07-nrf-cross-wiring-002.md](./r07-nrf-cross-wiring-002.md) | 模块接线 | nrf-cross | Flash 读写与擦除：双 Bank 交换与回滚 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 模块接线速查表：双 Bank 交换与回滚（nRF5340 ↔ nRF54L15 · R07-002） |
| [r07-nrf-cross-wiring-003.md](./r07-nrf-cross-wiring-003.md) | 模块接线 | nrf-cross | EEPROM/NVS 配置存储：FDS 记录与垃圾回收 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：FDS 记录与垃圾回收（nRF52 ↔ nRF5340 · R07-003） |
| [r07-nrf-cross-toolchain-001.md](./r07-nrf-cross-toolchain-001.md) | 工具链命令 | nrf-cross | EEPROM/NVS 配置存储：配置记录无擦除写入 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：配置记录无擦除写入（nRF52 ↔ nRF5340 · R07-001） |
| [r07-nrf-cross-toolchain-002.md](./r07-nrf-cross-toolchain-002.md) | 工具链命令 | nrf-cross | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 工具链命令速查表：Bootloader 自身升级（nRF52 ↔ nRF54L15 · R07-002） |
| [r07-nrf-cross-toolchain-003.md](./r07-nrf-cross-toolchain-003.md) | 工具链命令 | nrf-cross | 分区表与启动布局：参数页双备份 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 工具链命令速查表：参数页双备份（nRF5340 ↔ nRF54L15 · R07-003） |
| [r07-nrf-cross-toolchain-004.md](./r07-nrf-cross-toolchain-004.md) | 工具链命令 | nrf-cross | 文件系统与掉电一致性：挂载失败排查 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：挂载失败排查（nRF52 ↔ nRF5340 · R07-004） |
| [r07-nrf-cross-toolchain-005.md](./r07-nrf-cross-toolchain-005.md) | 工具链命令 | nrf-cross | Flash 读写与擦除：SPI 时序与上拉 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 工具链命令速查表：SPI 时序与上拉（nRF52 ↔ nRF54L15 · R07-005） |
| [r07-nrf-cross-error-001.md](./r07-nrf-cross-error-001.md) | 错误码 | nrf-cross | 分区表与启动布局：分区标签命名 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：分区标签命名（nRF5340 ↔ nRF54L15 · R07-001） |
| [r07-nrf-cross-error-002.md](./r07-nrf-cross-error-002.md) | 错误码 | nrf-cross | 文件系统与掉电一致性：磨损均衡与块分配 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：磨损均衡与块分配（nRF52 ↔ nRF5340 · R07-002） |
| [r07-nrf-cross-error-003.md](./r07-nrf-cross-error-003.md) | 错误码 | nrf-cross | Flash 读写与擦除：容量识别与 0x9F 命令 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 错误码速查表：容量识别与 0x9F 命令（nRF52 ↔ nRF54L15 · R07-003） |
| [r07-nrf-cross-error-004.md](./r07-nrf-cross-error-004.md) | 错误码 | nrf-cross | EEPROM/NVS 配置存储：配置版本迁移 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：配置版本迁移（nRF5340 ↔ nRF54L15 · R07-004） |
| [r07-nrf-cross-api-001.md](./r07-nrf-cross-api-001.md) | API 对照 | nrf-cross | Flash 读写与擦除：Flash 寿命与数据保持 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：Flash 寿命与数据保持（nRF52 ↔ nRF54L15 · R07-001） |
| [r07-nrf-cross-api-002.md](./r07-nrf-cross-api-002.md) | API 对照 | nrf-cross | EEPROM/NVS 配置存储：配置区对齐与填充 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 API 对照速查表：配置区对齐与填充（nRF5340 ↔ nRF54L15 · R07-002） |
| [r07-nrf-cross-api-003.md](./r07-nrf-cross-api-003.md) | API 对照 | nrf-cross | OTA/DFU/IAP 固件升级：升级日志与上报 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：升级日志与上报（nRF52 ↔ nRF5340 · R07-003） |
| [r07-nrf-cross-api-004.md](./r07-nrf-cross-api-004.md) | API 对照 | nrf-cross | 分区表与启动布局：FATFS 分区对齐 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：FATFS 分区对齐（nRF52 ↔ nRF54L15 · R07-004） |
| [r07-nrf-cross-porting-001.md](./r07-nrf-cross-porting-001.md) | 移植/验证 | nrf-cross | OTA/DFU/IAP 固件升级：密文固件与解密 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——密文固件与解密（R07-001） |
| [r07-nrf-cross-porting-002.md](./r07-nrf-cross-porting-002.md) | 移植/验证 | nrf-cross | 分区表与启动布局：DTS 分区与链接脚本 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——DTS 分区与链接脚本（R07-002） |
| [r07-nrf-cross-porting-003.md](./r07-nrf-cross-porting-003.md) | 移植/验证 | nrf-cross | 文件系统与掉电一致性：分区格式化 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——分区格式化（R07-003） |
| [r07-nrf52-pinout-001.md](./r07-nrf52-pinout-001.md) | 引脚映射 | nrf52 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | nRF52 引脚映射速查表：SPI NOR 读 JEDEC ID（nRF52840-DK · R07-001） |
| [r07-nrf52-pinout-002.md](./r07-nrf52-pinout-002.md) | 引脚映射 | nrf52 | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | nRF52 引脚映射速查表：外置 EEPROM 页写与写周期（nRF52840 Dongle · R07-002） |
| [r07-nrf52-pinout-003.md](./r07-nrf52-pinout-003.md) | 引脚映射 | nrf52 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | nRF52 引脚映射速查表：A/B 双分区 OTA（nRF52832-DK · R07-003） |
| [r07-nrf52-pinout-004.md](./r07-nrf52-pinout-004.md) | 引脚映射 | nrf52 | 分区表与启动布局：MBR/Bootloader 偏移与页对齐 | nRF52 引脚映射速查表：MBR/Bootloader 偏移与页对齐（nRF52833-DK · R07-004） |
| [r07-nrf52-pinout-005.md](./r07-nrf52-pinout-005.md) | 引脚映射 | nrf52 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | nRF52 引脚映射速查表：LittleFS 挂载与恢复（Seeed XIAO nRF52840 · R07-005） |
| [r07-nrf52-pinout-006.md](./r07-nrf52-pinout-006.md) | 引脚映射 | nrf52 | Flash 读写与擦除：QSPI 四线模式与模式位 | nRF52 引脚映射速查表：QSPI 四线模式与模式位（Adafruit Feather nRF52840 · R07-006） |
| [r07-nrf52-pinout-007.md](./r07-nrf52-pinout-007.md) | 引脚映射 | nrf52 | EEPROM/NVS 配置存储：ACK 轮询与超时 | nRF52 引脚映射速查表：ACK 轮询与超时（nRF52840-DK · R07-007） |
| [r07-nrf52-pinout-008.md](./r07-nrf52-pinout-008.md) | 引脚映射 | nrf52 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | nRF52 引脚映射速查表：OTA 回滚与确认标志（nRF52840 Dongle · R07-008） |
| [r07-nrf52-pinout-009.md](./r07-nrf52-pinout-009.md) | 引脚映射 | nrf52 | 分区表与启动布局：Settings/FDS 分区布局 | nRF52 引脚映射速查表：Settings/FDS 分区布局（nRF52832-DK · R07-009） |
| [r07-nrf52-pinout-010.md](./r07-nrf52-pinout-010.md) | 引脚映射 | nrf52 | 文件系统与掉电一致性：外置 QSPI LittleFS 选型 | nRF52 引脚映射速查表：外置 QSPI LittleFS 选型（nRF52833-DK · R07-010） |
| [r07-nrf52-pinout-011.md](./r07-nrf52-pinout-011.md) | 引脚映射 | nrf52 | Flash 读写与擦除：擦除粒度与页编程 | nRF52 引脚映射速查表：擦除粒度与页编程（Seeed XIAO nRF52840 · R07-011） |
| [r07-nrf52-pinout-012.md](./r07-nrf52-pinout-012.md) | 引脚映射 | nrf52 | EEPROM/NVS 配置存储：WP 写保护引脚 | nRF52 引脚映射速查表：WP 写保护引脚（Adafruit Feather nRF52840 · R07-012） |
| [r07-nrf52-pinout-013.md](./r07-nrf52-pinout-013.md) | 引脚映射 | nrf52 | OTA/DFU/IAP 固件升级：固件签名验证 | nRF52 引脚映射速查表：固件签名验证（nRF52840-DK · R07-013） |
| [r07-nrf52-pinout-014.md](./r07-nrf52-pinout-014.md) | 引脚映射 | nrf52 | 分区表与启动布局：Bootloader 与参数页 | nRF52 引脚映射速查表：Bootloader 与参数页（nRF52840 Dongle · R07-014） |
| [r07-nrf52-pinout-015.md](./r07-nrf52-pinout-015.md) | 引脚映射 | nrf52 | 文件系统与掉电一致性：FATFS 长文件名配置 | nRF52 引脚映射速查表：FATFS 长文件名配置（nRF52832-DK · R07-015） |
| [r07-nrf52-pinout-016.md](./r07-nrf52-pinout-016.md) | 引脚映射 | nrf52 | Flash 读写与擦除：写保护与状态寄存器 | nRF52 引脚映射速查表：写保护与状态寄存器（nRF52833-DK · R07-016） |
| [r07-nrf52-pinout-017.md](./r07-nrf52-pinout-017.md) | 引脚映射 | nrf52 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | nRF52 引脚映射速查表：I2C 地址偏移与 A2-A0（Seeed XIAO nRF52840 · R07-017） |
| [r07-nrf52-pinout-018.md](./r07-nrf52-pinout-018.md) | 引脚映射 | nrf52 | OTA/DFU/IAP 固件升级：USB DFU 升级 | nRF52 引脚映射速查表：USB DFU 升级（Adafruit Feather nRF52840 · R07-018） |
| [r07-nrf52-pinout-019.md](./r07-nrf52-pinout-019.md) | 引脚映射 | nrf52 | 分区表与启动布局：MCUboot slot 与启动选择 | nRF52 引脚映射速查表：MCUboot slot 与启动选择（nRF52840-DK · R07-019） |
| [r07-nrf52-pinout-020.md](./r07-nrf52-pinout-020.md) | 引脚映射 | nrf52 | 文件系统与掉电一致性：外置 QSPI 只读镜像 | nRF52 引脚映射速查表：外置 QSPI 只读镜像（nRF52840 Dongle · R07-020） |
| [r07-nrf52-pinout-021.md](./r07-nrf52-pinout-021.md) | 引脚映射 | nrf52 | Flash 读写与擦除：XIP 与内存映射 | nRF52 引脚映射速查表：XIP 与内存映射（nRF52832-DK · R07-021） |
| [r07-nrf52-pinout-022.md](./r07-nrf52-pinout-022.md) | 引脚映射 | nrf52 | EEPROM/NVS 配置存储：Zephyr NVS 键值与命名空间 | nRF52 引脚映射速查表：Zephyr NVS 键值与命名空间（nRF52833-DK · R07-022） |
| [r07-nrf52-pinout-023.md](./r07-nrf52-pinout-023.md) | 引脚映射 | nrf52 | OTA/DFU/IAP 固件升级：UART IAP 升级 | nRF52 引脚映射速查表：UART IAP 升级（Seeed XIAO nRF52840 · R07-023） |
| [r07-nrf52-pinout-024.md](./r07-nrf52-pinout-024.md) | 引脚映射 | nrf52 | 分区表与启动布局：A/B 应用分区 | nRF52 引脚映射速查表：A/B 应用分区（Adafruit Feather nRF52840 · R07-024） |
| [r07-nrf52-pinout-025.md](./r07-nrf52-pinout-025.md) | 引脚映射 | nrf52 | 文件系统与掉电一致性：外置 QSPI 坏块管理 | nRF52 引脚映射速查表：外置 QSPI 坏块管理（nRF52840-DK · R07-025） |
| [r07-nrf52-pinout-026.md](./r07-nrf52-pinout-026.md) | 引脚映射 | nrf52 | Flash 读写与擦除：安全存储与 UICR 写保护 | nRF52 引脚映射速查表：安全存储与 UICR 写保护（nRF52840 Dongle · R07-026） |
| [r07-nrf52-pinout-027.md](./r07-nrf52-pinout-027.md) | 引脚映射 | nrf52 | EEPROM/NVS 配置存储：NVS 页满与垃圾回收 | nRF52 引脚映射速查表：NVS 页满与垃圾回收（nRF52832-DK · R07-027） |
| [r07-nrf52-periph-001.md](./r07-nrf52-periph-001.md) | 外设/寄存器 | nrf52 | OTA/DFU/IAP 固件升级：USB DFU 升级 | nRF52 外设/寄存器速查表：USB DFU 升级（nRF52840 Dongle · R07-001） |
| [r07-nrf52-periph-002.md](./r07-nrf52-periph-002.md) | 外设/寄存器 | nrf52 | 分区表与启动布局：MCUboot slot 与启动选择 | nRF52 外设/寄存器速查表：MCUboot slot 与启动选择（nRF52832-DK · R07-002） |
| [r07-nrf52-periph-003.md](./r07-nrf52-periph-003.md) | 外设/寄存器 | nrf52 | 文件系统与掉电一致性：外置 QSPI 只读镜像 | nRF52 外设/寄存器速查表：外置 QSPI 只读镜像（nRF52833-DK · R07-003） |
| [r07-nrf52-periph-004.md](./r07-nrf52-periph-004.md) | 外设/寄存器 | nrf52 | Flash 读写与擦除：写保护与状态寄存器 | nRF52 外设/寄存器速查表：写保护与状态寄存器（Seeed XIAO nRF52840 · R07-004） |
| [r07-nrf52-periph-005.md](./r07-nrf52-periph-005.md) | 外设/寄存器 | nrf52 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | nRF52 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Adafruit Feather nRF52840 · R07-005） |
| [r07-nrf52-periph-006.md](./r07-nrf52-periph-006.md) | 外设/寄存器 | nrf52 | OTA/DFU/IAP 固件升级：UART IAP 升级 | nRF52 外设/寄存器速查表：UART IAP 升级（nRF52840-DK · R07-006） |
| [r07-nrf52-periph-007.md](./r07-nrf52-periph-007.md) | 外设/寄存器 | nrf52 | 分区表与启动布局：A/B 应用分区 | nRF52 外设/寄存器速查表：A/B 应用分区（nRF52840 Dongle · R07-007） |
| [r07-nrf52-periph-008.md](./r07-nrf52-periph-008.md) | 外设/寄存器 | nrf52 | 文件系统与掉电一致性：外置 QSPI 坏块管理 | nRF52 外设/寄存器速查表：外置 QSPI 坏块管理（nRF52832-DK · R07-008） |
| [r07-nrf52-periph-009.md](./r07-nrf52-periph-009.md) | 外设/寄存器 | nrf52 | Flash 读写与擦除：XIP 与内存映射 | nRF52 外设/寄存器速查表：XIP 与内存映射（nRF52833-DK · R07-009） |
| [r07-nrf52-periph-010.md](./r07-nrf52-periph-010.md) | 外设/寄存器 | nrf52 | EEPROM/NVS 配置存储：Zephyr NVS 键值与命名空间 | nRF52 外设/寄存器速查表：Zephyr NVS 键值与命名空间（Seeed XIAO nRF52840 · R07-010） |
| [r07-nrf52-periph-011.md](./r07-nrf52-periph-011.md) | 外设/寄存器 | nrf52 | OTA/DFU/IAP 固件升级：MCUboot 双 Slot 与交换 | nRF52 外设/寄存器速查表：MCUboot 双 Slot 与交换（Adafruit Feather nRF52840 · R07-011） |
| [r07-nrf52-periph-012.md](./r07-nrf52-periph-012.md) | 外设/寄存器 | nrf52 | 分区表与启动布局：存储数据分区 | nRF52 外设/寄存器速查表：存储数据分区（nRF52840-DK · R07-012） |
| [r07-nrf52-periph-013.md](./r07-nrf52-periph-013.md) | 外设/寄存器 | nrf52 | 文件系统与掉电一致性：fsync 与原子 rename | nRF52 外设/寄存器速查表：fsync 与原子 rename（nRF52840 Dongle · R07-013） |
| [r07-nrf52-periph-014.md](./r07-nrf52-periph-014.md) | 外设/寄存器 | nrf52 | Flash 读写与擦除：安全存储与 UICR 写保护 | nRF52 外设/寄存器速查表：安全存储与 UICR 写保护（nRF52832-DK · R07-014） |
| [r07-nrf52-periph-015.md](./r07-nrf52-periph-015.md) | 外设/寄存器 | nrf52 | EEPROM/NVS 配置存储：NVS 页满与垃圾回收 | nRF52 外设/寄存器速查表：NVS 页满与垃圾回收（nRF52833-DK · R07-015） |
| [r07-nrf52-periph-016.md](./r07-nrf52-periph-016.md) | 外设/寄存器 | nrf52 | OTA/DFU/IAP 固件升级：USB/UART DFU 升级 | nRF52 外设/寄存器速查表：USB/UART DFU 升级（Seeed XIAO nRF52840 · R07-016） |
| [r07-nrf52-periph-017.md](./r07-nrf52-periph-017.md) | 外设/寄存器 | nrf52 | 分区表与启动布局：链接脚本与 Flash 偏移 | nRF52 外设/寄存器速查表：链接脚本与 Flash 偏移（Adafruit Feather nRF52840 · R07-017） |
| [r07-nrf52-periph-018.md](./r07-nrf52-periph-018.md) | 外设/寄存器 | nrf52 | 文件系统与掉电一致性：临时文件写后替换 | nRF52 外设/寄存器速查表：临时文件写后替换（nRF52840-DK · R07-018） |
| [r07-nrf52-periph-019.md](./r07-nrf52-periph-019.md) | 外设/寄存器 | nrf52 | Flash 读写与擦除：双 Bank 交换与回滚 | nRF52 外设/寄存器速查表：双 Bank 交换与回滚（nRF52840 Dongle · R07-019） |
| [r07-nrf52-periph-020.md](./r07-nrf52-periph-020.md) | 外设/寄存器 | nrf52 | EEPROM/NVS 配置存储：FDS 记录与垃圾回收 | nRF52 外设/寄存器速查表：FDS 记录与垃圾回收（nRF52832-DK · R07-020） |
| [r07-nrf52-periph-021.md](./r07-nrf52-periph-021.md) | 外设/寄存器 | nrf52 | OTA/DFU/IAP 固件升级：BLE/UART SMP 升级 | nRF52 外设/寄存器速查表：BLE/UART SMP 升级（nRF52833-DK · R07-021） |
| [r07-nrf52-periph-022.md](./r07-nrf52-periph-022.md) | 外设/寄存器 | nrf52 | 分区表与启动布局：Bootloader 保留区 | nRF52 外设/寄存器速查表：Bootloader 保留区（Seeed XIAO nRF52840 · R07-022） |
| [r07-nrf52-periph-023.md](./r07-nrf52-periph-023.md) | 外设/寄存器 | nrf52 | 文件系统与掉电一致性：目录项与掉电恢复 | nRF52 外设/寄存器速查表：目录项与掉电恢复（Adafruit Feather nRF52840 · R07-023） |
| [r07-nrf52-periph-024.md](./r07-nrf52-periph-024.md) | 外设/寄存器 | nrf52 | Flash 读写与擦除：坏块与寿命管理 | nRF52 外设/寄存器速查表：坏块与寿命管理（nRF52840-DK · R07-024） |
| [r07-nrf52-periph-025.md](./r07-nrf52-periph-025.md) | 外设/寄存器 | nrf52 | EEPROM/NVS 配置存储：Zephyr Settings 后端 | nRF52 外设/寄存器速查表：Zephyr Settings 后端（nRF52840 Dongle · R07-025） |
| [r07-nrf52-periph-026.md](./r07-nrf52-periph-026.md) | 外设/寄存器 | nrf52 | OTA/DFU/IAP 固件升级：差分包与压缩升级 | nRF52 外设/寄存器速查表：差分包与压缩升级（nRF52832-DK · R07-026） |
| [r07-nrf52-wiring-001.md](./r07-nrf52-wiring-001.md) | 模块接线 | nrf52 | 文件系统与掉电一致性：临时文件写后替换 | nRF52 模块接线速查表：临时文件写后替换（nRF52832-DK · R07-001） |
| [r07-nrf52-wiring-002.md](./r07-nrf52-wiring-002.md) | 模块接线 | nrf52 | Flash 读写与擦除：双 Bank 交换与回滚 | nRF52 模块接线速查表：双 Bank 交换与回滚（nRF52833-DK · R07-002） |
| [r07-nrf52-wiring-003.md](./r07-nrf52-wiring-003.md) | 模块接线 | nrf52 | EEPROM/NVS 配置存储：FDS 记录与垃圾回收 | nRF52 模块接线速查表：FDS 记录与垃圾回收（Seeed XIAO nRF52840 · R07-003） |
| [r07-nrf52-wiring-004.md](./r07-nrf52-wiring-004.md) | 模块接线 | nrf52 | OTA/DFU/IAP 固件升级：USB/UART DFU 升级 | nRF52 模块接线速查表：USB/UART DFU 升级（Adafruit Feather nRF52840 · R07-004） |
| [r07-nrf52-wiring-005.md](./r07-nrf52-wiring-005.md) | 模块接线 | nrf52 | 分区表与启动布局：链接脚本与 Flash 偏移 | nRF52 模块接线速查表：链接脚本与 Flash 偏移（nRF52840-DK · R07-005） |
| [r07-nrf52-wiring-006.md](./r07-nrf52-wiring-006.md) | 模块接线 | nrf52 | 文件系统与掉电一致性：目录项与掉电恢复 | nRF52 模块接线速查表：目录项与掉电恢复（nRF52840 Dongle · R07-006） |
| [r07-nrf52-wiring-007.md](./r07-nrf52-wiring-007.md) | 模块接线 | nrf52 | Flash 读写与擦除：坏块与寿命管理 | nRF52 模块接线速查表：坏块与寿命管理（nRF52832-DK · R07-007） |
| [r07-nrf52-wiring-008.md](./r07-nrf52-wiring-008.md) | 模块接线 | nrf52 | EEPROM/NVS 配置存储：Zephyr Settings 后端 | nRF52 模块接线速查表：Zephyr Settings 后端（nRF52833-DK · R07-008） |
| [r07-nrf52-wiring-009.md](./r07-nrf52-wiring-009.md) | 模块接线 | nrf52 | OTA/DFU/IAP 固件升级：BLE/UART SMP 升级 | nRF52 模块接线速查表：BLE/UART SMP 升级（Seeed XIAO nRF52840 · R07-009） |
| [r07-nrf52-wiring-010.md](./r07-nrf52-wiring-010.md) | 模块接线 | nrf52 | 分区表与启动布局：Bootloader 保留区 | nRF52 模块接线速查表：Bootloader 保留区（Adafruit Feather nRF52840 · R07-010） |
| [r07-nrf52-wiring-011.md](./r07-nrf52-wiring-011.md) | 模块接线 | nrf52 | 文件系统与掉电一致性：文件系统挂载校验 | nRF52 模块接线速查表：文件系统挂载校验（nRF52840-DK · R07-011） |
| [r07-nrf52-wiring-012.md](./r07-nrf52-wiring-012.md) | 模块接线 | nrf52 | Flash 读写与擦除：写放大与磨损均衡 | nRF52 模块接线速查表：写放大与磨损均衡（nRF52840 Dongle · R07-012） |
| [r07-nrf52-wiring-013.md](./r07-nrf52-wiring-013.md) | 模块接线 | nrf52 | EEPROM/NVS 配置存储：EEPROM 模拟双页 | nRF52 模块接线速查表：EEPROM 模拟双页（nRF52832-DK · R07-013） |
| [r07-nrf52-toolchain-001.md](./r07-nrf52-toolchain-001.md) | 工具链命令 | nrf52 | EEPROM/NVS 配置存储：配置记录无擦除写入 | nRF52 工具链命令速查表：配置记录无擦除写入（nRF52833-DK · R07-001） |
| [r07-nrf52-toolchain-002.md](./r07-nrf52-toolchain-002.md) | 工具链命令 | nrf52 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | nRF52 工具链命令速查表：Bootloader 自身升级（Seeed XIAO nRF52840 · R07-002） |
| [r07-nrf52-toolchain-003.md](./r07-nrf52-toolchain-003.md) | 工具链命令 | nrf52 | 分区表与启动布局：参数页双备份 | nRF52 工具链命令速查表：参数页双备份（Adafruit Feather nRF52840 · R07-003） |
| [r07-nrf52-toolchain-004.md](./r07-nrf52-toolchain-004.md) | 工具链命令 | nrf52 | 文件系统与掉电一致性：挂载失败排查 | nRF52 工具链命令速查表：挂载失败排查（nRF52840-DK · R07-004） |
| [r07-nrf52-toolchain-005.md](./r07-nrf52-toolchain-005.md) | 工具链命令 | nrf52 | Flash 读写与擦除：SPI 时序与上拉 | nRF52 工具链命令速查表：SPI 时序与上拉（nRF52840 Dongle · R07-005） |
| [r07-nrf52-toolchain-006.md](./r07-nrf52-toolchain-006.md) | 工具链命令 | nrf52 | EEPROM/NVS 配置存储：掉电配置原子写 | nRF52 工具链命令速查表：掉电配置原子写（nRF52832-DK · R07-006） |
| [r07-nrf52-toolchain-007.md](./r07-nrf52-toolchain-007.md) | 工具链命令 | nrf52 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | nRF52 工具链命令速查表：升级状态机与断电恢复（nRF52833-DK · R07-007） |
| [r07-nrf52-toolchain-008.md](./r07-nrf52-toolchain-008.md) | 工具链命令 | nrf52 | 分区表与启动布局：扇区与分区边界对齐 | nRF52 工具链命令速查表：扇区与分区边界对齐（Seeed XIAO nRF52840 · R07-008） |
| [r07-nrf52-toolchain-009.md](./r07-nrf52-toolchain-009.md) | 工具链命令 | nrf52 | 文件系统与掉电一致性：空间不足与扩容 | nRF52 工具链命令速查表：空间不足与扩容（Adafruit Feather nRF52840 · R07-009） |
| [r07-nrf52-toolchain-010.md](./r07-nrf52-toolchain-010.md) | 工具链命令 | nrf52 | Flash 读写与擦除：片选与总线共享 | nRF52 工具链命令速查表：片选与总线共享（nRF52840-DK · R07-010） |
| [r07-nrf52-toolchain-011.md](./r07-nrf52-toolchain-011.md) | 工具链命令 | nrf52 | EEPROM/NVS 配置存储：双备份 CRC 配置块 | nRF52 工具链命令速查表：双备份 CRC 配置块（nRF52840 Dongle · R07-011） |
| [r07-nrf52-toolchain-012.md](./r07-nrf52-toolchain-012.md) | 工具链命令 | nrf52 | OTA/DFU/IAP 固件升级：防降级与版本号检查 | nRF52 工具链命令速查表：防降级与版本号检查（nRF52832-DK · R07-012） |
| [r07-nrf52-toolchain-013.md](./r07-nrf52-toolchain-013.md) | 工具链命令 | nrf52 | 分区表与启动布局：分区表二进制校验 | nRF52 工具链命令速查表：分区表二进制校验（nRF52833-DK · R07-013） |
| [r07-nrf52-toolchain-014.md](./r07-nrf52-toolchain-014.md) | 工具链命令 | nrf52 | 文件系统与掉电一致性：只读文件系统恢复 | nRF52 工具链命令速查表：只读文件系统恢复（Seeed XIAO nRF52840 · R07-014） |
| [r07-nrf52-toolchain-015.md](./r07-nrf52-toolchain-015.md) | 工具链命令 | nrf52 | Flash 读写与擦除：擦除时间与超时 | nRF52 工具链命令速查表：擦除时间与超时（Adafruit Feather nRF52840 · R07-015） |
| [r07-nrf52-toolchain-016.md](./r07-nrf52-toolchain-016.md) | 工具链命令 | nrf52 | EEPROM/NVS 配置存储：配置版本迁移 | nRF52 工具链命令速查表：配置版本迁移（nRF52840-DK · R07-016） |
| [r07-nrf52-toolchain-017.md](./r07-nrf52-toolchain-017.md) | 工具链命令 | nrf52 | OTA/DFU/IAP 固件升级：升级前后配置保留 | nRF52 工具链命令速查表：升级前后配置保留（nRF52840 Dongle · R07-017） |
| [r07-nrf52-toolchain-018.md](./r07-nrf52-toolchain-018.md) | 工具链命令 | nrf52 | 分区表与启动布局：分区标签命名 | nRF52 工具链命令速查表：分区标签命名（nRF52832-DK · R07-018） |
| [r07-nrf52-toolchain-019.md](./r07-nrf52-toolchain-019.md) | 工具链命令 | nrf52 | 文件系统与掉电一致性：磨损均衡与块分配 | nRF52 工具链命令速查表：磨损均衡与块分配（nRF52833-DK · R07-019） |
| [r07-nrf52-toolchain-020.md](./r07-nrf52-toolchain-020.md) | 工具链命令 | nrf52 | Flash 读写与擦除：容量识别与 0x9F 命令 | nRF52 工具链命令速查表：容量识别与 0x9F 命令（Seeed XIAO nRF52840 · R07-020） |
| [r07-nrf52-toolchain-021.md](./r07-nrf52-toolchain-021.md) | 工具链命令 | nrf52 | EEPROM/NVS 配置存储：写次数寿命预算 | nRF52 工具链命令速查表：写次数寿命预算（Adafruit Feather nRF52840 · R07-021） |
| [r07-nrf52-error-001.md](./r07-nrf52-error-001.md) | 错误码 | nrf52 | 分区表与启动布局：分区标签命名 | nRF52 错误码速查表：分区标签命名（Seeed XIAO nRF52840 · R07-001） |
| [r07-nrf52-error-002.md](./r07-nrf52-error-002.md) | 错误码 | nrf52 | 文件系统与掉电一致性：磨损均衡与块分配 | nRF52 错误码速查表：磨损均衡与块分配（Adafruit Feather nRF52840 · R07-002） |
| [r07-nrf52-error-003.md](./r07-nrf52-error-003.md) | 错误码 | nrf52 | Flash 读写与擦除：容量识别与 0x9F 命令 | nRF52 错误码速查表：容量识别与 0x9F 命令（nRF52840-DK · R07-003） |
| [r07-nrf52-error-004.md](./r07-nrf52-error-004.md) | 错误码 | nrf52 | EEPROM/NVS 配置存储：配置版本迁移 | nRF52 错误码速查表：配置版本迁移（nRF52840 Dongle · R07-004） |
| [r07-nrf52-error-005.md](./r07-nrf52-error-005.md) | 错误码 | nrf52 | OTA/DFU/IAP 固件升级：升级前后配置保留 | nRF52 错误码速查表：升级前后配置保留（nRF52832-DK · R07-005） |
| [r07-nrf52-error-006.md](./r07-nrf52-error-006.md) | 错误码 | nrf52 | 分区表与启动布局：分区容量计算 | nRF52 错误码速查表：分区容量计算（nRF52833-DK · R07-006） |
| [r07-nrf52-error-007.md](./r07-nrf52-error-007.md) | 错误码 | nrf52 | 文件系统与掉电一致性：文件系统块大小 | nRF52 错误码速查表：文件系统块大小（Seeed XIAO nRF52840 · R07-007） |
| [r07-nrf52-error-008.md](./r07-nrf52-error-008.md) | 错误码 | nrf52 | Flash 读写与擦除：页编程对齐边界 | nRF52 错误码速查表：页编程对齐边界（Adafruit Feather nRF52840 · R07-008） |
| [r07-nrf52-error-009.md](./r07-nrf52-error-009.md) | 错误码 | nrf52 | EEPROM/NVS 配置存储：写次数寿命预算 | nRF52 错误码速查表：写次数寿命预算（nRF52840-DK · R07-009） |
| [r07-nrf52-error-010.md](./r07-nrf52-error-010.md) | 错误码 | nrf52 | OTA/DFU/IAP 固件升级：双 Bank 交换 | nRF52 错误码速查表：双 Bank 交换（nRF52840 Dongle · R07-010） |
| [r07-nrf52-error-011.md](./r07-nrf52-error-011.md) | 错误码 | nrf52 | 分区表与启动布局：OTA 分区最小尺寸 | nRF52 错误码速查表：OTA 分区最小尺寸（nRF52832-DK · R07-011） |
| [r07-nrf52-error-012.md](./r07-nrf52-error-012.md) | 错误码 | nrf52 | 文件系统与掉电一致性：缓存与写回策略 | nRF52 错误码速查表：缓存与写回策略（nRF52833-DK · R07-012） |
| [r07-nrf52-error-013.md](./r07-nrf52-error-013.md) | 错误码 | nrf52 | Flash 读写与擦除：BUSY 轮询与超时 | nRF52 错误码速查表：BUSY 轮询与超时（Seeed XIAO nRF52840 · R07-013） |
| [r07-nrf52-error-014.md](./r07-nrf52-error-014.md) | 错误码 | nrf52 | EEPROM/NVS 配置存储：I2C 上拉与波形 | nRF52 错误码速查表：I2C 上拉与波形（Adafruit Feather nRF52840 · R07-014） |
| [r07-nrf52-error-015.md](./r07-nrf52-error-015.md) | 错误码 | nrf52 | OTA/DFU/IAP 固件升级：升级超时与重试 | nRF52 错误码速查表：升级超时与重试（nRF52840-DK · R07-015） |
| [r07-nrf52-api-001.md](./r07-nrf52-api-001.md) | API 对照 | nrf52 | Flash 读写与擦除：Flash 寿命与数据保持 | nRF52 API 对照速查表：Flash 寿命与数据保持（Adafruit Feather nRF52840 · R07-001） |
| [r07-nrf52-api-002.md](./r07-nrf52-api-002.md) | API 对照 | nrf52 | EEPROM/NVS 配置存储：配置区对齐与填充 | nRF52 API 对照速查表：配置区对齐与填充（nRF52840-DK · R07-002） |
| [r07-nrf52-api-003.md](./r07-nrf52-api-003.md) | API 对照 | nrf52 | OTA/DFU/IAP 固件升级：升级日志与上报 | nRF52 API 对照速查表：升级日志与上报（nRF52840 Dongle · R07-003） |
| [r07-nrf52-api-004.md](./r07-nrf52-api-004.md) | API 对照 | nrf52 | 分区表与启动布局：FATFS 分区对齐 | nRF52 API 对照速查表：FATFS 分区对齐（nRF52832-DK · R07-004） |
| [r07-nrf52-api-005.md](./r07-nrf52-api-005.md) | API 对照 | nrf52 | 文件系统与掉电一致性：文件系统日志模式 | nRF52 API 对照速查表：文件系统日志模式（nRF52833-DK · R07-005） |
| [r07-nrf52-api-006.md](./r07-nrf52-api-006.md) | API 对照 | nrf52 | Flash 读写与擦除：外部 Flash 供电与去耦 | nRF52 API 对照速查表：外部 Flash 供电与去耦（Seeed XIAO nRF52840 · R07-006） |
| [r07-nrf52-api-007.md](./r07-nrf52-api-007.md) | API 对照 | nrf52 | EEPROM/NVS 配置存储：FICR/UICR 配置与写保护 | nRF52 API 对照速查表：FICR/UICR 配置与写保护（Adafruit Feather nRF52840 · R07-007） |
| [r07-nrf52-api-008.md](./r07-nrf52-api-008.md) | API 对照 | nrf52 | OTA/DFU/IAP 固件升级：分区表匹配校验 | nRF52 API 对照速查表：分区表匹配校验（nRF52840-DK · R07-008） |
| [r07-nrf52-api-009.md](./r07-nrf52-api-009.md) | API 对照 | nrf52 | 分区表与启动布局：LittleFS 分区起点 | nRF52 API 对照速查表：LittleFS 分区起点（nRF52840 Dongle · R07-009） |
| [r07-nrf52-api-010.md](./r07-nrf52-api-010.md) | API 对照 | nrf52 | 文件系统与掉电一致性：镜像制作与烧录 | nRF52 API 对照速查表：镜像制作与烧录（nRF52832-DK · R07-010） |
| [r07-nrf52-api-011.md](./r07-nrf52-api-011.md) | API 对照 | nrf52 | Flash 读写与擦除：SPI 模式 0/3 核对 | nRF52 API 对照速查表：SPI 模式 0/3 核对（nRF52833-DK · R07-011） |
| [r07-nrf52-api-012.md](./r07-nrf52-api-012.md) | API 对照 | nrf52 | EEPROM/NVS 配置存储：RTC 备份寄存器 | nRF52 API 对照速查表：RTC 备份寄存器（Seeed XIAO nRF52840 · R07-012） |
| [r07-nrf52-api-013.md](./r07-nrf52-api-013.md) | API 对照 | nrf52 | OTA/DFU/IAP 固件升级：固件校验和与 SHA-256 | nRF52 API 对照速查表：固件校验和与 SHA-256（Adafruit Feather nRF52840 · R07-013） |
| [r07-nrf52-api-014.md](./r07-nrf52-api-014.md) | API 对照 | nrf52 | 分区表与启动布局：外置 QSPI 分区映射 | nRF52 API 对照速查表：外置 QSPI 分区映射（nRF52840-DK · R07-014） |
| [r07-nrf52-api-015.md](./r07-nrf52-api-015.md) | API 对照 | nrf52 | 文件系统与掉电一致性：文件系统损坏恢复 | nRF52 API 对照速查表：文件系统损坏恢复（nRF52840 Dongle · R07-015） |
| [r07-nrf52-porting-001.md](./r07-nrf52-porting-001.md) | 移植/验证 | nrf52 | OTA/DFU/IAP 固件升级：密文固件与解密 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——密文固件与解密（nRF54L15 → nRF52 · R07-001） |
| [r07-nrf52-porting-002.md](./r07-nrf52-porting-002.md) | 移植/验证 | nrf52 | 分区表与启动布局：DTS 分区与链接脚本 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——DTS 分区与链接脚本（nRF5340 → nRF52 · R07-002） |
| [r07-nrf52-porting-003.md](./r07-nrf52-porting-003.md) | 移植/验证 | nrf52 | 文件系统与掉电一致性：分区格式化 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——分区格式化（ESP32-S3 → nRF52 · R07-003） |
| [r07-nrf52-porting-004.md](./r07-nrf52-porting-004.md) | 移植/验证 | nrf52 | Flash 读写与擦除：量产烧录与校验 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——量产烧录与校验（nRF5340 → nRF52 · R07-004） |
| [r07-nrf52-porting-005.md](./r07-nrf52-porting-005.md) | 移植/验证 | nrf52 | EEPROM/NVS 配置存储：配置回滚与默认值 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——配置回滚与默认值（nRF5340 → nRF52 · R07-005） |
| [r07-nrf52-porting-006.md](./r07-nrf52-porting-006.md) | 移植/验证 | nrf52 | OTA/DFU/IAP 固件升级：升级失败自动回退 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——升级失败自动回退（STM32F4 → nRF52 · R07-006） |
| [r07-nrf52-porting-007.md](./r07-nrf52-porting-007.md) | 移植/验证 | nrf52 | 分区表与启动布局：外部 Flash 分区表 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外部 Flash 分区表（ESP32-S3 → nRF52 · R07-007） |
| [r07-nrf52-porting-008.md](./r07-nrf52-porting-008.md) | 移植/验证 | nrf52 | 文件系统与掉电一致性：挂载点与 fstab | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——挂载点与 fstab（nRF5340 → nRF52 · R07-008） |
| [r07-nrf52-porting-009.md](./r07-nrf52-porting-009.md) | 移植/验证 | nrf52 | Flash 读写与擦除：读保护 RDP 与 WRP | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——读保护 RDP 与 WRP（ESP32-S3 → nRF52 · R07-009） |
| [r07-nrf52-porting-010.md](./r07-nrf52-porting-010.md) | 移植/验证 | nrf52 | EEPROM/NVS 配置存储：只读配置与校准表 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——只读配置与校准表（nRF54L15 → nRF52 · R07-010） |
| [r07-nrf52-porting-011.md](./r07-nrf52-porting-011.md) | 移植/验证 | nrf52 | OTA/DFU/IAP 固件升级：出厂恢复分区 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——出厂恢复分区（nRF54L15 → nRF52 · R07-011） |
| [r07-nrf52-porting-012.md](./r07-nrf52-porting-012.md) | 移植/验证 | nrf52 | 分区表与启动布局：MBR/Bootloader 分区 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——MBR/Bootloader 分区（nRF54L15 → nRF52 · R07-012） |
| [r07-nrf52-porting-013.md](./r07-nrf52-porting-013.md) | 移植/验证 | nrf52 | 文件系统与掉电一致性：分区标签与偏移 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——分区标签与偏移（nRF54L15 → nRF52 · R07-013） |
| [r07-nrf53-pinout-001.md](./r07-nrf53-pinout-001.md) | 引脚映射 | nrf53 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | nRF5340 引脚映射速查表：SPI NOR 读 JEDEC ID（nRF5340-DK · R07-001） |
| [r07-nrf53-pinout-002.md](./r07-nrf53-pinout-002.md) | 引脚映射 | nrf53 | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | nRF5340 引脚映射速查表：外置 EEPROM 页写与写周期（nRF5340 Audio DK · R07-002） |
| [r07-nrf53-pinout-003.md](./r07-nrf53-pinout-003.md) | 引脚映射 | nrf53 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | nRF5340 引脚映射速查表：A/B 双分区 OTA（nRF5340 Dongle · R07-003） |
| [r07-nrf53-pinout-004.md](./r07-nrf53-pinout-004.md) | 引脚映射 | nrf53 | 分区表与启动布局：MBR/Bootloader 偏移与页对齐 | nRF5340 引脚映射速查表：MBR/Bootloader 偏移与页对齐（Nordic Thingy:53 · R07-004） |
| [r07-nrf53-pinout-005.md](./r07-nrf53-pinout-005.md) | 引脚映射 | nrf53 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | nRF5340 引脚映射速查表：LittleFS 挂载与恢复（nRF5340 SoC（QKAA） · R07-005） |
| [r07-nrf53-pinout-006.md](./r07-nrf53-pinout-006.md) | 引脚映射 | nrf53 | Flash 读写与擦除：QSPI 四线模式与模式位 | nRF5340 引脚映射速查表：QSPI 四线模式与模式位（nRF5340-DK · R07-006） |
| [r07-nrf53-pinout-007.md](./r07-nrf53-pinout-007.md) | 引脚映射 | nrf53 | EEPROM/NVS 配置存储：ACK 轮询与超时 | nRF5340 引脚映射速查表：ACK 轮询与超时（nRF5340 Audio DK · R07-007） |
| [r07-nrf53-pinout-008.md](./r07-nrf53-pinout-008.md) | 引脚映射 | nrf53 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | nRF5340 引脚映射速查表：OTA 回滚与确认标志（nRF5340 Dongle · R07-008） |
| [r07-nrf53-pinout-009.md](./r07-nrf53-pinout-009.md) | 引脚映射 | nrf53 | 分区表与启动布局：Settings/NVS 分区布局 | nRF5340 引脚映射速查表：Settings/NVS 分区布局（Nordic Thingy:53 · R07-009） |
| [r07-nrf53-pinout-010.md](./r07-nrf53-pinout-010.md) | 引脚映射 | nrf53 | 文件系统与掉电一致性：外置 QSPI LittleFS 选型 | nRF5340 引脚映射速查表：外置 QSPI LittleFS 选型（nRF5340 SoC（QKAA） · R07-010） |
| [r07-nrf53-periph-001.md](./r07-nrf53-periph-001.md) | 外设/寄存器 | nrf53 | OTA/DFU/IAP 固件升级：USB DFU 升级 | nRF5340 外设/寄存器速查表：USB DFU 升级（nRF5340 Audio DK · R07-001） |
| [r07-nrf53-periph-002.md](./r07-nrf53-periph-002.md) | 外设/寄存器 | nrf53 | 分区表与启动布局：MCUboot slot 与启动选择 | nRF5340 外设/寄存器速查表：MCUboot slot 与启动选择（nRF5340 Dongle · R07-002） |
| [r07-nrf53-periph-003.md](./r07-nrf53-periph-003.md) | 外设/寄存器 | nrf53 | 文件系统与掉电一致性：外置 QSPI 只读镜像 | nRF5340 外设/寄存器速查表：外置 QSPI 只读镜像（Nordic Thingy:53 · R07-003） |
| [r07-nrf53-periph-004.md](./r07-nrf53-periph-004.md) | 外设/寄存器 | nrf53 | Flash 读写与擦除：写保护与状态寄存器 | nRF5340 外设/寄存器速查表：写保护与状态寄存器（nRF5340 SoC（QKAA） · R07-004） |
| [r07-nrf53-periph-005.md](./r07-nrf53-periph-005.md) | 外设/寄存器 | nrf53 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | nRF5340 外设/寄存器速查表：I2C 地址偏移与 A2-A0（nRF5340-DK · R07-005） |
| [r07-nrf53-periph-006.md](./r07-nrf53-periph-006.md) | 外设/寄存器 | nrf53 | OTA/DFU/IAP 固件升级：UART IAP 升级 | nRF5340 外设/寄存器速查表：UART IAP 升级（nRF5340 Audio DK · R07-006） |
| [r07-nrf53-periph-007.md](./r07-nrf53-periph-007.md) | 外设/寄存器 | nrf53 | 分区表与启动布局：A/B 应用分区 | nRF5340 外设/寄存器速查表：A/B 应用分区（nRF5340 Dongle · R07-007） |
| [r07-nrf53-periph-008.md](./r07-nrf53-periph-008.md) | 外设/寄存器 | nrf53 | 文件系统与掉电一致性：外置 QSPI 坏块管理 | nRF5340 外设/寄存器速查表：外置 QSPI 坏块管理（Nordic Thingy:53 · R07-008） |
| [r07-nrf53-periph-009.md](./r07-nrf53-periph-009.md) | 外设/寄存器 | nrf53 | Flash 读写与擦除：XIP 与内存映射 | nRF5340 外设/寄存器速查表：XIP 与内存映射（nRF5340 SoC（QKAA） · R07-009） |
| [r07-nrf53-periph-010.md](./r07-nrf53-periph-010.md) | 外设/寄存器 | nrf53 | EEPROM/NVS 配置存储：Zephyr NVS 键值与命名空间 | nRF5340 外设/寄存器速查表：Zephyr NVS 键值与命名空间（nRF5340-DK · R07-010） |
| [r07-nrf53-wiring-001.md](./r07-nrf53-wiring-001.md) | 模块接线 | nrf53 | 文件系统与掉电一致性：临时文件写后替换 | nRF5340 模块接线速查表：临时文件写后替换（nRF5340 Dongle · R07-001） |
| [r07-nrf53-wiring-002.md](./r07-nrf53-wiring-002.md) | 模块接线 | nrf53 | Flash 读写与擦除：双 Bank 交换与回滚 | nRF5340 模块接线速查表：双 Bank 交换与回滚（Nordic Thingy:53 · R07-002） |
| [r07-nrf53-wiring-003.md](./r07-nrf53-wiring-003.md) | 模块接线 | nrf53 | EEPROM/NVS 配置存储：NVS/Settings 记录与垃圾回收 | nRF5340 模块接线速查表：NVS/Settings 记录与垃圾回收（nRF5340 SoC（QKAA） · R07-003） |
| [r07-nrf53-wiring-004.md](./r07-nrf53-wiring-004.md) | 模块接线 | nrf53 | OTA/DFU/IAP 固件升级：USB/UART DFU 升级 | nRF5340 模块接线速查表：USB/UART DFU 升级（nRF5340-DK · R07-004） |
| [r07-nrf53-wiring-005.md](./r07-nrf53-wiring-005.md) | 模块接线 | nrf53 | 分区表与启动布局：链接脚本与 Flash 偏移 | nRF5340 模块接线速查表：链接脚本与 Flash 偏移（nRF5340 Audio DK · R07-005） |
| [r07-nrf53-toolchain-001.md](./r07-nrf53-toolchain-001.md) | 工具链命令 | nrf53 | EEPROM/NVS 配置存储：配置记录无擦除写入 | nRF5340 工具链命令速查表：配置记录无擦除写入（Nordic Thingy:53 · R07-001） |
| [r07-nrf53-toolchain-002.md](./r07-nrf53-toolchain-002.md) | 工具链命令 | nrf53 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | nRF5340 工具链命令速查表：Bootloader 自身升级（nRF5340 SoC（QKAA） · R07-002） |
| [r07-nrf53-toolchain-003.md](./r07-nrf53-toolchain-003.md) | 工具链命令 | nrf53 | 分区表与启动布局：参数页双备份 | nRF5340 工具链命令速查表：参数页双备份（nRF5340-DK · R07-003） |
| [r07-nrf53-toolchain-004.md](./r07-nrf53-toolchain-004.md) | 工具链命令 | nrf53 | 文件系统与掉电一致性：挂载失败排查 | nRF5340 工具链命令速查表：挂载失败排查（nRF5340 Audio DK · R07-004） |
| [r07-nrf53-toolchain-005.md](./r07-nrf53-toolchain-005.md) | 工具链命令 | nrf53 | Flash 读写与擦除：SPI 时序与上拉 | nRF5340 工具链命令速查表：SPI 时序与上拉（nRF5340 Dongle · R07-005） |
| [r07-nrf53-toolchain-006.md](./r07-nrf53-toolchain-006.md) | 工具链命令 | nrf53 | EEPROM/NVS 配置存储：掉电配置原子写 | nRF5340 工具链命令速查表：掉电配置原子写（Nordic Thingy:53 · R07-006） |
| [r07-nrf53-toolchain-007.md](./r07-nrf53-toolchain-007.md) | 工具链命令 | nrf53 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | nRF5340 工具链命令速查表：升级状态机与断电恢复（nRF5340 SoC（QKAA） · R07-007） |
| [r07-nrf53-toolchain-008.md](./r07-nrf53-toolchain-008.md) | 工具链命令 | nrf53 | 分区表与启动布局：扇区与分区边界对齐 | nRF5340 工具链命令速查表：扇区与分区边界对齐（nRF5340-DK · R07-008） |
| [r07-nrf53-error-001.md](./r07-nrf53-error-001.md) | 错误码 | nrf53 | 分区表与启动布局：分区标签命名 | nRF5340 错误码速查表：分区标签命名（nRF5340 SoC（QKAA） · R07-001） |
| [r07-nrf53-error-002.md](./r07-nrf53-error-002.md) | 错误码 | nrf53 | 文件系统与掉电一致性：磨损均衡与块分配 | nRF5340 错误码速查表：磨损均衡与块分配（nRF5340-DK · R07-002） |
| [r07-nrf53-error-003.md](./r07-nrf53-error-003.md) | 错误码 | nrf53 | Flash 读写与擦除：容量识别与 0x9F 命令 | nRF5340 错误码速查表：容量识别与 0x9F 命令（nRF5340 Audio DK · R07-003） |
| [r07-nrf53-error-004.md](./r07-nrf53-error-004.md) | 错误码 | nrf53 | EEPROM/NVS 配置存储：配置版本迁移 | nRF5340 错误码速查表：配置版本迁移（nRF5340 Dongle · R07-004） |
| [r07-nrf53-error-005.md](./r07-nrf53-error-005.md) | 错误码 | nrf53 | OTA/DFU/IAP 固件升级：升级前后配置保留 | nRF5340 错误码速查表：升级前后配置保留（Nordic Thingy:53 · R07-005） |
| [r07-nrf53-error-006.md](./r07-nrf53-error-006.md) | 错误码 | nrf53 | 分区表与启动布局：分区容量计算 | nRF5340 错误码速查表：分区容量计算（nRF5340 SoC（QKAA） · R07-006） |
| [r07-nrf53-api-001.md](./r07-nrf53-api-001.md) | API 对照 | nrf53 | Flash 读写与擦除：Flash 寿命与数据保持 | nRF5340 API 对照速查表：Flash 寿命与数据保持（nRF5340-DK · R07-001） |
| [r07-nrf53-api-002.md](./r07-nrf53-api-002.md) | API 对照 | nrf53 | EEPROM/NVS 配置存储：配置区对齐与填充 | nRF5340 API 对照速查表：配置区对齐与填充（nRF5340 Audio DK · R07-002） |
| [r07-nrf53-api-003.md](./r07-nrf53-api-003.md) | API 对照 | nrf53 | OTA/DFU/IAP 固件升级：升级日志与上报 | nRF5340 API 对照速查表：升级日志与上报（nRF5340 Dongle · R07-003） |
| [r07-nrf53-api-004.md](./r07-nrf53-api-004.md) | API 对照 | nrf53 | 分区表与启动布局：FATFS 分区对齐 | nRF5340 API 对照速查表：FATFS 分区对齐（Nordic Thingy:53 · R07-004） |
| [r07-nrf53-api-005.md](./r07-nrf53-api-005.md) | API 对照 | nrf53 | 文件系统与掉电一致性：文件系统日志模式 | nRF5340 API 对照速查表：文件系统日志模式（nRF5340 SoC（QKAA） · R07-005） |
| [r07-nrf53-api-006.md](./r07-nrf53-api-006.md) | API 对照 | nrf53 | Flash 读写与擦除：外部 Flash 供电与去耦 | nRF5340 API 对照速查表：外部 Flash 供电与去耦（nRF5340-DK · R07-006） |
| [r07-nrf53-porting-001.md](./r07-nrf53-porting-001.md) | 移植/验证 | nrf53 | OTA/DFU/IAP 固件升级：密文固件与解密 | nRF5340 移植/验证速查表：从 nRF54L15 迁到 nRF5340——密文固件与解密（nRF54L15 → nRF5340 · R07-001） |
| [r07-nrf53-porting-002.md](./r07-nrf53-porting-002.md) | 移植/验证 | nrf53 | 分区表与启动布局：DTS 分区与链接脚本 | nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——DTS 分区与链接脚本（nRF52 → nRF5340 · R07-002） |
| [r07-nrf53-porting-003.md](./r07-nrf53-porting-003.md) | 移植/验证 | nrf53 | 文件系统与掉电一致性：分区格式化 | nRF5340 移植/验证速查表：从 nRF54L15 迁到 nRF5340——分区格式化（nRF54L15 → nRF5340 · R07-003） |
| [r07-nrf53-porting-004.md](./r07-nrf53-porting-004.md) | 移植/验证 | nrf53 | Flash 读写与擦除：量产烧录与校验 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——量产烧录与校验（ESP32-S3 → nRF5340 · R07-004） |
| [r07-nrf53-porting-005.md](./r07-nrf53-porting-005.md) | 移植/验证 | nrf53 | EEPROM/NVS 配置存储：配置回滚与默认值 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——配置回滚与默认值（ESP32-S3 → nRF5340 · R07-005） |
| [r07-nrf54-pinout-001.md](./r07-nrf54-pinout-001.md) | 引脚映射 | nrf54 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | nRF54L15 引脚映射速查表：SPI NOR 读 JEDEC ID（nRF54L15 DK · R07-001） |
| [r07-nrf54-pinout-002.md](./r07-nrf54-pinout-002.md) | 引脚映射 | nrf54 | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | nRF54L15 引脚映射速查表：外置 EEPROM 页写与写周期（nRF54L15（QFN/USB） · R07-002） |
| [r07-nrf54-pinout-003.md](./r07-nrf54-pinout-003.md) | 引脚映射 | nrf54 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | nRF54H20 引脚映射速查表：A/B 双分区 OTA（nRF54H20 DK · R07-003） |
| [r07-nrf54-pinout-004.md](./r07-nrf54-pinout-004.md) | 引脚映射 | nrf54 | 分区表与启动布局：引导区/Bootloader 偏移与页对齐 | nRF54L15 引脚映射速查表：引导区/Bootloader 偏移与页对齐（nRF54L10 · R07-004） |
| [r07-nrf54-pinout-005.md](./r07-nrf54-pinout-005.md) | 引脚映射 | nrf54 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | nRF54L15 引脚映射速查表：LittleFS 挂载与恢复（Seeed XIAO nRF54L15 · R07-005） |
| [r07-nrf54-pinout-006.md](./r07-nrf54-pinout-006.md) | 引脚映射 | nrf54 | Flash 读写与擦除：QSPI 四线模式与模式位 | nRF54L15 引脚映射速查表：QSPI 四线模式与模式位（nRF54L15 DK · R07-006） |
| [r07-nrf54-pinout-007.md](./r07-nrf54-pinout-007.md) | 引脚映射 | nrf54 | EEPROM/NVS 配置存储：ACK 轮询与超时 | nRF54L15 引脚映射速查表：ACK 轮询与超时（nRF54L15（QFN/USB） · R07-007） |
| [r07-nrf54-pinout-008.md](./r07-nrf54-pinout-008.md) | 引脚映射 | nrf54 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | nRF54H20 引脚映射速查表：OTA 回滚与确认标志（nRF54H20 DK · R07-008） |
| [r07-nrf54-periph-001.md](./r07-nrf54-periph-001.md) | 外设/寄存器 | nrf54 | OTA/DFU/IAP 固件升级：USB DFU 升级 | nRF54L15 外设/寄存器速查表：USB DFU 升级（nRF54L15（QFN/USB） · R07-001） |
| [r07-nrf54-periph-002.md](./r07-nrf54-periph-002.md) | 外设/寄存器 | nrf54 | 分区表与启动布局：MCUboot slot 与启动选择 | nRF54H20 外设/寄存器速查表：MCUboot slot 与启动选择（nRF54H20 DK · R07-002） |
| [r07-nrf54-periph-003.md](./r07-nrf54-periph-003.md) | 外设/寄存器 | nrf54 | 文件系统与掉电一致性：外置 QSPI 只读镜像 | nRF54L15 外设/寄存器速查表：外置 QSPI 只读镜像（nRF54L10 · R07-003） |
| [r07-nrf54-periph-004.md](./r07-nrf54-periph-004.md) | 外设/寄存器 | nrf54 | Flash 读写与擦除：写保护与状态寄存器 | nRF54L15 外设/寄存器速查表：写保护与状态寄存器（Seeed XIAO nRF54L15 · R07-004） |
| [r07-nrf54-periph-005.md](./r07-nrf54-periph-005.md) | 外设/寄存器 | nrf54 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | nRF54L15 外设/寄存器速查表：I2C 地址偏移与 A2-A0（nRF54L15 DK · R07-005） |
| [r07-nrf54-periph-006.md](./r07-nrf54-periph-006.md) | 外设/寄存器 | nrf54 | OTA/DFU/IAP 固件升级：UART IAP 升级 | nRF54L15 外设/寄存器速查表：UART IAP 升级（nRF54L15（QFN/USB） · R07-006） |
| [r07-nrf54-periph-007.md](./r07-nrf54-periph-007.md) | 外设/寄存器 | nrf54 | 分区表与启动布局：A/B 应用分区 | nRF54H20 外设/寄存器速查表：A/B 应用分区（nRF54H20 DK · R07-007） |
| [r07-nrf54-periph-008.md](./r07-nrf54-periph-008.md) | 外设/寄存器 | nrf54 | 文件系统与掉电一致性：外置 QSPI 坏块管理 | nRF54L15 外设/寄存器速查表：外置 QSPI 坏块管理（nRF54L10 · R07-008） |
| [r07-nrf54-wiring-001.md](./r07-nrf54-wiring-001.md) | 模块接线 | nrf54 | 文件系统与掉电一致性：临时文件写后替换 | nRF54H20 模块接线速查表：临时文件写后替换（nRF54H20 DK · R07-001） |
| [r07-nrf54-wiring-002.md](./r07-nrf54-wiring-002.md) | 模块接线 | nrf54 | Flash 读写与擦除：双 Bank 交换与回滚 | nRF54L15 模块接线速查表：双 Bank 交换与回滚（nRF54L10 · R07-002） |
| [r07-nrf54-wiring-003.md](./r07-nrf54-wiring-003.md) | 模块接线 | nrf54 | EEPROM/NVS 配置存储：NVS/Settings 记录与垃圾回收 | nRF54L15 模块接线速查表：NVS/Settings 记录与垃圾回收（Seeed XIAO nRF54L15 · R07-003） |
| [r07-nrf54-wiring-004.md](./r07-nrf54-wiring-004.md) | 模块接线 | nrf54 | OTA/DFU/IAP 固件升级：USB/UART DFU 升级 | nRF54L15 模块接线速查表：USB/UART DFU 升级（nRF54L15 DK · R07-004） |
| [r07-nrf54-toolchain-001.md](./r07-nrf54-toolchain-001.md) | 工具链命令 | nrf54 | EEPROM/NVS 配置存储：配置记录无擦除写入 | nRF54L15 工具链命令速查表：配置记录无擦除写入（nRF54L10 · R07-001） |
| [r07-nrf54-toolchain-002.md](./r07-nrf54-toolchain-002.md) | 工具链命令 | nrf54 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | nRF54L15 工具链命令速查表：Bootloader 自身升级（Seeed XIAO nRF54L15 · R07-002） |
| [r07-nrf54-toolchain-003.md](./r07-nrf54-toolchain-003.md) | 工具链命令 | nrf54 | 分区表与启动布局：参数页双备份 | nRF54L15 工具链命令速查表：参数页双备份（nRF54L15 DK · R07-003） |
| [r07-nrf54-toolchain-004.md](./r07-nrf54-toolchain-004.md) | 工具链命令 | nrf54 | 文件系统与掉电一致性：挂载失败排查 | nRF54L15 工具链命令速查表：挂载失败排查（nRF54L15（QFN/USB） · R07-004） |
| [r07-nrf54-toolchain-005.md](./r07-nrf54-toolchain-005.md) | 工具链命令 | nrf54 | Flash 读写与擦除：SPI 时序与上拉 | nRF54H20 工具链命令速查表：SPI 时序与上拉（nRF54H20 DK · R07-005） |
| [r07-nrf54-toolchain-006.md](./r07-nrf54-toolchain-006.md) | 工具链命令 | nrf54 | EEPROM/NVS 配置存储：掉电配置原子写 | nRF54L15 工具链命令速查表：掉电配置原子写（nRF54L10 · R07-006） |
| [r07-nrf54-error-001.md](./r07-nrf54-error-001.md) | 错误码 | nrf54 | 分区表与启动布局：分区标签命名 | nRF54L15 错误码速查表：分区标签命名（Seeed XIAO nRF54L15 · R07-001） |
| [r07-nrf54-error-002.md](./r07-nrf54-error-002.md) | 错误码 | nrf54 | 文件系统与掉电一致性：磨损均衡与块分配 | nRF54L15 错误码速查表：磨损均衡与块分配（nRF54L15 DK · R07-002） |
| [r07-nrf54-error-003.md](./r07-nrf54-error-003.md) | 错误码 | nrf54 | Flash 读写与擦除：容量识别与 0x9F 命令 | nRF54L15 错误码速查表：容量识别与 0x9F 命令（nRF54L15（QFN/USB） · R07-003） |
| [r07-nrf54-error-004.md](./r07-nrf54-error-004.md) | 错误码 | nrf54 | EEPROM/NVS 配置存储：配置版本迁移 | nRF54H20 错误码速查表：配置版本迁移（nRF54H20 DK · R07-004） |
| [r07-nrf54-error-005.md](./r07-nrf54-error-005.md) | 错误码 | nrf54 | OTA/DFU/IAP 固件升级：升级前后配置保留 | nRF54L15 错误码速查表：升级前后配置保留（nRF54L10 · R07-005） |
| [r07-nrf54-api-001.md](./r07-nrf54-api-001.md) | API 对照 | nrf54 | Flash 读写与擦除：Flash 寿命与数据保持 | nRF54L15 API 对照速查表：Flash 寿命与数据保持（nRF54L15 DK · R07-001） |
| [r07-nrf54-api-002.md](./r07-nrf54-api-002.md) | API 对照 | nrf54 | EEPROM/NVS 配置存储：配置区对齐与填充 | nRF54L15 API 对照速查表：配置区对齐与填充（nRF54L15（QFN/USB） · R07-002） |
| [r07-nrf54-api-003.md](./r07-nrf54-api-003.md) | API 对照 | nrf54 | OTA/DFU/IAP 固件升级：升级日志与上报 | nRF54H20 API 对照速查表：升级日志与上报（nRF54H20 DK · R07-003） |
| [r07-nrf54-api-004.md](./r07-nrf54-api-004.md) | API 对照 | nrf54 | 分区表与启动布局：FATFS 分区对齐 | nRF54L15 API 对照速查表：FATFS 分区对齐（nRF54L10 · R07-004） |
| [r07-nrf54-api-005.md](./r07-nrf54-api-005.md) | API 对照 | nrf54 | 文件系统与掉电一致性：文件系统日志模式 | nRF54L15 API 对照速查表：文件系统日志模式（Seeed XIAO nRF54L15 · R07-005） |
| [r07-nrf54-porting-001.md](./r07-nrf54-porting-001.md) | 移植/验证 | nrf54 | OTA/DFU/IAP 固件升级：密文固件与解密 | nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——密文固件与解密（nRF52 → nRF54L15 · R07-001） |
| [r07-nrf54-porting-002.md](./r07-nrf54-porting-002.md) | 移植/验证 | nrf54 | 分区表与启动布局：DTS 分区与链接脚本 | nRF54H20 移植/验证速查表：从 nRF52 迁到 nRF54H20——DTS 分区与链接脚本（nRF52 → nRF54H20 · R07-002） |
| [r07-nrf54-porting-003.md](./r07-nrf54-porting-003.md) | 移植/验证 | nrf54 | 文件系统与掉电一致性：分区格式化 | nRF54L15 移植/验证速查表：从 STM32F4 迁到 nRF54L15——分区格式化（STM32F4 → nRF54L15 · R07-003） |
| [r07-nrf54-porting-004.md](./r07-nrf54-porting-004.md) | 移植/验证 | nrf54 | Flash 读写与擦除：量产烧录与校验 | nRF54L15 移植/验证速查表：从 ESP32-S3 迁到 nRF54L15——量产烧录与校验（ESP32-S3 → nRF54L15 · R07-004） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 250 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 4 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 50 |
| 音频接口与采集（`i2s-audio`） | 51 |
| 摄像头采集与接口（`camera`） | 51 |
| 显示接口与图形（`display`） | 49 |
| 边缘 AI 推理与加速（`edge-ai`） | 49 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| nrf52 | 130 | 引脚映射 27、外设/寄存器 26、模块接线 13、工具链命令 21、错误码 15、API 对照 15、移植/验证 13 |
| nrf53 | 50 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |
| nrf54 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 4、工具链命令 6、错误码 5、API 对照 5、移植/验证 4 |
| nrf-cross | 30 | 引脚映射 5、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-nrf-cross-pinout-001.md](./r08-nrf-cross-pinout-001.md) | 引脚映射 | nrf-cross | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：SPI 屏片选与 DC 时序（nRF52 ↔ nRF5340 · R08-001） |
| [r08-nrf-cross-pinout-002.md](./r08-nrf-cross-pinout-002.md) | 引脚映射 | nrf-cross | 音频接口与采集：I2S 主从时钟与采样率 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 引脚映射速查表：I2S 主从时钟与采样率（nRF52 ↔ nRF54L15 · R08-002） |
| [r08-nrf-cross-pinout-003.md](./r08-nrf-cross-pinout-003.md) | 引脚映射 | nrf-cross | 摄像头采集与接口：SPI/UART 摄像头模块时序 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 引脚映射速查表：SPI/UART 摄像头模块时序（nRF5340 ↔ nRF54L15 · R08-003） |
| [r08-nrf-cross-pinout-004.md](./r08-nrf-cross-pinout-004.md) | 引脚映射 | nrf-cross | 显示接口与图形：小尺寸 SPI 屏行场同步 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：小尺寸 SPI 屏行场同步（nRF52 ↔ nRF5340 · R08-004） |
| [r08-nrf-cross-pinout-005.md](./r08-nrf-cross-pinout-005.md) | 引脚映射 | nrf-cross | 边缘 AI 推理与加速：TinyML 模型量化 int8 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 引脚映射速查表：TinyML 模型量化 int8（nRF52 ↔ nRF54L15 · R08-005） |
| [r08-nrf-cross-periph-001.md](./r08-nrf-cross-periph-001.md) | 外设/寄存器 | nrf-cross | 摄像头采集与接口：摄像头模块时钟与帧同步 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 外设/寄存器速查表：摄像头模块时钟与帧同步（nRF5340 ↔ nRF54L15 · R08-001） |
| [r08-nrf-cross-periph-002.md](./r08-nrf-cross-periph-002.md) | 外设/寄存器 | nrf-cross | 显示接口与图形：小屏显示输出配置 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：小屏显示输出配置（nRF52 ↔ nRF5340 · R08-002） |
| [r08-nrf-cross-periph-003.md](./r08-nrf-cross-periph-003.md) | 外设/寄存器 | nrf-cross | 边缘 AI 推理与加速：推理时延测量 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：推理时延测量（nRF52 ↔ nRF54L15 · R08-003） |
| [r08-nrf-cross-periph-004.md](./r08-nrf-cross-periph-004.md) | 外设/寄存器 | nrf-cross | SPI/I2C 屏与触摸：字库与位图存储布局 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 外设/寄存器速查表：字库与位图存储布局（nRF5340 ↔ nRF54L15 · R08-004） |
| [r08-nrf-cross-periph-005.md](./r08-nrf-cross-periph-005.md) | 外设/寄存器 | nrf-cross | 音频接口与采集：PDM 数字麦克风抽取 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：PDM 数字麦克风抽取（nRF52 ↔ nRF5340 · R08-005） |
| [r08-nrf-cross-periph-006.md](./r08-nrf-cross-periph-006.md) | 外设/寄存器 | nrf-cross | 摄像头采集与接口：帧缓冲与 DMA 采集 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF52 ↔ nRF54L15 · R08-006） |
| [r08-nrf-cross-wiring-001.md](./r08-nrf-cross-wiring-001.md) | 模块接线 | nrf-cross | 边缘 AI 推理与加速：CPU/TinyML 推理 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理（nRF52 ↔ nRF54L15 · R08-001） |
| [r08-nrf-cross-wiring-002.md](./r08-nrf-cross-wiring-002.md) | 模块接线 | nrf-cross | SPI/I2C 屏与触摸：背光 PWM 调光频率 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 模块接线速查表：背光 PWM 调光频率（nRF5340 ↔ nRF54L15 · R08-002） |
| [r08-nrf-cross-wiring-003.md](./r08-nrf-cross-wiring-003.md) | 模块接线 | nrf-cross | 音频接口与采集：ADC 麦克风采样与偏置 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：ADC 麦克风采样与偏置（nRF52 ↔ nRF5340 · R08-003） |
| [r08-nrf-cross-toolchain-001.md](./r08-nrf-cross-toolchain-001.md) | 工具链命令 | nrf-cross | 音频接口与采集：音频采样率换算 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：音频采样率换算（nRF52 ↔ nRF5340 · R08-001） |
| [r08-nrf-cross-toolchain-002.md](./r08-nrf-cross-toolchain-002.md) | 工具链命令 | nrf-cross | 摄像头采集与接口：摄像头供电与去耦 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 工具链命令速查表：摄像头供电与去耦（nRF52 ↔ nRF54L15 · R08-002） |
| [r08-nrf-cross-toolchain-003.md](./r08-nrf-cross-toolchain-003.md) | 工具链命令 | nrf-cross | 显示接口与图形：显示电源上电时序 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 工具链命令速查表：显示电源上电时序（nRF5340 ↔ nRF54L15 · R08-003） |
| [r08-nrf-cross-toolchain-004.md](./r08-nrf-cross-toolchain-004.md) | 工具链命令 | nrf-cross | 边缘 AI 推理与加速：关键词唤醒 KWS | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：关键词唤醒 KWS（nRF52 ↔ nRF5340 · R08-004） |
| [r08-nrf-cross-toolchain-005.md](./r08-nrf-cross-toolchain-005.md) | 工具链命令 | nrf-cross | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 工具链命令速查表：SPI 屏 DMA 刷新（nRF52 ↔ nRF54L15 · R08-005） |
| [r08-nrf-cross-error-001.md](./r08-nrf-cross-error-001.md) | 错误码 | nrf-cross | 显示接口与图形：窗口叠加与透明色 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：窗口叠加与透明色（nRF5340 ↔ nRF54L15 · R08-001） |
| [r08-nrf-cross-error-002.md](./r08-nrf-cross-error-002.md) | 错误码 | nrf-cross | 边缘 AI 推理与加速：内存带宽与推理 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：内存带宽与推理（nRF52 ↔ nRF5340 · R08-002） |
| [r08-nrf-cross-error-003.md](./r08-nrf-cross-error-003.md) | 错误码 | nrf-cross | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 错误码速查表：RGB565 颜色格式转换（nRF52 ↔ nRF54L15 · R08-003） |
| [r08-nrf-cross-error-004.md](./r08-nrf-cross-error-004.md) | 错误码 | nrf-cross | 音频接口与采集：音频回环测试方法 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：音频回环测试方法（nRF5340 ↔ nRF54L15 · R08-004） |
| [r08-nrf-cross-api-001.md](./r08-nrf-cross-api-001.md) | API 对照 | nrf-cross | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：OLED 对比度与偏压设置（nRF52 ↔ nRF54L15 · R08-001） |
| [r08-nrf-cross-api-002.md](./r08-nrf-cross-api-002.md) | API 对照 | nrf-cross | 音频接口与采集：PDM 增益与高通滤波 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 API 对照速查表：PDM 增益与高通滤波（nRF5340 ↔ nRF54L15 · R08-002） |
| [r08-nrf-cross-api-003.md](./r08-nrf-cross-api-003.md) | API 对照 | nrf-cross | 摄像头采集与接口：摄像头时钟干扰 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：摄像头时钟干扰（nRF52 ↔ nRF5340 · R08-003） |
| [r08-nrf-cross-api-004.md](./r08-nrf-cross-api-004.md) | API 对照 | nrf-cross | 显示接口与图形：图形显示管线 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：图形显示管线（nRF52 ↔ nRF54L15 · R08-004） |
| [r08-nrf-cross-porting-001.md](./r08-nrf-cross-porting-001.md) | 移植/验证 | nrf-cross | 摄像头采集与接口：摄像头待机功耗 | nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——摄像头待机功耗（R08-001） |
| [r08-nrf-cross-porting-002.md](./r08-nrf-cross-porting-002.md) | 移植/验证 | nrf-cross | 显示接口与图形：显示撕裂与刷新同步 | nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——显示撕裂与刷新同步（R08-002） |
| [r08-nrf-cross-porting-003.md](./r08-nrf-cross-porting-003.md) | 移植/验证 | nrf-cross | 边缘 AI 推理与加速：边缘模型存储与加载 | nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——边缘模型存储与加载（R08-003） |
| [r08-nrf52-pinout-001.md](./r08-nrf52-pinout-001.md) | 引脚映射 | nrf52 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | nRF52 引脚映射速查表：SPI 屏片选与 DC 时序（nRF52840-DK · R08-001） |
| [r08-nrf52-pinout-002.md](./r08-nrf52-pinout-002.md) | 引脚映射 | nrf52 | 音频接口与采集：I2S 主从时钟与采样率 | nRF52 引脚映射速查表：I2S 主从时钟与采样率（nRF52840 Dongle · R08-002） |
| [r08-nrf52-pinout-003.md](./r08-nrf52-pinout-003.md) | 引脚映射 | nrf52 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | nRF52 引脚映射速查表：SPI/UART 摄像头模块时序（nRF52832-DK · R08-003） |
| [r08-nrf52-pinout-004.md](./r08-nrf52-pinout-004.md) | 引脚映射 | nrf52 | 显示接口与图形：小尺寸 SPI 屏行场同步 | nRF52 引脚映射速查表：小尺寸 SPI 屏行场同步（nRF52833-DK · R08-004） |
| [r08-nrf52-pinout-005.md](./r08-nrf52-pinout-005.md) | 引脚映射 | nrf52 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | nRF52 引脚映射速查表：TinyML 模型量化 int8（Seeed XIAO nRF52840 · R08-005） |
| [r08-nrf52-pinout-006.md](./r08-nrf52-pinout-006.md) | 引脚映射 | nrf52 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | nRF52 引脚映射速查表：SPI 时钟频率与刷新率（Adafruit Feather nRF52840 · R08-006） |
| [r08-nrf52-pinout-007.md](./r08-nrf52-pinout-007.md) | 引脚映射 | nrf52 | 音频接口与采集：I2S 位深与帧格式 | nRF52 引脚映射速查表：I2S 位深与帧格式（nRF52840-DK · R08-007） |
| [r08-nrf52-pinout-008.md](./r08-nrf52-pinout-008.md) | 引脚映射 | nrf52 | 摄像头采集与接口：摄像头串口链路 通道与速率 | nRF52 引脚映射速查表：摄像头串口链路 通道与速率（nRF52840 Dongle · R08-008） |
| [r08-nrf52-pinout-009.md](./r08-nrf52-pinout-009.md) | 引脚映射 | nrf52 | 显示接口与图形：SPI 屏初始化与通道核对 | nRF52 引脚映射速查表：SPI 屏初始化与通道核对（nRF52832-DK · R08-009） |
| [r08-nrf52-pinout-010.md](./r08-nrf52-pinout-010.md) | 引脚映射 | nrf52 | 边缘 AI 推理与加速：模型算子与内存规划 | nRF52 引脚映射速查表：模型算子与内存规划（nRF52833-DK · R08-010） |
| [r08-nrf52-pinout-011.md](./r08-nrf52-pinout-011.md) | 引脚映射 | nrf52 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | nRF52 引脚映射速查表：I2C OLED 地址与页刷新（Seeed XIAO nRF52840 · R08-011） |
| [r08-nrf52-pinout-012.md](./r08-nrf52-pinout-012.md) | 引脚映射 | nrf52 | 音频接口与采集：I2S DMA 循环缓冲 | nRF52 引脚映射速查表：I2S DMA 循环缓冲（Adafruit Feather nRF52840 · R08-012） |
| [r08-nrf52-pinout-013.md](./r08-nrf52-pinout-013.md) | 引脚映射 | nrf52 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | nRF52 引脚映射速查表：摄像头 I2C 配置寄存器（nRF52840-DK · R08-013） |
| [r08-nrf52-pinout-014.md](./r08-nrf52-pinout-014.md) | 引脚映射 | nrf52 | 显示接口与图形：SPI 屏与排线 | nRF52 引脚映射速查表：SPI 屏与排线（nRF52840 Dongle · R08-014） |
| [r08-nrf52-pinout-015.md](./r08-nrf52-pinout-015.md) | 引脚映射 | nrf52 | 边缘 AI 推理与加速：Tensor Arena 大小估算 | nRF52 引脚映射速查表：Tensor Arena 大小估算（nRF52832-DK · R08-015） |
| [r08-nrf52-pinout-016.md](./r08-nrf52-pinout-016.md) | 引脚映射 | nrf52 | SPI/I2C 屏与触摸：字库与位图存储布局 | nRF52 引脚映射速查表：字库与位图存储布局（nRF52833-DK · R08-016） |
| [r08-nrf52-pinout-017.md](./r08-nrf52-pinout-017.md) | 引脚映射 | nrf52 | 音频接口与采集：PDM 数字麦克风抽取 | nRF52 引脚映射速查表：PDM 数字麦克风抽取（Seeed XIAO nRF52840 · R08-017） |
| [r08-nrf52-pinout-018.md](./r08-nrf52-pinout-018.md) | 引脚映射 | nrf52 | 摄像头采集与接口：摄像头模块时钟与帧同步 | nRF52 引脚映射速查表：摄像头模块时钟与帧同步（Adafruit Feather nRF52840 · R08-018） |
| [r08-nrf52-pinout-019.md](./r08-nrf52-pinout-019.md) | 引脚映射 | nrf52 | 显示接口与图形：小屏显示输出配置 | nRF52 引脚映射速查表：小屏显示输出配置（nRF52840-DK · R08-019） |
| [r08-nrf52-pinout-020.md](./r08-nrf52-pinout-020.md) | 引脚映射 | nrf52 | 边缘 AI 推理与加速：推理时延测量 | nRF52 引脚映射速查表：推理时延测量（nRF52840 Dongle · R08-020） |
| [r08-nrf52-pinout-021.md](./r08-nrf52-pinout-021.md) | 引脚映射 | nrf52 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | nRF52 引脚映射速查表：LVGL 缓冲与刷新区域（nRF52832-DK · R08-021） |
| [r08-nrf52-pinout-022.md](./r08-nrf52-pinout-022.md) | 引脚映射 | nrf52 | 音频接口与采集：I2S 与 I2S 接口差异 | nRF52 引脚映射速查表：I2S 与 I2S 接口差异（nRF52833-DK · R08-022） |
| [r08-nrf52-pinout-023.md](./r08-nrf52-pinout-023.md) | 引脚映射 | nrf52 | 摄像头采集与接口：帧缓冲与 DMA 采集 | nRF52 引脚映射速查表：帧缓冲与 DMA 采集（Seeed XIAO nRF52840 · R08-023） |
| [r08-nrf52-pinout-024.md](./r08-nrf52-pinout-024.md) | 引脚映射 | nrf52 | 显示接口与图形：显示图层与窗口裁剪 | nRF52 引脚映射速查表：显示图层与窗口裁剪（Adafruit Feather nRF52840 · R08-024） |
| [r08-nrf52-pinout-025.md](./r08-nrf52-pinout-025.md) | 引脚映射 | nrf52 | 边缘 AI 推理与加速：摄像头推理流水线 | nRF52 引脚映射速查表：摄像头推理流水线（nRF52840-DK · R08-025） |
| [r08-nrf52-pinout-026.md](./r08-nrf52-pinout-026.md) | 引脚映射 | nrf52 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | nRF52 引脚映射速查表：触摸 I2C 读取与坐标校准（nRF52840 Dongle · R08-026） |
| [r08-nrf52-pinout-027.md](./r08-nrf52-pinout-027.md) | 引脚映射 | nrf52 | 音频接口与采集：PWM 音频与低通滤波 | nRF52 引脚映射速查表：PWM 音频与低通滤波（nRF52832-DK · R08-027） |
| [r08-nrf52-periph-001.md](./r08-nrf52-periph-001.md) | 外设/寄存器 | nrf52 | 摄像头采集与接口：摄像头模块时钟与帧同步 | nRF52 外设/寄存器速查表：摄像头模块时钟与帧同步（nRF52840 Dongle · R08-001） |
| [r08-nrf52-periph-002.md](./r08-nrf52-periph-002.md) | 外设/寄存器 | nrf52 | 显示接口与图形：小屏显示输出配置 | nRF52 外设/寄存器速查表：小屏显示输出配置（nRF52832-DK · R08-002） |
| [r08-nrf52-periph-003.md](./r08-nrf52-periph-003.md) | 外设/寄存器 | nrf52 | 边缘 AI 推理与加速：推理时延测量 | nRF52 外设/寄存器速查表：推理时延测量（nRF52833-DK · R08-003） |
| [r08-nrf52-periph-004.md](./r08-nrf52-periph-004.md) | 外设/寄存器 | nrf52 | SPI/I2C 屏与触摸：字库与位图存储布局 | nRF52 外设/寄存器速查表：字库与位图存储布局（Seeed XIAO nRF52840 · R08-004） |
| [r08-nrf52-periph-005.md](./r08-nrf52-periph-005.md) | 外设/寄存器 | nrf52 | 音频接口与采集：PDM 数字麦克风抽取 | nRF52 外设/寄存器速查表：PDM 数字麦克风抽取（Adafruit Feather nRF52840 · R08-005） |
| [r08-nrf52-periph-006.md](./r08-nrf52-periph-006.md) | 外设/寄存器 | nrf52 | 摄像头采集与接口：帧缓冲与 DMA 采集 | nRF52 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF52840-DK · R08-006） |
| [r08-nrf52-periph-007.md](./r08-nrf52-periph-007.md) | 外设/寄存器 | nrf52 | 显示接口与图形：显示图层与窗口裁剪 | nRF52 外设/寄存器速查表：显示图层与窗口裁剪（nRF52840 Dongle · R08-007） |
| [r08-nrf52-periph-008.md](./r08-nrf52-periph-008.md) | 外设/寄存器 | nrf52 | 边缘 AI 推理与加速：摄像头推理流水线 | nRF52 外设/寄存器速查表：摄像头推理流水线（nRF52832-DK · R08-008） |
| [r08-nrf52-periph-009.md](./r08-nrf52-periph-009.md) | 外设/寄存器 | nrf52 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | nRF52 外设/寄存器速查表：LVGL 缓冲与刷新区域（nRF52833-DK · R08-009） |
| [r08-nrf52-periph-010.md](./r08-nrf52-periph-010.md) | 外设/寄存器 | nrf52 | 音频接口与采集：I2S 与 I2S 接口差异 | nRF52 外设/寄存器速查表：I2S 与 I2S 接口差异（Seeed XIAO nRF52840 · R08-010） |
| [r08-nrf52-periph-011.md](./r08-nrf52-periph-011.md) | 外设/寄存器 | nrf52 | 摄像头采集与接口：JPEG 帧获取与解码 | nRF52 外设/寄存器速查表：JPEG 帧获取与解码（Adafruit Feather nRF52840 · R08-011） |
| [r08-nrf52-periph-012.md](./r08-nrf52-periph-012.md) | 外设/寄存器 | nrf52 | 显示接口与图形：DMA/CPU 图形填充 | nRF52 外设/寄存器速查表：DMA/CPU 图形填充（nRF52840-DK · R08-012） |
| [r08-nrf52-periph-013.md](./r08-nrf52-periph-013.md) | 外设/寄存器 | nrf52 | 边缘 AI 推理与加速：TinyML 算子适配 | nRF52 外设/寄存器速查表：TinyML 算子适配（nRF52840 Dongle · R08-013） |
| [r08-nrf52-periph-014.md](./r08-nrf52-periph-014.md) | 外设/寄存器 | nrf52 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | nRF52 外设/寄存器速查表：触摸 I2C 读取与坐标校准（nRF52832-DK · R08-014） |
| [r08-nrf52-periph-015.md](./r08-nrf52-periph-015.md) | 外设/寄存器 | nrf52 | 音频接口与采集：PWM 音频与低通滤波 | nRF52 外设/寄存器速查表：PWM 音频与低通滤波（nRF52833-DK · R08-015） |
| [r08-nrf52-periph-016.md](./r08-nrf52-periph-016.md) | 外设/寄存器 | nrf52 | 摄像头采集与接口：自动曝光与白平衡 | nRF52 外设/寄存器速查表：自动曝光与白平衡（Seeed XIAO nRF52840 · R08-016） |
| [r08-nrf52-periph-017.md](./r08-nrf52-periph-017.md) | 外设/寄存器 | nrf52 | 显示接口与图形：帧缓冲双缓冲与撕裂 | nRF52 外设/寄存器速查表：帧缓冲双缓冲与撕裂（Adafruit Feather nRF52840 · R08-017） |
| [r08-nrf52-periph-018.md](./r08-nrf52-periph-018.md) | 外设/寄存器 | nrf52 | 边缘 AI 推理与加速：CPU/TinyML 推理 | nRF52 外设/寄存器速查表：CPU/TinyML 推理（nRF52840-DK · R08-018） |
| [r08-nrf52-periph-019.md](./r08-nrf52-periph-019.md) | 外设/寄存器 | nrf52 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | nRF52 外设/寄存器速查表：背光 PWM 调光频率（nRF52840 Dongle · R08-019） |
| [r08-nrf52-periph-020.md](./r08-nrf52-periph-020.md) | 外设/寄存器 | nrf52 | 音频接口与采集：ADC 麦克风采样与偏置 | nRF52 外设/寄存器速查表：ADC 麦克风采样与偏置（nRF52832-DK · R08-020） |
| [r08-nrf52-periph-021.md](./r08-nrf52-periph-021.md) | 外设/寄存器 | nrf52 | 摄像头采集与接口：摄像头分辨率与帧率 | nRF52 外设/寄存器速查表：摄像头分辨率与帧率（nRF52833-DK · R08-021） |
| [r08-nrf52-periph-022.md](./r08-nrf52-periph-022.md) | 外设/寄存器 | nrf52 | 显示接口与图形：SPI 时钟与刷新率 | nRF52 外设/寄存器速查表：SPI 时钟与刷新率（Seeed XIAO nRF52840 · R08-022） |
| [r08-nrf52-periph-023.md](./r08-nrf52-periph-023.md) | 外设/寄存器 | nrf52 | 边缘 AI 推理与加速：模型转换与校准集 | nRF52 外设/寄存器速查表：模型转换与校准集（Adafruit Feather nRF52840 · R08-023） |
| [r08-nrf52-periph-024.md](./r08-nrf52-periph-024.md) | 外设/寄存器 | nrf52 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | nRF52 外设/寄存器速查表：SPI 屏初始化序列（nRF52840-DK · R08-024） |
| [r08-nrf52-periph-025.md](./r08-nrf52-periph-025.md) | 外设/寄存器 | nrf52 | 音频接口与采集：DAC 与功放使能时序 | nRF52 外设/寄存器速查表：DAC 与功放使能时序（nRF52840 Dongle · R08-025） |
| [r08-nrf52-periph-026.md](./r08-nrf52-periph-026.md) | 外设/寄存器 | nrf52 | 摄像头采集与接口：镜头对焦与 IR-CUT | nRF52 外设/寄存器速查表：镜头对焦与 IR-CUT（nRF52832-DK · R08-026） |
| [r08-nrf52-wiring-001.md](./r08-nrf52-wiring-001.md) | 模块接线 | nrf52 | 边缘 AI 推理与加速：CPU/TinyML 推理 | nRF52 模块接线速查表：CPU/TinyML 推理（nRF52832-DK · R08-001） |
| [r08-nrf52-wiring-002.md](./r08-nrf52-wiring-002.md) | 模块接线 | nrf52 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | nRF52 模块接线速查表：背光 PWM 调光频率（nRF52833-DK · R08-002） |
| [r08-nrf52-wiring-003.md](./r08-nrf52-wiring-003.md) | 模块接线 | nrf52 | 音频接口与采集：ADC 麦克风采样与偏置 | nRF52 模块接线速查表：ADC 麦克风采样与偏置（Seeed XIAO nRF52840 · R08-003） |
| [r08-nrf52-wiring-004.md](./r08-nrf52-wiring-004.md) | 模块接线 | nrf52 | 摄像头采集与接口：自动曝光与白平衡 | nRF52 模块接线速查表：自动曝光与白平衡（Adafruit Feather nRF52840 · R08-004） |
| [r08-nrf52-wiring-005.md](./r08-nrf52-wiring-005.md) | 模块接线 | nrf52 | 显示接口与图形：帧缓冲双缓冲与撕裂 | nRF52 模块接线速查表：帧缓冲双缓冲与撕裂（nRF52840-DK · R08-005） |
| [r08-nrf52-wiring-006.md](./r08-nrf52-wiring-006.md) | 模块接线 | nrf52 | 边缘 AI 推理与加速：模型转换与校准集 | nRF52 模块接线速查表：模型转换与校准集（nRF52840 Dongle · R08-006） |
| [r08-nrf52-wiring-007.md](./r08-nrf52-wiring-007.md) | 模块接线 | nrf52 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | nRF52 模块接线速查表：SPI 屏初始化序列（nRF52832-DK · R08-007） |
| [r08-nrf52-wiring-008.md](./r08-nrf52-wiring-008.md) | 模块接线 | nrf52 | 音频接口与采集：DAC 与功放使能时序 | nRF52 模块接线速查表：DAC 与功放使能时序（nRF52833-DK · R08-008） |
| [r08-nrf52-wiring-009.md](./r08-nrf52-wiring-009.md) | 模块接线 | nrf52 | 摄像头采集与接口：摄像头分辨率与帧率 | nRF52 模块接线速查表：摄像头分辨率与帧率（Seeed XIAO nRF52840 · R08-009） |
| [r08-nrf52-wiring-010.md](./r08-nrf52-wiring-010.md) | 模块接线 | nrf52 | 显示接口与图形：SPI 时钟与刷新率 | nRF52 模块接线速查表：SPI 时钟与刷新率（Adafruit Feather nRF52840 · R08-010） |
| [r08-nrf52-wiring-011.md](./r08-nrf52-wiring-011.md) | 模块接线 | nrf52 | 边缘 AI 推理与加速：NMS 后处理 | nRF52 模块接线速查表：NMS 后处理（nRF52840-DK · R08-011） |
| [r08-nrf52-wiring-012.md](./r08-nrf52-wiring-012.md) | 模块接线 | nrf52 | SPI/I2C 屏与触摸：局部刷新与全屏刷新取舍 | nRF52 模块接线速查表：局部刷新与全屏刷新取舍（nRF52840 Dongle · R08-012） |
| [r08-nrf52-wiring-013.md](./r08-nrf52-wiring-013.md) | 模块接线 | nrf52 | 音频接口与采集：D 类功放底噪与布局 | nRF52 模块接线速查表：D 类功放底噪与布局（nRF52832-DK · R08-013） |
| [r08-nrf52-toolchain-001.md](./r08-nrf52-toolchain-001.md) | 工具链命令 | nrf52 | 音频接口与采集：音频采样率换算 | nRF52 工具链命令速查表：音频采样率换算（nRF52833-DK · R08-001） |
| [r08-nrf52-toolchain-002.md](./r08-nrf52-toolchain-002.md) | 工具链命令 | nrf52 | 摄像头采集与接口：摄像头供电与去耦 | nRF52 工具链命令速查表：摄像头供电与去耦（Seeed XIAO nRF52840 · R08-002） |
| [r08-nrf52-toolchain-003.md](./r08-nrf52-toolchain-003.md) | 工具链命令 | nrf52 | 显示接口与图形：显示电源上电时序 | nRF52 工具链命令速查表：显示电源上电时序（Adafruit Feather nRF52840 · R08-003） |
| [r08-nrf52-toolchain-004.md](./r08-nrf52-toolchain-004.md) | 工具链命令 | nrf52 | 边缘 AI 推理与加速：关键词唤醒 KWS | nRF52 工具链命令速查表：关键词唤醒 KWS（nRF52840-DK · R08-004） |
| [r08-nrf52-toolchain-005.md](./r08-nrf52-toolchain-005.md) | 工具链命令 | nrf52 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | nRF52 工具链命令速查表：SPI 屏 DMA 刷新（nRF52840 Dongle · R08-005） |
| [r08-nrf52-toolchain-006.md](./r08-nrf52-toolchain-006.md) | 工具链命令 | nrf52 | 音频接口与采集：音频缓冲欠载处理 | nRF52 工具链命令速查表：音频缓冲欠载处理（nRF52832-DK · R08-006） |
| [r08-nrf52-toolchain-007.md](./r08-nrf52-toolchain-007.md) | 工具链命令 | nrf52 | 摄像头采集与接口：排线长度与信号完整性 | nRF52 工具链命令速查表：排线长度与信号完整性（nRF52833-DK · R08-007） |
| [r08-nrf52-toolchain-008.md](./r08-nrf52-toolchain-008.md) | 工具链命令 | nrf52 | 显示接口与图形：屏初始化命令序列 | nRF52 工具链命令速查表：屏初始化命令序列（Seeed XIAO nRF52840 · R08-008） |
| [r08-nrf52-toolchain-009.md](./r08-nrf52-toolchain-009.md) | 工具链命令 | nrf52 | 边缘 AI 推理与加速：视觉唤醒词 | nRF52 工具链命令速查表：视觉唤醒词（Adafruit Feather nRF52840 · R08-009） |
| [r08-nrf52-toolchain-010.md](./r08-nrf52-toolchain-010.md) | 工具链命令 | nrf52 | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | nRF52 工具链命令速查表：显示屏排线与电平匹配（nRF52840-DK · R08-010） |
| [r08-nrf52-toolchain-011.md](./r08-nrf52-toolchain-011.md) | 工具链命令 | nrf52 | 音频接口与采集：音量调节与限幅 | nRF52 工具链命令速查表：音量调节与限幅（nRF52840 Dongle · R08-011） |
| [r08-nrf52-toolchain-012.md](./r08-nrf52-toolchain-012.md) | 工具链命令 | nrf52 | 摄像头采集与接口：串口/SPI 帧协议解析 | nRF52 工具链命令速查表：串口/SPI 帧协议解析（nRF52832-DK · R08-012） |
| [r08-nrf52-toolchain-013.md](./r08-nrf52-toolchain-013.md) | 工具链命令 | nrf52 | 显示接口与图形：显示旋转与镜像 | nRF52 工具链命令速查表：显示旋转与镜像（nRF52833-DK · R08-013） |
| [r08-nrf52-toolchain-014.md](./r08-nrf52-toolchain-014.md) | 工具链命令 | nrf52 | 边缘 AI 推理与加速：模型剪枝与蒸馏 | nRF52 工具链命令速查表：模型剪枝与蒸馏（Seeed XIAO nRF52840 · R08-014） |
| [r08-nrf52-toolchain-015.md](./r08-nrf52-toolchain-015.md) | 工具链命令 | nrf52 | SPI/I2C 屏与触摸：屏幕供电与去耦 | nRF52 工具链命令速查表：屏幕供电与去耦（Adafruit Feather nRF52840 · R08-015） |
| [r08-nrf52-toolchain-016.md](./r08-nrf52-toolchain-016.md) | 工具链命令 | nrf52 | 音频接口与采集：音频回环测试方法 | nRF52 工具链命令速查表：音频回环测试方法（nRF52840-DK · R08-016） |
| [r08-nrf52-toolchain-017.md](./r08-nrf52-toolchain-017.md) | 工具链命令 | nrf52 | 摄像头采集与接口：摄像头帧丢弃排查 | nRF52 工具链命令速查表：摄像头帧丢弃排查（nRF52840 Dongle · R08-017） |
| [r08-nrf52-toolchain-018.md](./r08-nrf52-toolchain-018.md) | 工具链命令 | nrf52 | 显示接口与图形：窗口叠加与透明色 | nRF52 工具链命令速查表：窗口叠加与透明色（nRF52832-DK · R08-018） |
| [r08-nrf52-toolchain-019.md](./r08-nrf52-toolchain-019.md) | 工具链命令 | nrf52 | 边缘 AI 推理与加速：内存带宽与推理 | nRF52 工具链命令速查表：内存带宽与推理（nRF52833-DK · R08-019） |
| [r08-nrf52-toolchain-020.md](./r08-nrf52-toolchain-020.md) | 工具链命令 | nrf52 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | nRF52 工具链命令速查表：RGB565 颜色格式转换（Seeed XIAO nRF52840 · R08-020） |
| [r08-nrf52-toolchain-021.md](./r08-nrf52-toolchain-021.md) | 工具链命令 | nrf52 | 音频接口与采集：I2S 引脚复用核对 | nRF52 工具链命令速查表：I2S 引脚复用核对（Adafruit Feather nRF52840 · R08-021） |
| [r08-nrf52-error-001.md](./r08-nrf52-error-001.md) | 错误码 | nrf52 | 显示接口与图形：窗口叠加与透明色 | nRF52 错误码速查表：窗口叠加与透明色（Seeed XIAO nRF52840 · R08-001） |
| [r08-nrf52-error-002.md](./r08-nrf52-error-002.md) | 错误码 | nrf52 | 边缘 AI 推理与加速：内存带宽与推理 | nRF52 错误码速查表：内存带宽与推理（Adafruit Feather nRF52840 · R08-002） |
| [r08-nrf52-error-003.md](./r08-nrf52-error-003.md) | 错误码 | nrf52 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | nRF52 错误码速查表：RGB565 颜色格式转换（nRF52840-DK · R08-003） |
| [r08-nrf52-error-004.md](./r08-nrf52-error-004.md) | 错误码 | nrf52 | 音频接口与采集：音频回环测试方法 | nRF52 错误码速查表：音频回环测试方法（nRF52840 Dongle · R08-004） |
| [r08-nrf52-error-005.md](./r08-nrf52-error-005.md) | 错误码 | nrf52 | 摄像头采集与接口：摄像头帧丢弃排查 | nRF52 错误码速查表：摄像头帧丢弃排查（nRF52832-DK · R08-005） |
| [r08-nrf52-error-006.md](./r08-nrf52-error-006.md) | 错误码 | nrf52 | 显示接口与图形：显示色彩格式与色深 | nRF52 错误码速查表：显示色彩格式与色深（nRF52833-DK · R08-006） |
| [r08-nrf52-error-007.md](./r08-nrf52-error-007.md) | 错误码 | nrf52 | 边缘 AI 推理与加速：双缓冲采集推理 | nRF52 错误码速查表：双缓冲采集推理（Seeed XIAO nRF52840 · R08-007） |
| [r08-nrf52-error-008.md](./r08-nrf52-error-008.md) | 错误码 | nrf52 | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | nRF52 错误码速查表：SPI 屏双缓冲与撕裂（Adafruit Feather nRF52840 · R08-008） |
| [r08-nrf52-error-009.md](./r08-nrf52-error-009.md) | 错误码 | nrf52 | 音频接口与采集：I2S 引脚复用核对 | nRF52 错误码速查表：I2S 引脚复用核对（nRF52840-DK · R08-009） |
| [r08-nrf52-error-010.md](./r08-nrf52-error-010.md) | 错误码 | nrf52 | 摄像头采集与接口：图像旋转与裁剪 | nRF52 错误码速查表：图像旋转与裁剪（nRF52840 Dongle · R08-010） |
| [r08-nrf52-error-011.md](./r08-nrf52-error-011.md) | 错误码 | nrf52 | 显示接口与图形：帧缓冲内存预算 | nRF52 错误码速查表：帧缓冲内存预算（nRF52832-DK · R08-011） |
| [r08-nrf52-error-012.md](./r08-nrf52-error-012.md) | 错误码 | nrf52 | 边缘 AI 推理与加速：模型版本与校验 | nRF52 错误码速查表：模型版本与校验（nRF52833-DK · R08-012） |
| [r08-nrf52-error-013.md](./r08-nrf52-error-013.md) | 错误码 | nrf52 | SPI/I2C 屏与触摸：触摸中断与去抖 | nRF52 错误码速查表：触摸中断与去抖（Seeed XIAO nRF52840 · R08-013） |
| [r08-nrf52-error-014.md](./r08-nrf52-error-014.md) | 错误码 | nrf52 | 音频接口与采集：MCLK/BCLK 时钟配置 | nRF52 错误码速查表：MCLK/BCLK 时钟配置（Adafruit Feather nRF52840 · R08-014） |
| [r08-nrf52-error-015.md](./r08-nrf52-error-015.md) | 错误码 | nrf52 | 摄像头采集与接口：摄像头多路复用 | nRF52 错误码速查表：摄像头多路复用（nRF52840-DK · R08-015） |
| [r08-nrf52-api-001.md](./r08-nrf52-api-001.md) | API 对照 | nrf52 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | nRF52 API 对照速查表：OLED 对比度与偏压设置（Adafruit Feather nRF52840 · R08-001） |
| [r08-nrf52-api-002.md](./r08-nrf52-api-002.md) | API 对照 | nrf52 | 音频接口与采集：PDM 增益与高通滤波 | nRF52 API 对照速查表：PDM 增益与高通滤波（nRF52840-DK · R08-002） |
| [r08-nrf52-api-003.md](./r08-nrf52-api-003.md) | API 对照 | nrf52 | 摄像头采集与接口：摄像头时钟干扰 | nRF52 API 对照速查表：摄像头时钟干扰（nRF52840 Dongle · R08-003） |
| [r08-nrf52-api-004.md](./r08-nrf52-api-004.md) | API 对照 | nrf52 | 显示接口与图形：图形显示管线 | nRF52 API 对照速查表：图形显示管线（nRF52832-DK · R08-004） |
| [r08-nrf52-api-005.md](./r08-nrf52-api-005.md) | API 对照 | nrf52 | 边缘 AI 推理与加速：推理功耗与散热 | nRF52 API 对照速查表：推理功耗与散热（nRF52833-DK · R08-005） |
| [r08-nrf52-api-006.md](./r08-nrf52-api-006.md) | API 对照 | nrf52 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | nRF52 API 对照速查表：TFT 复位与上电时序（Seeed XIAO nRF52840 · R08-006） |
| [r08-nrf52-api-007.md](./r08-nrf52-api-007.md) | API 对照 | nrf52 | 音频接口与采集：麦克风偏置与隔直电容 | nRF52 API 对照速查表：麦克风偏置与隔直电容（Adafruit Feather nRF52840 · R08-007） |
| [r08-nrf52-api-008.md](./r08-nrf52-api-008.md) | API 对照 | nrf52 | 摄像头采集与接口：图像格式 RGB/YUV | nRF52 API 对照速查表：图像格式 RGB/YUV（nRF52840-DK · R08-008） |
| [r08-nrf52-api-009.md](./r08-nrf52-api-009.md) | API 对照 | nrf52 | 显示接口与图形：显示图案与刷新调试 | nRF52 API 对照速查表：显示图案与刷新调试（nRF52840 Dongle · R08-009） |
| [r08-nrf52-api-010.md](./r08-nrf52-api-010.md) | API 对照 | nrf52 | 边缘 AI 推理与加速：量化误差评估 | nRF52 API 对照速查表：量化误差评估（nRF52832-DK · R08-010） |
| [r08-nrf52-api-011.md](./r08-nrf52-api-011.md) | API 对照 | nrf52 | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | nRF52 API 对照速查表：SPI 屏窗口裁剪（nRF52833-DK · R08-011） |
| [r08-nrf52-api-012.md](./r08-nrf52-api-012.md) | API 对照 | nrf52 | 音频接口与采集：扬声器功率与阻抗匹配 | nRF52 API 对照速查表：扬声器功率与阻抗匹配（Seeed XIAO nRF52840 · R08-012） |
| [r08-nrf52-api-013.md](./r08-nrf52-api-013.md) | API 对照 | nrf52 | 摄像头采集与接口：低照度与补光 | nRF52 API 对照速查表：低照度与补光（Adafruit Feather nRF52840 · R08-013） |
| [r08-nrf52-api-014.md](./r08-nrf52-api-014.md) | API 对照 | nrf52 | 显示接口与图形：SPI 屏排线与 EMC | nRF52 API 对照速查表：SPI 屏排线与 EMC（nRF52840-DK · R08-014） |
| [r08-nrf52-api-015.md](./r08-nrf52-api-015.md) | API 对照 | nrf52 | 边缘 AI 推理与加速：推理批处理与并发 | nRF52 API 对照速查表：推理批处理与并发（nRF52840 Dongle · R08-015） |
| [r08-nrf52-porting-001.md](./r08-nrf52-porting-001.md) | 移植/验证 | nrf52 | 摄像头采集与接口：摄像头待机功耗 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——摄像头待机功耗（ESP32-S3 → nRF52 · R08-001） |
| [r08-nrf52-porting-002.md](./r08-nrf52-porting-002.md) | 移植/验证 | nrf52 | 显示接口与图形：显示撕裂与刷新同步 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——显示撕裂与刷新同步（nRF54L15 → nRF52 · R08-002） |
| [r08-nrf52-porting-003.md](./r08-nrf52-porting-003.md) | 移植/验证 | nrf52 | 边缘 AI 推理与加速：边缘模型存储与加载 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——边缘模型存储与加载（STM32F4 → nRF52 · R08-003） |
| [r08-nrf52-porting-004.md](./r08-nrf52-porting-004.md) | 移植/验证 | nrf52 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——低功耗显示刷新策略（ESP32-S3 → nRF52 · R08-004） |
| [r08-nrf52-porting-005.md](./r08-nrf52-porting-005.md) | 移植/验证 | nrf52 | 音频接口与采集：音频 THD 测量 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——音频 THD 测量（nRF5340 → nRF52 · R08-005） |
| [r08-nrf52-porting-006.md](./r08-nrf52-porting-006.md) | 移植/验证 | nrf52 | 摄像头采集与接口：图像校验与坏帧 | nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——图像校验与坏帧（ESP32-S3 → nRF52 · R08-006） |
| [r08-nrf52-porting-007.md](./r08-nrf52-porting-007.md) | 移植/验证 | nrf52 | 显示接口与图形：屏初始化参数读取 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——屏初始化参数读取（nRF5340 → nRF52 · R08-007） |
| [r08-nrf52-porting-008.md](./r08-nrf52-porting-008.md) | 移植/验证 | nrf52 | 边缘 AI 推理与加速：外部推理模块调用 | nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——外部推理模块调用（STM32F4 → nRF52 · R08-008） |
| [r08-nrf52-porting-009.md](./r08-nrf52-porting-009.md) | 移植/验证 | nrf52 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——显示内容 CRC 校验（nRF5340 → nRF52 · R08-009） |
| [r08-nrf52-porting-010.md](./r08-nrf52-porting-010.md) | 移植/验证 | nrf52 | 音频接口与采集：音频 DMA 半传输中断 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——音频 DMA 半传输中断（nRF5340 → nRF52 · R08-010） |
| [r08-nrf52-porting-011.md](./r08-nrf52-porting-011.md) | 移植/验证 | nrf52 | 摄像头采集与接口：双摄像头切换 | nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——双摄像头切换（nRF5340 → nRF52 · R08-011） |
| [r08-nrf52-porting-012.md](./r08-nrf52-porting-012.md) | 移植/验证 | nrf52 | 显示接口与图形：屏 ID 与初始化识别 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——屏 ID 与初始化识别（nRF54L15 → nRF52 · R08-012） |
| [r08-nrf52-porting-013.md](./r08-nrf52-porting-013.md) | 移植/验证 | nrf52 | 边缘 AI 推理与加速：推理结果平滑滤波 | nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——推理结果平滑滤波（nRF54L15 → nRF52 · R08-013） |
| [r08-nrf53-pinout-001.md](./r08-nrf53-pinout-001.md) | 引脚映射 | nrf53 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | nRF5340 引脚映射速查表：SPI 屏片选与 DC 时序（nRF5340-DK · R08-001） |
| [r08-nrf53-pinout-002.md](./r08-nrf53-pinout-002.md) | 引脚映射 | nrf53 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | nRF5340 引脚映射速查表：定时器/PWM 音频时钟与采样率（nRF5340 Audio DK · R08-002） |
| [r08-nrf53-pinout-003.md](./r08-nrf53-pinout-003.md) | 引脚映射 | nrf53 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | nRF5340 引脚映射速查表：SPI/UART 摄像头模块时序（nRF5340 Dongle · R08-003） |
| [r08-nrf53-pinout-004.md](./r08-nrf53-pinout-004.md) | 引脚映射 | nrf53 | 显示接口与图形：小尺寸 SPI 屏行场同步 | nRF5340 引脚映射速查表：小尺寸 SPI 屏行场同步（Nordic Thingy:53 · R08-004） |
| [r08-nrf53-pinout-005.md](./r08-nrf53-pinout-005.md) | 引脚映射 | nrf53 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | nRF5340 引脚映射速查表：TinyML 模型量化 int8（nRF5340 SoC（QKAA） · R08-005） |
| [r08-nrf53-pinout-006.md](./r08-nrf53-pinout-006.md) | 引脚映射 | nrf53 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | nRF5340 引脚映射速查表：SPI 时钟频率与刷新率（nRF5340-DK · R08-006） |
| [r08-nrf53-pinout-007.md](./r08-nrf53-pinout-007.md) | 引脚映射 | nrf53 | 音频接口与采集：PWM 音频位宽与占空比 | nRF5340 引脚映射速查表：PWM 音频位宽与占空比（nRF5340 Audio DK · R08-007） |
| [r08-nrf53-pinout-008.md](./r08-nrf53-pinout-008.md) | 引脚映射 | nrf53 | 摄像头采集与接口：摄像头串口链路 通道与速率 | nRF5340 引脚映射速查表：摄像头串口链路 通道与速率（nRF5340 Dongle · R08-008） |
| [r08-nrf53-pinout-009.md](./r08-nrf53-pinout-009.md) | 引脚映射 | nrf53 | 显示接口与图形：SPI 屏初始化与通道核对 | nRF5340 引脚映射速查表：SPI 屏初始化与通道核对（Nordic Thingy:53 · R08-009） |
| [r08-nrf53-pinout-010.md](./r08-nrf53-pinout-010.md) | 引脚映射 | nrf53 | 边缘 AI 推理与加速：模型算子与内存规划 | nRF5340 引脚映射速查表：模型算子与内存规划（nRF5340 SoC（QKAA） · R08-010） |
| [r08-nrf53-periph-001.md](./r08-nrf53-periph-001.md) | 外设/寄存器 | nrf53 | 摄像头采集与接口：摄像头模块时钟与帧同步 | nRF5340 外设/寄存器速查表：摄像头模块时钟与帧同步（nRF5340 Audio DK · R08-001） |
| [r08-nrf53-periph-002.md](./r08-nrf53-periph-002.md) | 外设/寄存器 | nrf53 | 显示接口与图形：小屏显示输出配置 | nRF5340 外设/寄存器速查表：小屏显示输出配置（nRF5340 Dongle · R08-002） |
| [r08-nrf53-periph-003.md](./r08-nrf53-periph-003.md) | 外设/寄存器 | nrf53 | 边缘 AI 推理与加速：推理时延测量 | nRF5340 外设/寄存器速查表：推理时延测量（Nordic Thingy:53 · R08-003） |
| [r08-nrf53-periph-004.md](./r08-nrf53-periph-004.md) | 外设/寄存器 | nrf53 | SPI/I2C 屏与触摸：字库与位图存储布局 | nRF5340 外设/寄存器速查表：字库与位图存储布局（nRF5340 SoC（QKAA） · R08-004） |
| [r08-nrf53-periph-005.md](./r08-nrf53-periph-005.md) | 外设/寄存器 | nrf53 | 音频接口与采集：PDM 数字麦克风抽取 | nRF5340 外设/寄存器速查表：PDM 数字麦克风抽取（nRF5340-DK · R08-005） |
| [r08-nrf53-periph-006.md](./r08-nrf53-periph-006.md) | 外设/寄存器 | nrf53 | 摄像头采集与接口：帧缓冲与 DMA 采集 | nRF5340 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF5340 Audio DK · R08-006） |
| [r08-nrf53-periph-007.md](./r08-nrf53-periph-007.md) | 外设/寄存器 | nrf53 | 显示接口与图形：显示图层与窗口裁剪 | nRF5340 外设/寄存器速查表：显示图层与窗口裁剪（nRF5340 Dongle · R08-007） |
| [r08-nrf53-periph-008.md](./r08-nrf53-periph-008.md) | 外设/寄存器 | nrf53 | 边缘 AI 推理与加速：摄像头推理流水线 | nRF5340 外设/寄存器速查表：摄像头推理流水线（Nordic Thingy:53 · R08-008） |
| [r08-nrf53-periph-009.md](./r08-nrf53-periph-009.md) | 外设/寄存器 | nrf53 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | nRF5340 外设/寄存器速查表：LVGL 缓冲与刷新区域（nRF5340 SoC（QKAA） · R08-009） |
| [r08-nrf53-periph-010.md](./r08-nrf53-periph-010.md) | 外设/寄存器 | nrf53 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | nRF5340 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（nRF5340-DK · R08-010） |
| [r08-nrf53-wiring-001.md](./r08-nrf53-wiring-001.md) | 模块接线 | nrf53 | 边缘 AI 推理与加速：CPU/TinyML 推理 | nRF5340 模块接线速查表：CPU/TinyML 推理（nRF5340 Dongle · R08-001） |
| [r08-nrf53-wiring-002.md](./r08-nrf53-wiring-002.md) | 模块接线 | nrf53 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | nRF5340 模块接线速查表：背光 PWM 调光频率（Nordic Thingy:53 · R08-002） |
| [r08-nrf53-wiring-003.md](./r08-nrf53-wiring-003.md) | 模块接线 | nrf53 | 音频接口与采集：ADC 麦克风采样与偏置 | nRF5340 模块接线速查表：ADC 麦克风采样与偏置（nRF5340 SoC（QKAA） · R08-003） |
| [r08-nrf53-wiring-004.md](./r08-nrf53-wiring-004.md) | 模块接线 | nrf53 | 摄像头采集与接口：自动曝光与白平衡 | nRF5340 模块接线速查表：自动曝光与白平衡（nRF5340-DK · R08-004） |
| [r08-nrf53-wiring-005.md](./r08-nrf53-wiring-005.md) | 模块接线 | nrf53 | 显示接口与图形：帧缓冲双缓冲与撕裂 | nRF5340 模块接线速查表：帧缓冲双缓冲与撕裂（nRF5340 Audio DK · R08-005） |
| [r08-nrf53-toolchain-001.md](./r08-nrf53-toolchain-001.md) | 工具链命令 | nrf53 | 音频接口与采集：音频采样率换算 | nRF5340 工具链命令速查表：音频采样率换算（Nordic Thingy:53 · R08-001） |
| [r08-nrf53-toolchain-002.md](./r08-nrf53-toolchain-002.md) | 工具链命令 | nrf53 | 摄像头采集与接口：摄像头供电与去耦 | nRF5340 工具链命令速查表：摄像头供电与去耦（nRF5340 SoC（QKAA） · R08-002） |
| [r08-nrf53-toolchain-003.md](./r08-nrf53-toolchain-003.md) | 工具链命令 | nrf53 | 显示接口与图形：显示电源上电时序 | nRF5340 工具链命令速查表：显示电源上电时序（nRF5340-DK · R08-003） |
| [r08-nrf53-toolchain-004.md](./r08-nrf53-toolchain-004.md) | 工具链命令 | nrf53 | 边缘 AI 推理与加速：关键词唤醒 KWS | nRF5340 工具链命令速查表：关键词唤醒 KWS（nRF5340 Audio DK · R08-004） |
| [r08-nrf53-toolchain-005.md](./r08-nrf53-toolchain-005.md) | 工具链命令 | nrf53 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | nRF5340 工具链命令速查表：SPI 屏 DMA 刷新（nRF5340 Dongle · R08-005） |
| [r08-nrf53-toolchain-006.md](./r08-nrf53-toolchain-006.md) | 工具链命令 | nrf53 | 音频接口与采集：音频缓冲欠载处理 | nRF5340 工具链命令速查表：音频缓冲欠载处理（Nordic Thingy:53 · R08-006） |
| [r08-nrf53-toolchain-007.md](./r08-nrf53-toolchain-007.md) | 工具链命令 | nrf53 | 摄像头采集与接口：排线长度与信号完整性 | nRF5340 工具链命令速查表：排线长度与信号完整性（nRF5340 SoC（QKAA） · R08-007） |
| [r08-nrf53-toolchain-008.md](./r08-nrf53-toolchain-008.md) | 工具链命令 | nrf53 | 显示接口与图形：屏初始化命令序列 | nRF5340 工具链命令速查表：屏初始化命令序列（nRF5340-DK · R08-008） |
| [r08-nrf53-error-001.md](./r08-nrf53-error-001.md) | 错误码 | nrf53 | 显示接口与图形：窗口叠加与透明色 | nRF5340 错误码速查表：窗口叠加与透明色（nRF5340 SoC（QKAA） · R08-001） |
| [r08-nrf53-error-002.md](./r08-nrf53-error-002.md) | 错误码 | nrf53 | 边缘 AI 推理与加速：内存带宽与推理 | nRF5340 错误码速查表：内存带宽与推理（nRF5340-DK · R08-002） |
| [r08-nrf53-error-003.md](./r08-nrf53-error-003.md) | 错误码 | nrf53 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | nRF5340 错误码速查表：RGB565 颜色格式转换（nRF5340 Audio DK · R08-003） |
| [r08-nrf53-error-004.md](./r08-nrf53-error-004.md) | 错误码 | nrf53 | 音频接口与采集：音频回环测试方法 | nRF5340 错误码速查表：音频回环测试方法（nRF5340 Dongle · R08-004） |
| [r08-nrf53-error-005.md](./r08-nrf53-error-005.md) | 错误码 | nrf53 | 摄像头采集与接口：摄像头帧丢弃排查 | nRF5340 错误码速查表：摄像头帧丢弃排查（Nordic Thingy:53 · R08-005） |
| [r08-nrf53-error-006.md](./r08-nrf53-error-006.md) | 错误码 | nrf53 | 显示接口与图形：显示色彩格式与色深 | nRF5340 错误码速查表：显示色彩格式与色深（nRF5340 SoC（QKAA） · R08-006） |
| [r08-nrf53-api-001.md](./r08-nrf53-api-001.md) | API 对照 | nrf53 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | nRF5340 API 对照速查表：OLED 对比度与偏压设置（nRF5340-DK · R08-001） |
| [r08-nrf53-api-002.md](./r08-nrf53-api-002.md) | API 对照 | nrf53 | 音频接口与采集：PDM 增益与高通滤波 | nRF5340 API 对照速查表：PDM 增益与高通滤波（nRF5340 Audio DK · R08-002） |
| [r08-nrf53-api-003.md](./r08-nrf53-api-003.md) | API 对照 | nrf53 | 摄像头采集与接口：摄像头时钟干扰 | nRF5340 API 对照速查表：摄像头时钟干扰（nRF5340 Dongle · R08-003） |
| [r08-nrf53-api-004.md](./r08-nrf53-api-004.md) | API 对照 | nrf53 | 显示接口与图形：图形显示管线 | nRF5340 API 对照速查表：图形显示管线（Nordic Thingy:53 · R08-004） |
| [r08-nrf53-api-005.md](./r08-nrf53-api-005.md) | API 对照 | nrf53 | 边缘 AI 推理与加速：推理功耗与散热 | nRF5340 API 对照速查表：推理功耗与散热（nRF5340 SoC（QKAA） · R08-005） |
| [r08-nrf53-api-006.md](./r08-nrf53-api-006.md) | API 对照 | nrf53 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | nRF5340 API 对照速查表：TFT 复位与上电时序（nRF5340-DK · R08-006） |
| [r08-nrf53-porting-001.md](./r08-nrf53-porting-001.md) | 移植/验证 | nrf53 | 摄像头采集与接口：摄像头待机功耗 | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——摄像头待机功耗（STM32F4 → nRF5340 · R08-001） |
| [r08-nrf53-porting-002.md](./r08-nrf53-porting-002.md) | 移植/验证 | nrf53 | 显示接口与图形：显示撕裂与刷新同步 | nRF5340 移植/验证速查表：从 nRF54L15 迁到 nRF5340——显示撕裂与刷新同步（nRF54L15 → nRF5340 · R08-002） |
| [r08-nrf53-porting-003.md](./r08-nrf53-porting-003.md) | 移植/验证 | nrf53 | 边缘 AI 推理与加速：边缘模型存储与加载 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——边缘模型存储与加载（ESP32-S3 → nRF5340 · R08-003） |
| [r08-nrf53-porting-004.md](./r08-nrf53-porting-004.md) | 移植/验证 | nrf53 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——低功耗显示刷新策略（ESP32-S3 → nRF5340 · R08-004） |
| [r08-nrf53-porting-005.md](./r08-nrf53-porting-005.md) | 移植/验证 | nrf53 | 音频接口与采集：音频 THD 测量 | nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——音频 THD 测量（STM32F4 → nRF5340 · R08-005） |
| [r08-nrf54-pinout-001.md](./r08-nrf54-pinout-001.md) | 引脚映射 | nrf54 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | nRF54L15 引脚映射速查表：SPI 屏片选与 DC 时序（nRF54L15 DK · R08-001） |
| [r08-nrf54-pinout-002.md](./r08-nrf54-pinout-002.md) | 引脚映射 | nrf54 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | nRF54L15 引脚映射速查表：定时器/PWM 音频时钟与采样率（nRF54L15（QFN/USB） · R08-002） |
| [r08-nrf54-pinout-003.md](./r08-nrf54-pinout-003.md) | 引脚映射 | nrf54 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | nRF54H20 引脚映射速查表：SPI/UART 摄像头模块时序（nRF54H20 DK · R08-003） |
| [r08-nrf54-pinout-004.md](./r08-nrf54-pinout-004.md) | 引脚映射 | nrf54 | 显示接口与图形：小尺寸 SPI 屏行场同步 | nRF54L15 引脚映射速查表：小尺寸 SPI 屏行场同步（nRF54L10 · R08-004） |
| [r08-nrf54-pinout-005.md](./r08-nrf54-pinout-005.md) | 引脚映射 | nrf54 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | nRF54L15 引脚映射速查表：TinyML 模型量化 int8（Seeed XIAO nRF54L15 · R08-005） |
| [r08-nrf54-pinout-006.md](./r08-nrf54-pinout-006.md) | 引脚映射 | nrf54 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | nRF54L15 引脚映射速查表：SPI 时钟频率与刷新率（nRF54L15 DK · R08-006） |
| [r08-nrf54-pinout-007.md](./r08-nrf54-pinout-007.md) | 引脚映射 | nrf54 | 音频接口与采集：PWM 音频位宽与占空比 | nRF54L15 引脚映射速查表：PWM 音频位宽与占空比（nRF54L15（QFN/USB） · R08-007） |
| [r08-nrf54-pinout-008.md](./r08-nrf54-pinout-008.md) | 引脚映射 | nrf54 | 摄像头采集与接口：摄像头串口链路 通道与速率 | nRF54H20 引脚映射速查表：摄像头串口链路 通道与速率（nRF54H20 DK · R08-008） |
| [r08-nrf54-periph-001.md](./r08-nrf54-periph-001.md) | 外设/寄存器 | nrf54 | 摄像头采集与接口：摄像头模块时钟与帧同步 | nRF54L15 外设/寄存器速查表：摄像头模块时钟与帧同步（nRF54L15（QFN/USB） · R08-001） |
| [r08-nrf54-periph-002.md](./r08-nrf54-periph-002.md) | 外设/寄存器 | nrf54 | 显示接口与图形：小屏显示输出配置 | nRF54H20 外设/寄存器速查表：小屏显示输出配置（nRF54H20 DK · R08-002） |
| [r08-nrf54-periph-003.md](./r08-nrf54-periph-003.md) | 外设/寄存器 | nrf54 | 边缘 AI 推理与加速：推理时延测量 | nRF54L15 外设/寄存器速查表：推理时延测量（nRF54L10 · R08-003） |
| [r08-nrf54-periph-004.md](./r08-nrf54-periph-004.md) | 外设/寄存器 | nrf54 | SPI/I2C 屏与触摸：字库与位图存储布局 | nRF54L15 外设/寄存器速查表：字库与位图存储布局（Seeed XIAO nRF54L15 · R08-004） |
| [r08-nrf54-periph-005.md](./r08-nrf54-periph-005.md) | 外设/寄存器 | nrf54 | 音频接口与采集：PDM 数字麦克风抽取 | nRF54L15 外设/寄存器速查表：PDM 数字麦克风抽取（nRF54L15 DK · R08-005） |
| [r08-nrf54-periph-006.md](./r08-nrf54-periph-006.md) | 外设/寄存器 | nrf54 | 摄像头采集与接口：帧缓冲与 DMA 采集 | nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF54L15（QFN/USB） · R08-006） |
| [r08-nrf54-periph-007.md](./r08-nrf54-periph-007.md) | 外设/寄存器 | nrf54 | 显示接口与图形：显示图层与窗口裁剪 | nRF54H20 外设/寄存器速查表：显示图层与窗口裁剪（nRF54H20 DK · R08-007） |
| [r08-nrf54-periph-008.md](./r08-nrf54-periph-008.md) | 外设/寄存器 | nrf54 | 边缘 AI 推理与加速：摄像头推理流水线 | nRF54L15 外设/寄存器速查表：摄像头推理流水线（nRF54L10 · R08-008） |
| [r08-nrf54-wiring-001.md](./r08-nrf54-wiring-001.md) | 模块接线 | nrf54 | 边缘 AI 推理与加速：CPU/TinyML 推理 | nRF54H20 模块接线速查表：CPU/TinyML 推理（nRF54H20 DK · R08-001） |
| [r08-nrf54-wiring-002.md](./r08-nrf54-wiring-002.md) | 模块接线 | nrf54 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | nRF54L15 模块接线速查表：背光 PWM 调光频率（nRF54L10 · R08-002） |
| [r08-nrf54-wiring-003.md](./r08-nrf54-wiring-003.md) | 模块接线 | nrf54 | 音频接口与采集：ADC 麦克风采样与偏置 | nRF54L15 模块接线速查表：ADC 麦克风采样与偏置（Seeed XIAO nRF54L15 · R08-003） |
| [r08-nrf54-wiring-004.md](./r08-nrf54-wiring-004.md) | 模块接线 | nrf54 | 摄像头采集与接口：自动曝光与白平衡 | nRF54L15 模块接线速查表：自动曝光与白平衡（nRF54L15 DK · R08-004） |
| [r08-nrf54-toolchain-001.md](./r08-nrf54-toolchain-001.md) | 工具链命令 | nrf54 | 音频接口与采集：音频采样率换算 | nRF54L15 工具链命令速查表：音频采样率换算（nRF54L10 · R08-001） |
| [r08-nrf54-toolchain-002.md](./r08-nrf54-toolchain-002.md) | 工具链命令 | nrf54 | 摄像头采集与接口：摄像头供电与去耦 | nRF54L15 工具链命令速查表：摄像头供电与去耦（Seeed XIAO nRF54L15 · R08-002） |
| [r08-nrf54-toolchain-003.md](./r08-nrf54-toolchain-003.md) | 工具链命令 | nrf54 | 显示接口与图形：显示电源上电时序 | nRF54L15 工具链命令速查表：显示电源上电时序（nRF54L15 DK · R08-003） |
| [r08-nrf54-toolchain-004.md](./r08-nrf54-toolchain-004.md) | 工具链命令 | nrf54 | 边缘 AI 推理与加速：关键词唤醒 KWS | nRF54L15 工具链命令速查表：关键词唤醒 KWS（nRF54L15（QFN/USB） · R08-004） |
| [r08-nrf54-toolchain-005.md](./r08-nrf54-toolchain-005.md) | 工具链命令 | nrf54 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | nRF54H20 工具链命令速查表：SPI 屏 DMA 刷新（nRF54H20 DK · R08-005） |
| [r08-nrf54-toolchain-006.md](./r08-nrf54-toolchain-006.md) | 工具链命令 | nrf54 | 音频接口与采集：音频缓冲欠载处理 | nRF54L15 工具链命令速查表：音频缓冲欠载处理（nRF54L10 · R08-006） |
| [r08-nrf54-error-001.md](./r08-nrf54-error-001.md) | 错误码 | nrf54 | 显示接口与图形：窗口叠加与透明色 | nRF54L15 错误码速查表：窗口叠加与透明色（Seeed XIAO nRF54L15 · R08-001） |
| [r08-nrf54-error-002.md](./r08-nrf54-error-002.md) | 错误码 | nrf54 | 边缘 AI 推理与加速：内存带宽与推理 | nRF54L15 错误码速查表：内存带宽与推理（nRF54L15 DK · R08-002） |
| [r08-nrf54-error-003.md](./r08-nrf54-error-003.md) | 错误码 | nrf54 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | nRF54L15 错误码速查表：RGB565 颜色格式转换（nRF54L15（QFN/USB） · R08-003） |
| [r08-nrf54-error-004.md](./r08-nrf54-error-004.md) | 错误码 | nrf54 | 音频接口与采集：音频回环测试方法 | nRF54H20 错误码速查表：音频回环测试方法（nRF54H20 DK · R08-004） |
| [r08-nrf54-error-005.md](./r08-nrf54-error-005.md) | 错误码 | nrf54 | 摄像头采集与接口：摄像头帧丢弃排查 | nRF54L15 错误码速查表：摄像头帧丢弃排查（nRF54L10 · R08-005） |
| [r08-nrf54-api-001.md](./r08-nrf54-api-001.md) | API 对照 | nrf54 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | nRF54L15 API 对照速查表：OLED 对比度与偏压设置（nRF54L15 DK · R08-001） |
| [r08-nrf54-api-002.md](./r08-nrf54-api-002.md) | API 对照 | nrf54 | 音频接口与采集：PDM 增益与高通滤波 | nRF54L15 API 对照速查表：PDM 增益与高通滤波（nRF54L15（QFN/USB） · R08-002） |
| [r08-nrf54-api-003.md](./r08-nrf54-api-003.md) | API 对照 | nrf54 | 摄像头采集与接口：摄像头时钟干扰 | nRF54H20 API 对照速查表：摄像头时钟干扰（nRF54H20 DK · R08-003） |
| [r08-nrf54-api-004.md](./r08-nrf54-api-004.md) | API 对照 | nrf54 | 显示接口与图形：图形显示管线 | nRF54L15 API 对照速查表：图形显示管线（nRF54L10 · R08-004） |
| [r08-nrf54-api-005.md](./r08-nrf54-api-005.md) | API 对照 | nrf54 | 边缘 AI 推理与加速：推理功耗与散热 | nRF54L15 API 对照速查表：推理功耗与散热（Seeed XIAO nRF54L15 · R08-005） |
| [r08-nrf54-porting-001.md](./r08-nrf54-porting-001.md) | 移植/验证 | nrf54 | 摄像头采集与接口：摄像头待机功耗 | nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——摄像头待机功耗（nRF52 → nRF54L15 · R08-001） |
| [r08-nrf54-porting-002.md](./r08-nrf54-porting-002.md) | 移植/验证 | nrf54 | 显示接口与图形：显示撕裂与刷新同步 | nRF54H20 移植/验证速查表：从 nRF5340 迁到 nRF54H20——显示撕裂与刷新同步（nRF5340 → nRF54H20 · R08-002） |
| [r08-nrf54-porting-003.md](./r08-nrf54-porting-003.md) | 移植/验证 | nrf54 | 边缘 AI 推理与加速：边缘模型存储与加载 | nRF54L15 移植/验证速查表：从 STM32F4 迁到 nRF54L15——边缘模型存储与加载（STM32F4 → nRF54L15 · R08-003） |
| [r08-nrf54-porting-004.md](./r08-nrf54-porting-004.md) | 移植/验证 | nrf54 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | nRF54L15 移植/验证速查表：从 ESP32-S3 迁到 nRF54L15——低功耗显示刷新策略（ESP32-S3 → nRF54L15 · R08-004） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
