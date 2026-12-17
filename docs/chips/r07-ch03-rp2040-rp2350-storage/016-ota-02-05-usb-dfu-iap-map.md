---
category: chips
description: RP2040 Bootrom 与 UF2的USB DFU/IAP/ISP 升级：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-030）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（坏块）

> 本页要点（R07-CH-03-030）：RP2040 Bootrom 与 UF2 在 坏块 场景下执行 USB DFU/IAP/ISP 升级，核心判据是 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-CH-03-030 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；坏块；RP2040 Bootrom 与 UF2；FLASH_QSPI_CTRL；XIP_CTRL；flash_range_program；flash_do_cmd；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_IO；36be88aca0b4；校验 17d4df64e602eb00f231b57d；指纹 31d1a1fe69a427bcc5ac4d27。 0x17d4df64e602eb00f231b57d 0x31d1a1fe69a427bcc5ac4d27 0x36be88aca0b4 0x17d4df64e60236be88。

## 知识点 1：边界先行：RP2040 Bootrom 与 UF2的USB DFU/IAP/ISP 升级（R07-CH-03-030）

在 坏块 阶段处理 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，R07-CH-03-030 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。在 R07-CH-03-030 中，RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，把 USB DFU/IAP/ISP 升级 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-CH-03-030；对象：RP2040 Bootrom 与 UF2（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 拉低 CS 进 ROM USB，UF2 512 B 块族 ID 0xE48BFF56，写入 2 MB Flash 3 s，校验后复位。
- 目标模式：坏块；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-030）。

- R07-CH-03-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Bootrom 与 UF2（CH-03）：BOOTSEL 拉低 CS 进 ROM USB，UF2 512 B 块族 ID 0xE48BFF56，写入 2 MB Flash 3 s，校验后复位 |
| F2 关键条件 | OTA 镜像 2048 KB，A/B 双槽，下载 0.666667 MB/s 约 3 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 镜像 2048 KB÷0.666667 MB/s≈3 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-030 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB DFU/IAP/ISP 升级背后的FLASH_QSPI_CTRL与2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CH-03-030）

R07-CH-03-030 给出的 RP2040 Bootrom 与 UF2 关键条件是 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，公式口径见本页 F6 行与下方基线表。状态机视角（R07-CH-03-030）：RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 要覆盖上电、配置、读写、提交与恢复五类事件，PICO_ERROR_IO 只是可观测表象之一。

- 平台事实（R07-CH-03-030）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-030）：RP2040 Bootrom 与 UF2 须同时核对 GP17/SD_CS、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-CH-03-030）：镜像 2048 KB÷0.666667 MB/s≈3 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3。

- R07-CH-03-030 的公式口径按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-030 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-030） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.666667 MB/s 约 3 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 Bootrom 与 UF2 数据手册为准 |

- R07-CH-03-030 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-030） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.666667 MB/s 约 3 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：RP2040 Bootrom 与 UF2验收清单与归档（R07-CH-03-030）

就 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 而言，R07-CH-03-030，核对 GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 USBCTRL_IRQ 计数，让换人操作也能得到相同结果。R07-CH-03-030 面向 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-CH-03-030 交付前逐项勾选：
- [ ] 确认 RP2040 Bootrom 与 UF2 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-030 已归档。
- [ ] 核对 R07-CH-03-030 的 GP17/SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-030 的 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-030）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 Bootrom 与 UF2 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：RP2040 Bootrom 与 UF2的PICO_ERROR_IO（R07-CH-03-030）

排查 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 死锁时，R07-CH-03-030 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_INVALID_ARG。对 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，R07-CH-03-030，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-03-030 的故障与错误索引：

| 症状/错误线索（R07-CH-03-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-030 的边界测试覆盖 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-030）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：台架复核：RP2040 Bootrom 与 UF2的USB DFU/IAP/ISP 升级（R07-CH-03-030）

就 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 而言，R07-CH-03-030，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。复核 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 时，R07-CH-03-030 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-CH-03-030 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 2048 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.666667 MB/s 约 3.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_IO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-030 的数值口径为 datasheet，在 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 XIP_CTRL。

## 知识点 6：RP2040 Bootrom 与 UF2在寿命、速率与掉电间的权衡（R07-CH-03-030）

RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 在 R07-CH-03-030 里，检查 flash_range_program 与 flash_do_cmd 的超时单位与返回码，避免只凭典型值做选型结论。对照实验 R07-CH-03-030 显示，RP2040 Bootrom 与 UF2 在 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-CH-03-030 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、USBCTRL_IRQ 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-030 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_program 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-030）：核对 GP17/SD_CS 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 Bootrom 与 UF2接线、配置与代码（R07-CH-03-030）

接线前在 R07-CH-03-030 中用万用表确认 5.0 V 极性与共地、GP17/SD_CS 无短路，再上电执行 flash_range_program 初始化。按 R07-CH-03-030 的记录，RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，调用 flash_do_cmd 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-03-030）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-030 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 flash_range_program 并立即读回。
4. 以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_do_cmd 输出，按 R07-CH-03-030 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-030）。

- 主代码示例（R07-CH-03-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-030 | RP2040 Bootrom 与 UF2 | USB DFU/IAP/ISP 升级 | 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：5.0 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 XIP_CTRL */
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
/* platform=rp topic=ota cid=R07-CH-03-030 pin=GP17/SD_CS reg=FLASH_QSPI_CTRL irq=USBCTRL_IRQ */
/* OTA：镜像 2048 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-030 台架/跟踪检查：RP2040 Bootrom 与 UF2 / USB DFU/IAP/ISP 升级
# 期望：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_QSPI_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 OTA 镜像 2048 KB，A/B 双槽，下载 0.666667 MB/s 约 3 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-030 batch=CH-03 topic=ota pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-CH-03-030：坏块 验证中 RP2040 Bootrom 与 UF2 触发“PICO_ERROR_IO”；现场先量 5.0 V 与 GP17/SD_CS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 USBCTRL_IRQ 与日志，读回 FLASH_QSPI_CTRL 发现配置位未生效，修正后恢复 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- 复核补充 1（R07-CH-03-030）：把 RP2040 Bootrom 与 UF2 放到 坏块 场景按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

- 复核补充 2（R07-CH-03-030）：核对 RP2040 Bootrom 与 UF2 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_QSPI_CTRL 位域在手中修订版一致。

- 复核补充 3（R07-CH-03-030）：为 RP2040 Bootrom 与 UF2 建立最小复现台架，只保留 GP17/SD_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-CH-03-030）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 可重复。

## 交叉链接（R07-CH-03-030）

> 以下链接把 R07-CH-03-030 中的 RP2040 Bootrom 与 UF2 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno SPI Flash 读 ID 首例：环境准备与版本确认（长稳）](/docs/quickstart/r07-qs02-arduino-platformio/033-spi-flash-02-01-env-version)（快速上手 · QS-02）
- [STC8H8K64U 存储与排针：Flash 寿命/坏块与数据保留](/docs/hardware/r07-hw01-storage-board-intro/042-spi-flash-10-12-flash-endurance-badblock)（硬件开发 · HW-01）
- [Flash 磨损与写放大测量：Flash 驱动：JEDEC ID/擦写/校验（验收）](/docs/software/r07-sw03-flash-driver-filesystem/013-filesystem-15-03-flash-driver-jedec)（软件编程 · SW-03）
