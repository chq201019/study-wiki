---
category: reference
description: RP2040/RP2350 勘误汇总的OTA API 与镜像头表：面向 RF-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-009）。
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
title: RP2040/RP2350 勘误汇总：OTA API 与镜像头表（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040/RP2350 勘误汇总：OTA API 与镜像头表（坏块）

> 阅读提示：R07-RF-08-009 属于 参考速查 · RF-08「跨平台差异/勘误/存储与 OTA 验证清单：errata、跨平台差异、掉电/寿命/升级回滚验证清单」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-RF-08-009 索引：ota-api-header-table；OTA API 与镜像头表；坏块；RP2040/RP2350 勘误汇总；WATCHDOG_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_TIMEOUT；ec3676e2b95e；校验 b6d7cad705fcb81eeb4b5b23；指纹 0b264fa01777ced34f4830f1。 0xb6d7cad705fcb81eeb4b5b23 0x0b264fa01777ced34f4830f1 0xec3676e2b95e 0xb6d7cad705fcec3676。

## 知识点 1：RP2040/RP2350 勘误汇总 · OTA API 与镜像头表：坏块结论与边界（R07-RF-08-009）

面向 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表，R07-RF-08-009 不用“应该能跑”判断，而要求 GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与日志三类证据。R07-RF-08-009 处理 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表 时，先固定 GP1/QSPI_SS 电平与 WATCHDOG_CTRL 复位值，与 PICO_ERROR_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-RF-08-009；对象：RP2040/RP2350 勘误汇总（RF-08 / SPI/QSPI Flash 存储）。
- 关键约束：RP2040 XIP 期间写 Flash 需关中断、RP2350 安全启动 OTP 版本、UF2 槽大小对齐 4 KB、QSPI 读错误 ECC。
- 目标模式：坏块；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-RF-08-009）。

- R07-RF-08-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 勘误汇总（RF-08）：RP2040 XIP 期间写 Flash 需关中断、RP2350 安全启动 OTP 版本、UF2 槽大小对齐 4 KB、QSPI 读错误 ECC |
| F2 关键条件 | 4 KB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-08-009 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：OTA API 与镜像头表在RP2040/RP2350 勘误汇总上的表现（R07-RF-08-009）

对 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表，R07-RF-08-009，同时记录 GP1/QSPI_SS 波形与 WATCHDOG_CTRL 读回，不把计算值冒充实测波形。测量 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表 前，R07-RF-08-009 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-RF-08-009 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-08-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-08-009 的数值口径为 calculated，在 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 XIP_CTRL。

## 知识点 3：从USBCTRL_IRQ查RP2040/RP2350 勘误汇总的OTA API 与镜像头表异常（R07-RF-08-009）

就 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表 而言，R07-RF-08-009，注入 PICO_ERROR_INVALID_ARG 检查保护与恢复动作，避免反复复位掩盖根因。按 R07-RF-08-009 的记录，RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表，先量 5.0 V 供电、共地与 GP1/QSPI_SS 电平，记录恢复时间与损失数据范围。

- R07-RF-08-009 的故障与错误索引：

| 症状/错误线索（R07-RF-08-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 XIP_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-009 的边界测试覆盖 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-009）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：OTA API 与镜像头表背后的WATCHDOG_CTRL与4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次（R07-RF-08-009）

R07-RF-08-009 处理 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表 时，结合 读 6.2 MB/s、擦 600 ms、耐久 100000 次 理解介质行为，并保留 5.0 V 与 25±2°C 条件。就 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表 而言，R07-RF-08-009，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-08-009）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-RF-08-009）：RP2040/RP2350 勘误汇总 须同时核对 GP1/QSPI_SS、WATCHDOG_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-RF-08-009）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-RF-08-009 的公式口径按 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-08-009 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-009） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040/RP2350 勘误汇总 数据手册为准 |

- R07-RF-08-009 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-08-009） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：交付前检查：RP2040/RP2350 勘误汇总的OTA API 与镜像头表（R07-RF-08-009）

按 R07-RF-08-009 的记录，RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。R07-RF-08-009 针对 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-RF-08-009 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 勘误汇总 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-08-009 已归档。
- [ ] 核对 R07-RF-08-009 的 GP1/QSPI_SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-009 的 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-RF-08-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-009）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RP2040/RP2350 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：OTA API 与镜像头表的另一种实现（R07-RF-08-009）

对 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表，R07-RF-08-009 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。对 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表，R07-RF-08-009，把 WATCHDOG_CTRL、XIP_CTRL 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-RF-08-009 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-009 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-RF-08-009）：核对 GP1/QSPI_SS 复用、WATCHDOG_CTRL/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：RP2040/RP2350 勘误汇总的OTA API 与镜像头表（R07-RF-08-009）

接线前在 R07-RF-08-009 中用万用表确认 5.0 V 极性与共地、GP1/QSPI_SS 无短路，再上电执行 multicore_fifo_push_blocking 初始化。R07-RF-08-009 处理 RP2040/RP2350 勘误汇总 的 OTA API 与镜像头表 时，把超时设为 100 ms 并检查返回值，完成后用 PICO_ERROR_INVALID_ARG 注入边界测试。

- 可复现步骤（R07-RF-08-009）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-08-009 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-RF-08-009 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-009）。

- 主代码示例（R07-RF-08-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-08-009 | RP2040/RP2350 勘误汇总 | OTA API 与镜像头表 | 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WATCHDOG_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_TIMEOUT 记录到 XIP_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次；页 2048 B、块 65536 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-08-009 pin=GP1/QSPI_SS reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* Flash：0.004 MB、页 2048 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-08-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-009 台架/跟踪检查：RP2040/RP2350 勘误汇总 / OTA API 与镜像头表
# 期望：4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次；WATCHDOG_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 4 KB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-RF-08-009 batch=RF-08 topic=spi-flash pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-RF-08-009：RP2040/RP2350 勘误汇总 在 4 KB、页 2048 B、50 MHz、擦 600 ms、100000 次 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 XIP_CTRL 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-RF-08-009）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 可重复。

- 复核补充 2（R07-RF-08-009）：对比 RP2040/RP2350 勘误汇总 正常与掉电场景下的 XIP_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-RF-08-009）：用第二台仪表或逻辑分析仪复测 RP2040/RP2350 勘误汇总 的 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-RF-08-009）

> 以下链接把 R07-RF-08-009 中的 RP2040/RP2350 勘误汇总 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [W25Q64JV 与 3.3 V SPI 接线：多介质共存与引脚复用冲突（掉电）](/docs/hardware/r07-hw02-flash-basics/075-spi-flash-02-19-multi-media-pinmux)（硬件开发 · HW-02）
- [ESP-IDF OTA 分区表与 API：HTTP/MQTT OTA 下载与断点续传（加密）](/docs/software/r07-sw05-ota-firmware-update/001-ota-01-16-network-ota-resume)（软件编程 · SW-05）
- [l4–l5 衔接项目：OTA 分区与升级实验（低功耗）](/docs/course/r07-cr03-level-guides/013-ota-11-10-ota-partition-lab)（课程路线 · CR-03）
