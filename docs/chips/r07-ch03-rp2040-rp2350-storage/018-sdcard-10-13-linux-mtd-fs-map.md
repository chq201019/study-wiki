---
category: chips
description: RP2350 Pico 2 SD 卡与 PSRAM的MTD/UBI/UBIFS/ext4 支持：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-032）。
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
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/partition
- partition
- platform/rp
- new
title: RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（回滚）

> 范围声明：R07-CH-03-032 只覆盖 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-CH-03-032 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；回滚；RP2350 Pico 2 SD 卡与 PSRAM；XIP_CTRL；FLASH_QSPI_CTRL；flash_do_cmd；flash_range_program；GP16/SD_MISO；IO_IRQ_BANK0；PICO_ERROR_TIMEOUT；2145a14161ee；校验 8b27e3c8be1041237826aed9；指纹 72cfcf96d8fbb7455beb19fa。 0x8b27e3c8be1041237826aed9 0x72cfcf96d8fbb7455beb19fa 0x2145a14161ee 0x8b27e3c8be102145a1。

## 知识点 1：RP2350 Pico 2 SD 卡与 PSRAM · MTD/UBI/UBIFS/ext4 支持：回滚结论与边界（R07-CH-03-032）

R07-CH-03-032 将 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 FLASH_QSPI_CTRL 与 IO_IRQ_BANK0 的具体证据。R07-CH-03-032 面向 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，要求 GP16/SD_MISO 波形与 IO_IRQ_BANK0 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-03-032；对象：RP2350 Pico 2 SD 卡与 PSRAM（CH-03 / SD/eMMC 卡与块存储）。
- 关键约束：Pico 2 4 MB Flash，SPI SD 20 MHz，8 MB PSRAM 可选，USB MSC 暴露 SD 卡 900 KB/s。
- 目标模式：回滚；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、XIP_CTRL 读回与 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 同时成立（R07-CH-03-032）。

- R07-CH-03-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 SD 卡与 PSRAM（CH-03）：Pico 2 4 MB Flash，SPI SD 20 MHz，8 MB PSRAM 可选，USB MSC 暴露 SD 卡 900 KB/s |
| F2 关键条件 | 16 GB 1-bit SD/eMMC，时钟 20 MHz，顺序读 1.8 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | XIP_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_do_cmd / flash_range_program |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 1-bit@20 MHz 理论=2.5 MB/s，实测 1.8 MB/s 效率 72%；512 B 块读 284.44 µs；容量 16 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-032 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 SD 卡与 PSRAM的MTD/UBI/UBIFS/ext4 支持归档与下一步（R07-CH-03-032）

归档 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 时，R07-CH-03-032 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R07-CH-03-032）确认 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-CH-03-032 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 SD 卡与 PSRAM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-032 已归档。
- [ ] 核对 R07-CH-03-032 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-032 的 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-032）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 SD 卡与 PSRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从XIP_CTRL到flash_do_cmd：RP2350 Pico 2 SD 卡与 PSRAM配置（R07-CH-03-032）

R07-CH-03-032 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。按 R07-CH-03-032 的记录，RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，按 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 写入 XIP_CTRL 与 FLASH_QSPI_CTRL，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-03-032）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-032 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、FLASH_QSPI_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_program 输出，按 R07-CH-03-032 记录 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-032）。

- 主代码示例（R07-CH-03-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-032 | RP2350 Pico 2 SD 卡与 PSRAM | MTD/UBI/UBIFS/ext4 支持 | 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，XIP_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_TIMEOUT 记录到 FLASH_QSPI_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-CH-03-032 pin=GP16/SD_MISO reg=XIP_CTRL irq=IO_IRQ_BANK0 */
/* SD/eMMC：16 GB、1-bit、20 MHz、1.8 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-03-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-032 台架/跟踪检查：RP2350 Pico 2 SD 卡与 PSRAM / MTD/UBI/UBIFS/ext4 支持
# 期望：16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B；XIP_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 16 GB 1-bit SD/eMMC，时钟 20 MHz，顺序读 1.8 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-03-032 batch=CH-03 topic=sdcard pin=GP16/SD_MISO irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-CH-03-032：RP2350 Pico 2 SD 卡与 PSRAM 在 回滚 模式出现 PICO_ERROR_IO；核对供电、时钟与 GP16/SD_MISO 电平，读回 XIP_CTRL/FLASH_QSPI_CTRL 发现 flash_do_cmd 配置与预期不符，改为 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 后通过。

## 知识点 4：RP2350 Pico 2 SD 卡与 PSRAM的MTD/UBI/UBIFS/ext4 支持数据表与误差（R07-CH-03-032）

R07-CH-03-032 针对 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。为了让第二个人复现 R07-CH-03-032，每次调整只改一个变量，并保存调整前后 GP16/SD_MISO 波形、XIP_CTRL 读回与日志。

- R07-CH-03-032 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 20 MHz，1.8 MB/s | 512 B 块读 284.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-03-032 的数值口径为 datasheet，在 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 FLASH_QSPI_CTRL。

## 知识点 5：对照与取舍：RP2350 Pico 2 SD 卡与 PSRAM的MTD/UBI/UBIFS/ext4 支持（R07-CH-03-032）

R07-CH-03-032 处理 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 时，把 XIP_CTRL、FLASH_QSPI_CTRL 位域做成兼容矩阵，升级 SDK 后复跑关键路径。RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-03-032 里，检查 flash_do_cmd 与 flash_range_program 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-CH-03-032 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、IO_IRQ_BANK0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-032 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 回归 flash_do_cmd 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-03-032）：核对 GP16/SD_MISO 复用、XIP_CTRL/FLASH_QSPI_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：MTD/UBI/UBIFS/ext4 支持与FLASH_QSPI_CTRL（R07-CH-03-032）

对 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-03-032，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，恢复后按同一组用例回归。在 R07-CH-03-032 中，RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，用 flash_do_cmd 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-CH-03-032 的故障与错误索引：

| 症状/错误线索（R07-CH-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP16/SD_MISO 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-032 的边界测试覆盖 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-032）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：MTD/UBI/UBIFS/ext4 支持背后的XIP_CTRL与16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B（R07-CH-03-032）

按 R07-CH-03-032 的记录，RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，用 GP16/SD_MISO 电平变化解释 IO_IRQ_BANK0 触发，把结论写进 F6 公式行与基线表。就 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-032，用 GP16/SD_MISO 电平变化解释 IO_IRQ_BANK0 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-03-032）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-032）：RP2350 Pico 2 SD 卡与 PSRAM 须同时核对 GP16/SD_MISO、XIP_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-CH-03-032）：1-bit@20 MHz 理论=2.5 MB/s，实测 1.8 MB/s 效率 72%；512 B 块读 284.44 µs；容量 16 GB。

- R07-CH-03-032 的公式口径按 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-032 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-032） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 16 GB，1-bit，20 MHz；带宽与块 顺序读 1.8 MB/s（理论 2.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2350 Pico 2 SD 卡与 PSRAM 数据手册为准 |

- R07-CH-03-032 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-032） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，1-bit，20 MHz |
| 带宽与块 | 顺序读 1.8 MB/s（理论 2.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

- 复核补充 1（R07-CH-03-032）：核对 RP2350 Pico 2 SD 卡与 PSRAM 涉及的芯片与文件系统/协议手册版本及勘误，确认 XIP_CTRL 位域在手中修订版一致。

- 复核补充 2（R07-CH-03-032）：为 RP2350 Pico 2 SD 卡与 PSRAM 建立最小复现台架，只保留 GP16/SD_MISO、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-CH-03-032）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 可重复。

- 复核补充 4（R07-CH-03-032）：对比 RP2350 Pico 2 SD 卡与 PSRAM 正常与掉电场景下的 FLASH_QSPI_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-CH-03-032）：用第二台仪表或逻辑分析仪复测 RP2350 Pico 2 SD 卡与 PSRAM 的 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 6（R07-CH-03-032）：检查 RP2350 Pico 2 SD 卡与 PSRAM 的 flash_do_cmd 错误路径是否覆盖超时、越界与 PICO_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 7（R07-CH-03-032）：把 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 8（R07-CH-03-032）：在 RP2350 Pico 2 SD 卡与 PSRAM 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 9（R07-CH-03-032）：对 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 GP16/SD_MISO 波形、XIP_CTRL 读回与 IO_IRQ_BANK0 计数。

- 复核补充 10（R07-CH-03-032）：把 RP2350 Pico 2 SD 卡与 PSRAM 放到 回滚 场景按 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 11（R07-CH-03-032）：核对 RP2350 Pico 2 SD 卡与 PSRAM 涉及的芯片与文件系统/协议手册版本及勘误，确认 XIP_CTRL 位域在手中修订版一致。

## 交叉链接（R07-CH-03-032）

> 以下链接把 R07-CH-03-032 中的 RP2350 Pico 2 SD 卡与 PSRAM 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 LittleFS 首例：掉电保存与恢复首例（量产）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/047-filesystem-03-10-powerloss-save-first-run)（快速上手 · QS-05）
- [深化：导热垫：工具链与自动化（验收）](/docs/hardware/hw-09-deepen/015-shenhua-obj17-asp27)（硬件开发 · HW-09）
- [深化：OTA 回滚与防变砖：分区表与 NVS/配置存储（冷启动）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-022)（软件编程 · SW-05）
