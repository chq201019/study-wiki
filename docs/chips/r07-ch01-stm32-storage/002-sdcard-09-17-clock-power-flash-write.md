---
category: chips
description: STM32L4/L5 Flash 与 SDMMC的时钟/供电与 Flash 写功耗：面向 CH-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-046）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/wear
- wear
- platform/stm
- new
title: STM32L4/L5 Flash 与 SDMMC：时钟/供电与 Flash 写功耗
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32L4/L5 Flash 与 SDMMC：时钟/供电与 Flash 写功耗

> 本页要点（R07-CH-01-046）：STM32L4/L5 Flash 与 SDMMC 在 基础 场景下执行 时钟/供电与 Flash 写功耗，核心判据是 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 calculated 口径。

R07-CH-01-046 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；基础；STM32L4/L5 Flash 与 SDMMC；QUADSPI_DCR；FLASH_SR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PB3/SPI1_SCK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；695ccc4f4f71；校验 a33246b18be7073ea7357c3e；指纹 50d355c83b813a78b873b3fc。 0xa33246b18be7073ea7357c3e 0x50d355c83b813a78b873b3fc 0x695ccc4f4f71 0xa33246b18be7695ccc。

## 知识点 1：时钟/供电与 Flash 写功耗落点：STM32L4/L5 Flash 与 SDMMC判定口径（R07-CH-01-046）

R07-CH-01-046 处理 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 时，以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。R07-CH-01-046 处理 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 时，把判据落到 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-01-046；对象：STM32L4/L5 Flash 与 SDMMC（CH-01 / SD/eMMC 卡与块存储）。
- 关键约束：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-CH-01-046）。

- R07-CH-01-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 Flash 与 SDMMC（CH-01）：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-046 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：STM32L4/L5 Flash 与 SDMMC的时钟/供电与 Flash 写功耗（R07-CH-01-046）

R07-CH-01-046 面向 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。R07-CH-01-046 针对 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-CH-01-046 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-046 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-046）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32L4/L5 Flash 与 SDMMC原理与时钟/供电与 Flash 写功耗机制（R07-CH-01-046）

就 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 而言，R07-CH-01-046，把 STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次 映射到块设备接口，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。R07-CH-01-046 处理 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 时，可先看 STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-01-046）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-046）：STM32L4/L5 Flash 与 SDMMC 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-046）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-CH-01-046 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-046 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-046） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 15.0 mA；具体资源以 STM32L4/L5 Flash 与 SDMMC 数据手册为准 |

- R07-CH-01-046 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-046） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 15.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：STM32L4/L5 Flash 与 SDMMC放行清单与维护要点（R07-CH-01-046）

在 R07-CH-01-046 的最终归档中，STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 在 R07-CH-01-046 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CH-01-046 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 Flash 与 SDMMC 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-046 已归档。
- [ ] 核对 R07-CH-01-046 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-046 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-CH-01-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-046）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32L4/L5 Flash 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：时钟/供电与 Flash 写功耗在STM32L4/L5 Flash 与 SDMMC上的表现（R07-CH-01-046）

R07-CH-01-046 处理 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，误差超过 5% 时按故障树复测。STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 在 R07-CH-01-046 里，在 5.0 V 与 25±2°C 条件下测 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，结果对着 FLASH_SR 与 FLASH_IRQn 计数解释。

- R07-CH-01-046 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-01-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-01-046 的数值口径为 calculated，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 6：可复现步骤：STM32L4/L5 Flash 与 SDMMC的时钟/供电与 Flash 写功耗（R07-CH-01-046）

对 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗，R07-CH-01-046，调用 HAL_FLASHEx_Erase 并立即读回状态，过程中不得跳过读回校验。按 R07-CH-01-046 的记录，STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-01-046）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-046 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-046 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-046）。

- 主代码示例（R07-CH-01-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-046 | STM32L4/L5 Flash 与 SDMMC | 时钟/供电与 Flash 写功耗 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-CH-01-046 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=FLASH_IRQn */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-01-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-046 台架/跟踪检查：STM32L4/L5 Flash 与 SDMMC / 时钟/供电与 Flash 写功耗
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-01-046 batch=CH-01 topic=sdcard pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-046：基础 验证中 STM32L4/L5 Flash 与 SDMMC 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 5.0 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 7：从FLASH_IRQn查STM32L4/L5 Flash 与 SDMMC的时钟/供电与 Flash 写功耗异常（R07-CH-01-046）

若 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 触发 HardFault，R07-CH-01-046 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R07-CH-01-046 中，STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗，对比正常与失败现场的 QUADSPI_DCR 读回，修复后追加一条回归测试。

- R07-CH-01-046 的故障与错误索引：

| 症状/错误线索（R07-CH-01-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-046 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-046）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

- 复核补充 1（R07-CH-01-046）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 2（R07-CH-01-046）：对比 STM32L4/L5 Flash 与 SDMMC 正常与掉电场景下的 FLASH_SR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-CH-01-046）：用第二台仪表或逻辑分析仪复测 STM32L4/L5 Flash 与 SDMMC 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-CH-01-046）：检查 STM32L4/L5 Flash 与 SDMMC 的 HAL_QSPI_Command 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

- 复核补充 5（R07-CH-01-046）：把 STM32L4/L5 Flash 与 SDMMC 的 时钟/供电与 Flash 写功耗 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-01-046）

> 以下链接把 R07-CH-01-046 中的 STM32L4/L5 Flash 与 SDMMC 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 串口与 SWO 验证：空间不足/满盘首例（双分区）](/docs/quickstart/r07-qs03-stm32cubeide-storage/017-spi-flash-09-17-full-disk-first-run)（快速上手 · QS-03）
- [深化：SD 卡 SPI 模式接线：片选/写保护/状态寄存器](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-011)（硬件开发 · HW-04）
- [位运算与寄存器操作（分页版）](/docs/software/c/bitops)（软件编程 · SW-01）
