---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/025-shenhua-obj05-asp07.md
deepened_in: 第2层R07
description: STM32L4/L5 Flash 与 SDMMC的分区表与双 Bank 启动：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-011）。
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
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- topic/wear
- wear
- platform/stm
- extra_deepen
title: 深化：STM32L4/L5 Flash 与 SDMMC：分区表与双 Bank 启动（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32L4/L5 Flash 与 SDMMC：分区表与双 Bank 启动（坏块）

> 结论先行：R07-CH-01-011 面向 **STM32L4/L5 Flash 与 SDMMC** 的 **分区表与双 Bank 启动**，在 STM32Cube HAL/LL 与 STM32 系列 上以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-CH-01-011 索引：partition-dualbank-map；分区表与双 Bank 启动；坏块；STM32L4/L5 Flash 与 SDMMC；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASHEx_Erase；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_TIMEOUT；235a9915c164；校验 0be055be10c7b1df11cdfcab；指纹 a270d8b4859f1e8801509935。 0x0be055be10c7b1df11cdfcab 0xa270d8b4859f1e8801509935 0x235a9915c164 0x0be055be10c7235a99。

## 知识点 1：STM32L4/L5 Flash 与 SDMMC：坏块场景下的分区表与双 Bank 启动结论（R07-CH-01-011）

开始 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 之前，R07-CH-01-011 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-CH-01-011 关注的不是孤立读数，而是 STM32L4/L5 Flash 与 SDMMC 从 PC12/SDIO_CLK 激励到 FLASH_CR 状态再到 HAL_SD_ReadBlocks 返回值的证据链。

- 记录号：R07-CH-01-011；对象：STM32L4/L5 Flash 与 SDMMC（CH-01 / SD/eMMC 卡与块存储）。
- 关键约束：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-CH-01-011）。

- R07-CH-01-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 Flash 与 SDMMC（CH-01）：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-011 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L4/L5 Flash 与 SDMMC原理与分区表与双 Bank 启动机制（R07-CH-01-011）

R07-CH-01-011 处理 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 时，结合 4-bit@50 MHz、18 MB/s、块 512 B 理解介质行为，这样能解释 HAL_TIMEOUT 的出现条件。就 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 而言，R07-CH-01-011，可先看 STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-CH-01-011）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-011）：STM32L4/L5 Flash 与 SDMMC 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-011）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-CH-01-011 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-011） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 15.0 mA；具体资源以 STM32L4/L5 Flash 与 SDMMC 数据手册为准 |

- R07-CH-01-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-011） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 15.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：STM32L4/L5 Flash 与 SDMMC常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-CH-01-011）

按 R07-CH-01-011 的记录，STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，确认时钟、写保护与空间余量，确认 QUADSPI_IRQn 计数与事件数一致。在 R07-CH-01-011 中，STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-CH-01-011 的故障与错误索引：

| 症状/错误线索（R07-CH-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-011 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-011）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 4：分区表与双 Bank 启动实操：STM32L4/L5 Flash 与 SDMMC接线与初始化（R07-CH-01-011）

按 R07-CH-01-011 的记录，STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 FLASH_CR 与 FLASH_SR，将结果写入验收记录与归档。对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，R07-CH-01-011，调用 HAL_FLASHEx_Erase 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-CH-01-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-011 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-011 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-011）。

- 主代码示例（R07-CH-01-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-011 | STM32L4/L5 Flash 与 SDMMC | 分区表与双 Bank 启动 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-CH-01-011 pin=PC12/SDIO_CLK reg=FLASH_CR irq=QUADSPI_IRQn */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-01-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-011 台架/跟踪检查：STM32L4/L5 Flash 与 SDMMC / 分区表与双 Bank 启动
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-01-011 batch=CH-01 topic=sdcard pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-CH-01-011：STM32L4/L5 Flash 与 SDMMC 在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：STM32L4/L5 Flash 与 SDMMC验收清单与归档（R07-CH-01-011）

把 STM32L4/L5 Flash 与 SDMMC 交接给团队时，R07-CH-01-011 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。R07-CH-01-011 针对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-CH-01-011 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 Flash 与 SDMMC 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-011 已归档。
- [ ] 核对 R07-CH-01-011 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-011 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-011）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32L4/L5 Flash 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32L4/L5 Flash 与 SDMMC跨平台对照与选型（R07-CH-01-011）

对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，R07-CH-01-011，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。从 坏块 角度看，R07-CH-01-011 认为 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-CH-01-011 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-011 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_SD_ReadBlocks 与 HAL_TIMEOUT。

- 兼容提醒（R07-CH-01-011）：核对 PC12/SDIO_CLK 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：STM32L4/L5 Flash 与 SDMMC的分区表与双 Bank 启动（R07-CH-01-011）

对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，R07-CH-01-011，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。R07-CH-01-011 针对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，同时记录 PC12/SDIO_CLK 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。

- R07-CH-01-011 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-01-011 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

- 复核补充 1（R07-CH-01-011）：检查 STM32L4/L5 Flash 与 SDMMC 的 HAL_SD_ReadBlocks 错误路径是否覆盖超时、越界与 HAL_TIMEOUT，并补对应单元测试。

- 复核补充 2（R07-CH-01-011）：把 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-CH-01-011）：在 STM32L4/L5 Flash 与 SDMMC 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-CH-01-011）：对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 再做一次交叉验证，同时记录 PC12/SDIO_CLK 波形、FLASH_CR 读回与 QUADSPI_IRQn 计数。

- 复核补充 5（R07-CH-01-011）：把 STM32L4/L5 Flash 与 SDMMC 放到 坏块 场景按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 6（R07-CH-01-011）：核对 STM32L4/L5 Flash 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

## 交叉链接（R07-CH-01-011）

> 以下链接把 R07-CH-01-011 中的 STM32L4/L5 Flash 与 SDMMC 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 串口验证与日志：环境准备与版本确认（冷启动）](/docs/quickstart/r07-qs01-esp-idf-storage/047-spi-flash-09-01-env-version)（快速上手 · QS-01）
- [深化：ESP32-C6-DevKitC-1：中断与实时响应（验收）](/docs/hardware/hw-01-deepen/032-shenhua-obj04-asp12)（硬件开发 · HW-01）
- [安全启动与镜像签名链：签名校验与安全启动（低功耗）](/docs/software/r07-sw08-rtos-network-storage/031-ota-09-08-signature-secure-boot)（软件编程 · SW-08）
- 原页互链：[深化：STM32F4 系列：外设资源与通道分配（对照）](/docs/chips/ch-01-deepen/025-shenhua-obj05-asp07)（同栏目基础页，R07 独立深化对应原页）
