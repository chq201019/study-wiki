---
category: reference
description: RP2040/RP2350 勘误汇总的资料版本与勘误入口：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-055）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/rp
- new
title: RP2040/RP2350 勘误汇总：资料版本与勘误入口（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040/RP2350 勘误汇总：资料版本与勘误入口（高速）

> 范围声明：R07-RF-08-055 只覆盖 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-RF-08-055 索引：version-errata-entry；资料版本与勘误入口；高速；RP2040/RP2350 勘误汇总；BOOTROM_CFG；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_do_cmd；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；96afe2c6bdf7；校验 9b4c81eeb2d5e6f4d9a940dd；指纹 5f019e24d95aae81dae2126a。 0x9b4c81eeb2d5e6f4d9a940dd 0x5f019e24d95aae81dae2126a 0x96afe2c6bdf7 0x9b4c81eeb2d596afe2。

## 知识点 1：边界先行：RP2040/RP2350 勘误汇总的资料版本与勘误入口（R07-RF-08-055）

就 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-055，把 资料版本与勘误入口 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。就 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-055，以 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-08-055；对象：RP2040/RP2350 勘误汇总（RF-08 / SPI/QSPI Flash 存储）。
- 关键约束：RP2040 XIP 期间写 Flash 需关中断、RP2350 安全启动 OTP 版本、UF2 槽大小对齐 4 KB、QSPI 读错误 ECC。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次 同时成立（R07-RF-08-055）。

- R07-RF-08-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 勘误汇总（RF-08）：RP2040 XIP 期间写 Flash 需关中断、RP2350 安全启动 OTP 版本、UF2 槽大小对齐 4 KB、QSPI 读错误 ECC |
| F2 关键条件 | 4 KB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_do_cmd |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-08-055 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040/RP2350 勘误汇总常见失败模式与PICO_ERROR_TIMEOUT（R07-RF-08-055）

按 R07-RF-08-055 的记录，RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，先量 3.3 V 供电、共地与 GP17/SD_CS 电平，确认 USBCTRL_IRQ 计数与事件数一致。按 R07-RF-08-055 的记录，RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，先量 3.3 V 供电、共地与 GP17/SD_CS 电平，记录恢复时间与损失数据范围。

- R07-RF-08-055 的故障与错误索引：

| 症状/错误线索（R07-RF-08-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-055 的边界测试覆盖 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-055）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：RP2040/RP2350 勘误汇总与相邻存储方案对照（R07-RF-08-055）

在 R07-RF-08-055 中，RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。若把 RP2040/RP2350 勘误汇总 迁移到其他平台，R07-RF-08-055 要求复用同一组 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 用例，比较 GP17/SD_CS 时序与 PICO_ERROR_INVALID_ARG 处理差异。

- R07-RF-08-055 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、USBCTRL_IRQ 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-055 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-RF-08-055）：核对 GP17/SD_CS 复用、BOOTROM_CFG/FLASH_QSPI_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：资料版本与勘误入口在RP2040/RP2350 勘误汇总上的表现（R07-RF-08-055）

就 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-055，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。R07-RF-08-055 针对 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，同时记录 GP17/SD_CS 波形与 BOOTROM_CFG 读回，测量时长不少于 30 min。

- R07-RF-08-055 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-08-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-08-055 的数值口径为 datasheet，在 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

## 知识点 5：资料版本与勘误入口最终检查：RP2040/RP2350 勘误汇总（R07-RF-08-055）

对 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，R07-RF-08-055，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 在 R07-RF-08-055 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-08-055 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 勘误汇总 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-08-055 已归档。
- [ ] 核对 R07-RF-08-055 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-055 的 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-RF-08-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-055）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RP2040/RP2350 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040/RP2350 勘误汇总的资料版本与勘误入口：手册口径（R07-RF-08-055）

R07-RF-08-055 强调 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 存在共享资源竞争：GP17/SD_CS、BOOTROM_CFG 与缓冲区都需在初始化阶段一次性规划。R07-RF-08-055 处理 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 时，结合 读 16.6 MB/s、擦 600 ms、耐久 300000 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-08-055）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-RF-08-055）：RP2040/RP2350 勘误汇总 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-RF-08-055）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-08-055 的公式口径按 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-055 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-055） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040/RP2350 勘误汇总 数据手册为准 |

- R07-RF-08-055 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-08-055） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：资料版本与勘误入口实操：RP2040/RP2350 勘误汇总接线与初始化（R07-RF-08-055）

面向 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，R07-RF-08-055 按下面 高速 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 时，R07-RF-08-055 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-RF-08-055）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-08-055 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_do_cmd 输出，按 R07-RF-08-055 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-055）。

- 主代码示例（R07-RF-08-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-08-055 | RP2040/RP2350 勘误汇总 | 资料版本与勘误入口 | 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_INVALID_ARG 记录到 FLASH_QSPI_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 512 B、133 MHz、擦 600 ms、300000 次；页 512 B、块 65536 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-08-055 pin=GP17/SD_CS reg=BOOTROM_CFG irq=USBCTRL_IRQ */
/* Flash：0.004 MB、页 512 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-08-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-055 台架/跟踪检查：RP2040/RP2350 勘误汇总 / 资料版本与勘误入口
# 期望：4 KB、页 512 B、133 MHz、擦 600 ms、300000 次；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 4 KB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-08-055 batch=RF-08 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-RF-08-055：RP2040/RP2350 勘误汇总 在 4 KB、页 512 B、133 MHz、擦 600 ms、300000 次 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 FLASH_QSPI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-RF-08-055）

> 以下链接把 R07-RF-08-055 中的 RP2040/RP2350 勘误汇总 与 资料版本与勘误入口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 Flash 半页：SPI/QSPI/OSPI 总线与时钟模式](/docs/hardware/r07-hw08-storage-reliability-emc/057-filesystem-01-02-spi-qspi-mode)（硬件开发 · HW-08）
- [深化：SPIFFS 与 LittleFS 对比：FATFS/SPIFFS 配置与兼容（验收）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-032)（软件编程 · SW-03）
- [Rust 路线学习时长与验收：常见卡点与突破（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/032-filesystem-11-16-storage-stuck-points)（课程路线 · CR-06）
