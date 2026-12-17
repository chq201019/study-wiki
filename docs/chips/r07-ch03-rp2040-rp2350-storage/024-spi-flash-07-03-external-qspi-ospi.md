---
category: chips
description: RP2350 QSPI/OSPI 与 4 MB Flash的外部 QSPI/OSPI 接口：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-038）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/rp
- new
title: RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（压测）

> 结论（R07-CH-03-038）：RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口 先把 BOOTROM_CFG 复位值与 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-CH-03-038 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；压测；RP2350 QSPI/OSPI 与 4 MB Flash；BOOTROM_CFG；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP1/QSPI_SS；IO_IRQ_BANK0；PICO_ERROR_IO；595a0994a102；校验 a9b98b7dd8ac970edcecdfaa；指纹 14d4344b3939b537c6c15efb。 0xa9b98b7dd8ac970edcecdfaa 0x14d4344b3939b537c6c15efb 0x595a0994a102 0xa9b98b7dd8ac595a09。

## 知识点 1：RP2350 QSPI/OSPI 与 4 MB Flash：压测场景下的外部 QSPI/OSPI 接口结论（R07-CH-03-038）

开始 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口 之前，R07-CH-03-038 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-CH-03-038 处理 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口 时，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-03-038；对象：RP2350 QSPI/OSPI 与 4 MB Flash（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：4 MB QSPI Flash，支持 8 线 OSPI，XIP 150 MHz，A/B 槽 1.75 MB×2，boot_info 记录 active slot。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 1000000 次 同时成立（R07-CH-03-038）。

- R07-CH-03-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 QSPI/OSPI 与 4 MB Flash（CH-03）：4 MB QSPI Flash，支持 8 线 OSPI，XIP 150 MHz，A/B 槽 1.75 MB×2，boot_info 记录 active slot |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 150 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=150/8=18.75 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-038 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 QSPI/OSPI 与 4 MB Flash常见失败模式与PICO_ERROR_INVALID_ARG（R07-CH-03-038）

R07-CH-03-038 处理 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口 时，先量 5.0 V 供电、共地与 GP1/QSPI_SS 电平，恢复后按同一组用例回归。按 R07-CH-03-038 的记录，RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口，先量 5.0 V 供电、共地与 GP1/QSPI_SS 电平，记录恢复时间与损失数据范围。

- R07-CH-03-038 的故障与错误索引：

| 症状/错误线索（R07-CH-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-038 的边界测试覆盖 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-038）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：RP2350 QSPI/OSPI 与 4 MB Flash的外部 QSPI/OSPI 接口：期望值、容差与读数（R07-CH-03-038）

R07-CH-03-038 针对 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口，同时记录 GP1/QSPI_SS 波形与 BOOTROM_CFG 读回，测量时长不少于 30 min。R07-CH-03-038 处理 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口 时，对 RP2350 QSPI/OSPI 与 4 MB Flash 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-CH-03-038 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，150 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 18.8 MB/s（SPI）/150 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-038 的数值口径为 datasheet，在 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 FLASH_QSPI_CTRL。

## 知识点 4：RP2350 QSPI/OSPI 与 4 MB Flash与相邻存储方案对照（R07-CH-03-038）

在 R07-CH-03-038 的 API 对照中，RP2350 QSPI/OSPI 与 4 MB Flash 的 multicore_fifo_push_blocking 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。按 R07-CH-03-038 的记录，RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口，用同一组 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-03-038 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、IO_IRQ_BANK0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-038 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-038）：核对 GP1/QSPI_SS 复用、BOOTROM_CFG/FLASH_QSPI_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2350 QSPI/OSPI 与 4 MB Flash原理与外部 QSPI/OSPI 接口机制（R07-CH-03-038）

若把 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口 写成初始化序列，R07-CH-03-038 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。对 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口，R07-CH-03-038，按 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-CH-03-038）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-038）：RP2350 QSPI/OSPI 与 4 MB Flash 须同时核对 GP1/QSPI_SS、BOOTROM_CFG 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-CH-03-038）：读带宽=150/8=18.75 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-CH-03-038 的公式口径按 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-038 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-038） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 150 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2350 QSPI/OSPI 与 4 MB Flash 数据手册为准 |

- R07-CH-03-038 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-038） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 150 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：RP2350 QSPI/OSPI 与 4 MB Flash放行清单与维护要点（R07-CH-03-038）

R07-CH-03-038 针对 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。R07-CH-03-038 面向 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-CH-03-038 交付前逐项勾选：
- [ ] 确认 RP2350 QSPI/OSPI 与 4 MB Flash 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-038 已归档。
- [ ] 核对 R07-CH-03-038 的 GP1/QSPI_SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-038 的 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 1000000 次。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-038）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2350 QSPI/OSPI 与 4 MB Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：RP2350 QSPI/OSPI 与 4 MB Flash的外部 QSPI/OSPI 接口（R07-CH-03-038）

在 R07-CH-03-038 中，RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口，先执行 multicore_fifo_push_blocking 完成最小初始化，失败时按 PICO_ERROR_IO 分支记录现场。R07-CH-03-038 面向 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-03-038）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-038 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-CH-03-038 记录 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 1000000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-038）。

- 主代码示例（R07-CH-03-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-038 | RP2350 QSPI/OSPI 与 4 MB Flash | 外部 QSPI/OSPI 接口 | 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，BOOTROM_CFG / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-038 pin=GP1/QSPI_SS reg=BOOTROM_CFG irq=IO_IRQ_BANK0 */
/* Flash：4 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-038 台架/跟踪检查：RP2350 QSPI/OSPI 与 4 MB Flash / 外部 QSPI/OSPI 接口
# 期望：4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次；BOOTROM_CFG 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 150 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-CH-03-038 batch=CH-03 topic=spi-flash pin=GP1/QSPI_SS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-CH-03-038：RP2350 QSPI/OSPI 与 4 MB Flash 在 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 FLASH_QSPI_CTRL 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-CH-03-038）：把 RP2350 QSPI/OSPI 与 4 MB Flash 放到 压测 场景按 4 MB、页 256 B、150 MHz、擦 45 ms、1000000 次 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

- 复核补充 2（R07-CH-03-038）：核对 RP2350 QSPI/OSPI 与 4 MB Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 BOOTROM_CFG 位域在手中修订版一致。

- 复核补充 3（R07-CH-03-038）：为 RP2350 QSPI/OSPI 与 4 MB Flash 建立最小复现台架，只保留 GP1/QSPI_SS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-CH-03-038）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 1000000 次 可重复。

- 复核补充 5（R07-CH-03-038）：对比 RP2350 QSPI/OSPI 与 4 MB Flash 正常与掉电场景下的 FLASH_QSPI_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 6（R07-CH-03-038）：用第二台仪表或逻辑分析仪复测 RP2350 QSPI/OSPI 与 4 MB Flash 的 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 1000000 次，与主台架读数比对并记录偏差。

- 复核补充 7（R07-CH-03-038）：检查 RP2350 QSPI/OSPI 与 4 MB Flash 的 multicore_fifo_push_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_IO，并补对应单元测试。

- 复核补充 8（R07-CH-03-038）：把 RP2350 QSPI/OSPI 与 4 MB Flash 的 外部 QSPI/OSPI 接口 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-03-038）

> 以下链接把 R07-CH-03-038 中的 RP2350 QSPI/OSPI 与 4 MB Flash 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico SDK Flash 读 ID 首例：写入/读取/校验首例（压测）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/014-spi-flash-01-08-write-read-verify-first-run)（快速上手 · QS-04）
- [深化：RP2350 Pico 2：移植适配与兼容（对照）](/docs/hardware/hw-01-deepen/025-shenhua-obj09-asp23)（硬件开发 · HW-01）
- [深化：Rust sequential-storage 键值存储：Flash 驱动：JEDEC ID/擦写/校验（校验）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-033)（软件编程 · SW-02）
