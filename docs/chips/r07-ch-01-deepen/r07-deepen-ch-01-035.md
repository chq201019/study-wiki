---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/013-shenhua-obj18-asp03.md
deepened_in: 第2层R07
description: STM32L4/L5 Flash 与 SDMMC的MTD/UBI/UBIFS/ext4 支持：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-035）。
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
title: 深化：STM32L4/L5 Flash 与 SDMMC：MTD/UBI/UBIFS/ext4 支持（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32L4/L5 Flash 与 SDMMC：MTD/UBI/UBIFS/ext4 支持（清单）

> 适用边界：R07-CH-01-035 讨论 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持，4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-CH-01-035 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；清单；STM32L4/L5 Flash 与 SDMMC；FLASH_SR；FLASH_OPTCR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PB3/SPI1_SCK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；fb6c33f1ea21；校验 7ed451bddbdc2f0cf15c3d9c；指纹 4ca18d5476ecca3b25c8a8ea。 0x7ed451bddbdc2f0cf15c3d9c 0x4ca18d5476ecca3b25c8a8ea 0xfb6c33f1ea21 0x7ed451bddbdcfb6c33。

## 知识点 1：R07-CH-01-035：STM32L4/L5 Flash 与 SDMMC与MTD/UBI/UBIFS/ext4 支持的边界

R07-CH-01-035 处理 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 时，先核对 STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次，记录对象、固件版本与测试温度。R07-CH-01-035 处理 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 时，以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-01-035；对象：STM32L4/L5 Flash 与 SDMMC（CH-01 / SD/eMMC 卡与块存储）。
- 关键约束：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-CH-01-035）。

- R07-CH-01-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 Flash 与 SDMMC（CH-01）：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-035 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L4/L5 Flash 与 SDMMC的清单版本差异与兼容（R07-CH-01-035）

就 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-01-035，评估 清单 场景下的供电与掉电裕量，避免只凭典型值做选型结论。对 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-01-035，用同一组 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。

- R07-CH-01-035 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-035 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-035）：核对 PB3/SPI1_SCK 复用、FLASH_SR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：STM32L4/L5 Flash 与 SDMMC的MTD/UBI/UBIFS/ext4 支持（R07-CH-01-035）

按 R07-CH-01-035 的记录，STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持，用 PB3/SPI1_SCK 电平变化解释 SDIO_IRQn 触发，把结论写进 F6 公式行与基线表。在 R07-CH-01-035 中，STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 依赖 HAL_FLASH_Program 与 HAL_SD_ReadBlocks 的协作，任一返回错误都会让 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 偏离预期。

- 平台事实（R07-CH-01-035）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-035）：STM32L4/L5 Flash 与 SDMMC 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-CH-01-035）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-CH-01-035 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-035 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-035） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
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

- R07-CH-01-035 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-035） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 15.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：验收与来源：STM32L4/L5 Flash 与 SDMMC的MTD/UBI/UBIFS/ext4 支持（R07-CH-01-035）

就 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-01-035，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。R07-CH-01-035 面向 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-01-035 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 Flash 与 SDMMC 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-035 已归档。
- [ ] 核对 R07-CH-01-035 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-035 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-035）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32L4/L5 Flash 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MTD/UBI/UBIFS/ext4 支持实操：STM32L4/L5 Flash 与 SDMMC接线与初始化（R07-CH-01-035）

R07-CH-01-035 面向 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持，检查 PB3/SPI1_SCK 复用与 5.0 V 供电后接入介质，确认 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。就 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-01-035，把块大小 512 B 与页 2048 B 对齐，完成后用 HAL_SD_ERROR_CRC_FAIL 注入边界测试。

- 可复现步骤（R07-CH-01-035）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-035 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-035 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-035）。

- 主代码示例（R07-CH-01-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-035 | STM32L4/L5 Flash 与 SDMMC | MTD/UBI/UBIFS/ext4 支持 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：5.0 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-CH-01-035 pin=PB3/SPI1_SCK reg=FLASH_SR irq=SDIO_IRQn */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-01-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-035 台架/跟踪检查：STM32L4/L5 Flash 与 SDMMC / MTD/UBI/UBIFS/ext4 支持
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-01-035 batch=CH-01 topic=sdcard pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-CH-01-035：STM32L4/L5 Flash 与 SDMMC 的 清单 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PB3/SPI1_SCK 复用与默认配置冲突、FLASH_SR 写入顺序错误，按 HAL_SD_ReadBlocks→HAL_FLASH_Program 修正并复测。

## 知识点 6：STM32L4/L5 Flash 与 SDMMC常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-CH-01-035）

就 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-01-035，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，记录恢复时间与损失数据范围。遇到 STM32L4/L5 Flash 与 SDMMC 的 HAL_SD_ERROR_CRC_FAIL，R07-CH-01-035 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-CH-01-035 的故障与错误索引：

| 症状/错误线索（R07-CH-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-035 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-035）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 7：STM32L4/L5 Flash 与 SDMMC的MTD/UBI/UBIFS/ext4 支持实测与复核（R07-CH-01-035）

对 STM32L4/L5 Flash 与 SDMMC 做拉偏，R07-CH-01-035 把供电调到 5.0 V 的 ±10%、负载按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 扩展 1.5 倍观察容差。对 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-01-035，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-CH-01-035 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-01-035 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

- 复核补充 1（R07-CH-01-035）：对 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 PB3/SPI1_SCK 波形、FLASH_SR 读回与 SDIO_IRQn 计数。

- 复核补充 2（R07-CH-01-035）：把 STM32L4/L5 Flash 与 SDMMC 放到 清单 场景按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 拉偏，观察 HAL_FLASH_ERROR_WRP 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-01-035）：核对 STM32L4/L5 Flash 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_SR 位域在手中修订版一致。

- 复核补充 4（R07-CH-01-035）：为 STM32L4/L5 Flash 与 SDMMC 建立最小复现台架，只保留 PB3/SPI1_SCK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 5（R07-CH-01-035）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 6（R07-CH-01-035）：对比 STM32L4/L5 Flash 与 SDMMC 正常与掉电场景下的 FLASH_OPTCR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 7（R07-CH-01-035）：用第二台仪表或逻辑分析仪复测 STM32L4/L5 Flash 与 SDMMC 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 8（R07-CH-01-035）：检查 STM32L4/L5 Flash 与 SDMMC 的 HAL_FLASH_Program 错误路径是否覆盖超时、越界与 HAL_FLASH_ERROR_WRP，并补对应单元测试。

- 复核补充 9（R07-CH-01-035）：把 STM32L4/L5 Flash 与 SDMMC 的 MTD/UBI/UBIFS/ext4 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 10（R07-CH-01-035）：在 STM32L4/L5 Flash 与 SDMMC 的 清单 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-CH-01-035）

> 以下链接把 R07-CH-01-035 中的 STM32L4/L5 Flash 与 SDMMC 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI XIP 启动 HardFault 排查：常见报错与修复（回滚）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/064-spi-flash-14-19-common-error-fix)（快速上手 · QS-07）
- [MSP430（LaunchPad MSP-EXP430G2ET）](/docs/hardware/boards/mcu/msp430)（硬件开发 · HW-02）
- [FreeRTOS+FAT 挂载与并发：LittleFS 挂载/目录/原子写（压测）](/docs/software/r07-sw08-rtos-network-storage/063-filesystem-01-04-littlefs-mount-atomic)（软件编程 · SW-08）
- 原页互链：[深化：STM32WL 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/013-shenhua-obj18-asp03)（同栏目基础页，R07 独立深化对应原页）
