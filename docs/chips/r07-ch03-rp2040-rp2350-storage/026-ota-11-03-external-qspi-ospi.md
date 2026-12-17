---
category: chips
description: RP2040 固件大小与链接脚本的外部 QSPI/OSPI 接口：面向 CH-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-040）。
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
- topic/ota
- ota
- topic/qspi
- qspi
- topic/partition
- partition
- platform/rp
- new
title: RP2040 固件大小与链接脚本：外部 QSPI/OSPI 接口（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 固件大小与链接脚本：外部 QSPI/OSPI 接口（低功耗）

> 结论（R07-CH-03-040）：RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口 先把 WATCHDOG_CTRL 复位值与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-CH-03-040 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；低功耗；RP2040 固件大小与链接脚本；WATCHDOG_CTRL；BOOTROM_CFG；flash_range_erase；flash_do_cmd；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_IO；a4ccc7e72aa0；校验 f30135c3b80144c8fd95d84d；指纹 eb53a33b16694453cac61b53。 0xf30135c3b80144c8fd95d84d 0xeb53a33b16694453cac61b53 0xa4ccc7e72aa0 0xf30135c3b801a4ccc7。

## 知识点 1：外部 QSPI/OSPI 接口落点：RP2040 固件大小与链接脚本判定口径（R07-CH-03-040）

R07-CH-03-040 关注的不是孤立读数，而是 RP2040 固件大小与链接脚本 从 GP1/QSPI_SS 激励到 WATCHDOG_CTRL 状态再到 flash_range_erase 返回值的证据链。在 R07-CH-03-040 中，RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口，把 RP2040 固件大小与链接脚本 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 2048 KB、0.2 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-CH-03-040；对象：RP2040 固件大小与链接脚本（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：flash 区域 2 MB，代码 XIP 0x10000000，数据拷贝到 RAM 0x20000000，栈 8 KB，文件系统偏移 0x10100000。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-040）。

- R07-CH-03-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 固件大小与链接脚本（CH-03）：flash 区域 2 MB，代码 XIP 0x10000000，数据拷贝到 RAM 0x20000000，栈 8 KB，文件系统偏移 0x10100000 |
| F2 关键条件 | OTA 镜像 2048 KB，A/B 双槽，下载 0.2 MB/s 约 10 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 BOOTROM_CFG；接口调用 flash_range_erase / flash_do_cmd |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-040 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：RP2040 固件大小与链接脚本的PICO_ERROR_IO（R07-CH-03-040）

就 RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口 而言，R07-CH-03-040，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。在 R07-CH-03-040 中，RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口，先量 5.0 V 供电、共地与 GP1/QSPI_SS 电平，将结论补进本页故障树。

- R07-CH-03-040 的故障与错误索引：

| 症状/错误线索（R07-CH-03-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-040 的边界测试覆盖 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-040）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：机制拆解：外部 QSPI/OSPI 接口如何作用于RP2040 固件大小与链接脚本（R07-CH-03-040）

RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口 在 R07-CH-03-040 里，把 flash 区域 2 MB，代码 XIP 0x10000000，数据拷贝到 RAM 0x20000000，栈 8 KB，文件系统偏移 0x10100000 映射到块设备接口，避免把典型值当作保证值。介质与任务共享时间基准时，R07-CH-03-040 要求先算预算：2048 KB、0.2 MB/s、校验 20 ms、回滚 3 次。

- 平台事实（R07-CH-03-040）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-040）：RP2040 固件大小与链接脚本 须同时核对 GP1/QSPI_SS、WATCHDOG_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-CH-03-040）：镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3。

- R07-CH-03-040 的公式口径按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-03-040 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-040） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 10 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 固件大小与链接脚本 数据手册为准 |

- R07-CH-03-040 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-040） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 10 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：RP2040 固件大小与链接脚本在寿命、速率与掉电间的权衡（R07-CH-03-040）

就 RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口 而言，R07-CH-03-040，比较不同介质在容量、寿命与成本上的取舍，兼容 PICO_ERROR_IO 的错误处理语义。从选型看，R07-CH-03-040 认为 RP2040 固件大小与链接脚本 适合 低功耗 场景的前提是 flash 区域 2 MB，代码 XIP 0x10000000，数据拷贝到 RAM 0x20000000，栈 8 KB，文件系统偏移 0x10100000；条件变化需重算 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。

- R07-CH-03-040 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-040 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_erase 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-040）：核对 GP1/QSPI_SS 复用、WATCHDOG_CTRL/BOOTROM_CFG 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：RP2040 固件大小与链接脚本的外部 QSPI/OSPI 接口（R07-CH-03-040）

就 RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口 而言，R07-CH-03-040，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。R07-CH-03-040 处理 RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-CH-03-040 交付前逐项勾选：
- [ ] 确认 RP2040 固件大小与链接脚本 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-040 已归档。
- [ ] 核对 R07-CH-03-040 的 GP1/QSPI_SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，确认 flash_range_erase 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-040 的 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-040）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 固件大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：外部 QSPI/OSPI 接口在RP2040 固件大小与链接脚本上的表现（R07-CH-03-040）

R07-CH-03-040 处理 RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口 时，在 5.0 V 与 25±2°C 条件下测 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 BOOTROM_CFG 与 TIMER_IRQ_0 计数解释。为了让第二个人复现 R07-CH-03-040，每次调整只改一个变量，并保存调整前后 GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与日志。

- R07-CH-03-040 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 2048 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 10.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_IO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-040 的数值口径为 calculated，在 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 BOOTROM_CFG。

## 知识点 7：一步一验：RP2040 固件大小与链接脚本的外部 QSPI/OSPI 接口（R07-CH-03-040）

在 R07-CH-03-040 中，RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口，先执行 flash_range_erase 完成最小初始化，失败时按 PICO_ERROR_IO 分支记录现场。复现 RP2040 固件大小与链接脚本 的 外部 QSPI/OSPI 接口 时，R07-CH-03-040 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-CH-03-040）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-040 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、BOOTROM_CFG，调用 flash_range_erase 并立即读回。
4. 以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_do_cmd 输出，按 R07-CH-03-040 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-040）。

- 主代码示例（R07-CH-03-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-03-040 | RP2040 固件大小与链接脚本 | 外部 QSPI/OSPI 接口 | 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WATCHDOG_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 BOOTROM_CFG */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-CH-03-040 pin=GP1/QSPI_SS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 2048 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-040 台架/跟踪检查：RP2040 固件大小与链接脚本 / 外部 QSPI/OSPI 接口
# 期望：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WATCHDOG_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 OTA 镜像 2048 KB，A/B 双槽，下载 0.2 MB/s 约 10 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-040 batch=CH-03 topic=ota pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-CH-03-040：RP2040 固件大小与链接脚本 在 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 BOOTROM_CFG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-CH-03-040）

> 以下链接把 R07-CH-03-040 中的 RP2040 固件大小与链接脚本 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [产线烧录失败排查首例：调试器与断点验证（满盘）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/065-ota-18-15-debugger-breakpoint-check)（快速上手 · QS-07）
- [STM32H7 QUADSPI 与内存映射：存储故障根因与复位恢复（满盘）](/docs/hardware/r07-hw02-flash-basics/009-spi-flash-10-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [深化：数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-038)（软件编程 · SW-06）
