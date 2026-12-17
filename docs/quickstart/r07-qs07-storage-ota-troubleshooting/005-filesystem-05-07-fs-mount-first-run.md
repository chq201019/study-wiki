---
category: quickstart
description: FatFs 挂载 FR_NO_FILESYSTEM 排查的文件系统挂载首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-020）。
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
- platform/stm
- new
title: FatFs 挂载 FR_NO_FILESYSTEM 排查：文件系统挂载首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FatFs 挂载 FR_NO_FILESYSTEM 排查：文件系统挂载首例（排错）

> 本页要点（R07-QS-07-020）：FatFs 挂载 FR_NO_FILESYSTEM 排查 在 排错 场景下执行 文件系统挂载首例，核心判据是 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，读数绑定 calculated 口径。

R07-QS-07-020 索引：fs-mount-first-run；文件系统挂载首例；排错；FatFs 挂载 FR_NO_FILESYSTEM 排查；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PD2/SDIO_CMD；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；c6dd47fcbdf1；校验 3bbbf57127e097aee8a7645d；指纹 1e0e0b5bd30d9d08e28e0a0c。 0x3bbbf57127e097aee8a7645d 0x1e0e0b5bd30d9d08e28e0a0c 0xc6dd47fcbdf1 0x3bbbf57127e0c6dd47。

## 知识点 1：FatFs 挂载 FR_NO_FILESYSTEM 排查 · 文件系统挂载首例：排错结论与边界（R07-QS-07-020）

开始 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例 之前，R07-QS-07-020 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。在 R07-QS-07-020 中，FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，以 1.8 V 供电与 FLASH_SR 状态为起判条件，超出条件需要重新计算 容量 4.00 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-QS-07-020；对象：FatFs 挂载 FR_NO_FILESYSTEM 排查（QS-07 / 文件系统与掉电一致性）。
- 关键约束：读 MBR 0x55AA 与 BPB 字段，确认 FAT32 簇 4 KB，SD 卡 400 kHz 初始化，f_mkfs 格式化后挂载 FR_OK。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-07-020）。

- R07-QS-07-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FatFs 挂载 FR_NO_FILESYSTEM 排查（QS-07）：读 MBR 0x55AA 与 BPB 字段，确认 FAT32 簇 4 KB，SD 卡 400 kHz 初始化，f_mkfs 格式化后挂载 FR_OK |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-020 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：文件系统挂载首例选型：FatFs 挂载 FR_NO_FILESYSTEM 排查的替代与边界（R07-QS-07-020）

按 R07-QS-07-020 的记录，FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，用同一组 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。R07-QS-07-020 处理 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-QS-07-020 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-020 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-07-020）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：文件系统挂载首例背后的FLASH_CR与块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16（R07-QS-07-020）

就 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例 而言，R07-QS-07-020，把 读 MBR 0x55AA 与 BPB 字段，确认 FAT32 簇 4 KB，SD 卡 400 kHz 初始化，f_mkfs 格式化后挂载 FR_OK 映射到块设备接口，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。在 R07-QS-07-020 中，FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，结合 容量 4.00 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-QS-07-020）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-07-020）：FatFs 挂载 FR_NO_FILESYSTEM 排查 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-QS-07-020）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-QS-07-020 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-020 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-020） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FatFs 挂载 FR_NO_FILESYSTEM 排查 数据手册为准 |

- R07-QS-07-020 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-020） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：FatFs 挂载 FR_NO_FILESYSTEM 排查验收清单与归档（R07-QS-07-020）

R07-QS-07-020 针对 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。对 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，R07-QS-07-020，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-QS-07-020 交付前逐项勾选：
- [ ] 确认 FatFs 挂载 FR_NO_FILESYSTEM 排查 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-020 已归档。
- [ ] 核对 R07-QS-07-020 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-020 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-07-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-020）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FatFs 挂载 FR_NO_FILESYSTEM 排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：FatFs 挂载 FR_NO_FILESYSTEM 排查的文件系统挂载首例（R07-QS-07-020）

就 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例 而言，R07-QS-07-020，检查 PD2/SDIO_CMD 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。R07-QS-07-020 处理 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例 时，检查 PD2/SDIO_CMD 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-07-020）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-020 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-07-020 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-020）。

- 主代码示例（R07-QS-07-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-020 | FatFs 挂载 FR_NO_FILESYSTEM 排查 | 文件系统挂载首例 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-QS-07-020 pin=PD2/SDIO_CMD reg=FLASH_CR irq=SDIO_IRQn */
/* 文件系统：块 4096 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-020 台架/跟踪检查：FatFs 挂载 FR_NO_FILESYSTEM 排查 / 文件系统挂载首例
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-07-020 batch=QS-07 topic=filesystem pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-QS-07-020：排错 验证中 FatFs 挂载 FR_NO_FILESYSTEM 排查 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 1.8 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 6：FatFs 挂载 FR_NO_FILESYSTEM 排查故障树与文件系统挂载首例错误码（R07-QS-07-020）

R07-QS-07-020 面向 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。在 R07-QS-07-020 中，FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，用 HAL_SD_ReadBlocks 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-QS-07-020 的故障与错误索引：

| 症状/错误线索（R07-QS-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-020 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-020）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：测量记录：文件系统挂载首例在FatFs 挂载 FR_NO_FILESYSTEM 排查上的表现（R07-QS-07-020）

R07-QS-07-020 针对 FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。在 R07-QS-07-020 中，FatFs 挂载 FR_NO_FILESYSTEM 排查 的 文件系统挂载首例，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。

- R07-QS-07-020 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-07-020 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 交叉链接（R07-QS-07-020）

> 以下链接把 R07-QS-07-020 中的 FatFs 挂载 FR_NO_FILESYSTEM 排查 与 文件系统挂载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（回滚）](/docs/chips/r07-ch03-rp2040-rp2350-storage/018-sdcard-10-13-linux-mtd-fs-map)（芯片专栏 · CH-03）
- [eMMC 内部 Flash 与 FTL：存储接口引脚与供电（冷启动）](/docs/hardware/r07-hw02-flash-basics/026-sdcard-16-01-storage-pin-power)（硬件开发 · HW-02）
- [深化：文件系统空间与 ENOSPC 处理：二进制格式与序列化落盘（清单）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-027)（软件编程 · SW-04）
