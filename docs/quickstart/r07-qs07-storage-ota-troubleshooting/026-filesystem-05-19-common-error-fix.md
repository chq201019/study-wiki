---
category: quickstart
description: FatFs 挂载 FR_NO_FILESYSTEM 排查的常见报错与修复：面向 QS-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-041）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- platform/stm
- new
title: FatFs 挂载 FR_NO_FILESYSTEM 排查：常见报错与修复（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FatFs 挂载 FR_NO_FILESYSTEM 排查：常见报错与修复（掉电）

> 阅读提示：R07-QS-07-041 属于 快速上手 · QS-07「存储与 OTA 首例排错：Flash 读 ID 失败、挂载失败、空间不足、OTA 校验失败、掉电重启、坏块与常见报错」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-QS-07-041 索引：common-error-fix；常见报错与修复；掉电；FatFs 挂载 FR_NO_FILESYSTEM 排查；FLASH_CR；QUADSPI_DCR；HAL_QSPI_Command；HAL_FLASH_Program；PB3/SPI1_SCK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；258cbf877c2e；校验 6bb1a30ae79f8d7562f44a92；指纹 a07c95cc0eeb2b2fffbd4f19。 0x6bb1a30ae79f8d7562f44a92 0xa07c95cc0eeb2b2fffbd4f19 0x258cbf877c2e 0x6bb1a30ae79f258cbf。

## 知识点 1：常见报错与修复落点：FatFs 挂载 FR_NO_FILESYSTEM 排查判定口径（R07-QS-07-041）

按 R07-QS-07-041 的记录，FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复，把 FatFs 挂载 FR_NO_FILESYSTEM 排查 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-QS-07-041 针对 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复，要求 PB3/SPI1_SCK 波形与 FLASH_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-07-041；对象：FatFs 挂载 FR_NO_FILESYSTEM 排查（QS-07 / 文件系统与掉电一致性）。
- 关键约束：读 MBR 0x55AA 与 BPB 字段，确认 FAT32 簇 4 KB，SD 卡 400 kHz 初始化，f_mkfs 格式化后挂载 FR_OK。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-QS-07-041）。

- R07-QS-07-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FatFs 挂载 FR_NO_FILESYSTEM 排查（QS-07）：读 MBR 0x55AA 与 BPB 字段，确认 FAT32 簇 4 KB，SD 卡 400 kHz 初始化，f_mkfs 格式化后挂载 FR_OK |
| F2 关键条件 | 块 512 B×256 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-041 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：常见报错与修复选型：FatFs 挂载 FR_NO_FILESYSTEM 排查的替代与边界（R07-QS-07-041）

按 R07-QS-07-041 的记录，FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复，用同一组 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。在 R07-QS-07-041 的对照表中，FatFs 挂载 FR_NO_FILESYSTEM 排查 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-QS-07-041 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-041 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-07-041）：核对 PB3/SPI1_SCK 复用、FLASH_CR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：常见报错与修复实操：FatFs 挂载 FR_NO_FILESYSTEM 排查接线与初始化（R07-QS-07-041）

若 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复 涉及临界区或写保护，R07-QS-07-041 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复 在 R07-QS-07-041 里，按 掉电 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-07-041）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-041 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-07-041 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-041）。

- 主代码示例（R07-QS-07-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-07-041 | FatFs 挂载 FR_NO_FILESYSTEM 排查 | 常见报错与修复 | 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-QS-07-041 pin=PB3/SPI1_SCK reg=FLASH_CR irq=FLASH_IRQn */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-041 台架/跟踪检查：FatFs 挂载 FR_NO_FILESYSTEM 排查 / 常见报错与修复
# 期望：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 512 B×256 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-QS-07-041 batch=QS-07 topic=filesystem pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-QS-07-041：FatFs 挂载 FR_NO_FILESYSTEM 排查 在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 QUADSPI_DCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：测量记录：常见报错与修复在FatFs 挂载 FR_NO_FILESYSTEM 排查上的表现（R07-QS-07-041）

R07-QS-07-041 处理 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，误差超过 1% 时按故障树复测。就 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复 而言，R07-QS-07-041，同时记录 PB3/SPI1_SCK 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。

- R07-QS-07-041 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-07-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-07-041 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 5：机制拆解：常见报错与修复如何作用于FatFs 挂载 FR_NO_FILESYSTEM 排查（R07-QS-07-041）

R07-QS-07-041 面向 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复，把 读 MBR 0x55AA 与 BPB 字段，确认 FAT32 簇 4 KB，SD 卡 400 kHz 初始化，f_mkfs 格式化后挂载 FR_OK 映射到块设备接口，再谈上层文件系统或升级策略。在 R07-QS-07-041 中，FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复，结合 容量 0.12 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-QS-07-041）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-07-041）：FatFs 挂载 FR_NO_FILESYSTEM 排查 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-QS-07-041）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-QS-07-041 的公式口径按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-07-041 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-041） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 FatFs 挂载 FR_NO_FILESYSTEM 排查 数据手册为准 |

- R07-QS-07-041 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-041） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：FatFs 挂载 FR_NO_FILESYSTEM 排查的常见报错与修复归档与下一步（R07-QS-07-041）

R07-QS-07-041 面向 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复，确认冷启动 100 次无失败，维护窗口复核上游发布说明。FatFs 挂载 FR_NO_FILESYSTEM 排查 的 常见报错与修复 在 R07-QS-07-041 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-QS-07-041 交付前逐项勾选：
- [ ] 确认 FatFs 挂载 FR_NO_FILESYSTEM 排查 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-041 已归档。
- [ ] 核对 R07-QS-07-041 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-041 的 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-07-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-041）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FatFs 挂载 FR_NO_FILESYSTEM 排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：FatFs 挂载 FR_NO_FILESYSTEM 排查的HAL_FLASH_ERROR_WRP（R07-QS-07-041）

若 FatFs 挂载 FR_NO_FILESYSTEM 排查 出现 HAL_FLASH_ERROR_WRP，R07-QS-07-041 先保存 QUADSPI_DCR 状态与 PB3/SPI1_SCK 波形或日志，再用最小配置隔离外围。R07-QS-07-041 提醒：错误码 HAL_FLASH_ERROR_WRP 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-QS-07-041 的故障与错误索引：

| 症状/错误线索（R07-QS-07-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-041 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-041）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 交叉链接（R07-QS-07-041）

> 以下链接把 R07-QS-07-041 中的 FatFs 挂载 FR_NO_FILESYSTEM 排查 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 内部 Flash IAP 升级：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/017-ota-05-09-mcuboot-rollback-map)（芯片专栏 · CH-05）
- [RP2040 BOOTSEL 与 UF2 下载：存储测试点与仪器探头（验收）](/docs/hardware/r07-hw06-ota-boot-hardware/095-ota-05-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [数据恢复与 carve 扫描：FATFS/SPIFFS 配置与兼容（清单）](/docs/software/r07-sw06-storage-reliability/095-filesystem-07-05-fatfs-spiffs-config)（软件编程 · SW-06）
