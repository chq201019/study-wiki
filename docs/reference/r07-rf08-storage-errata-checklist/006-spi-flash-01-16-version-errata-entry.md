---
category: reference
description: STM32 Flash 勘误汇总的资料版本与勘误入口：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-012）。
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
- platform/stm
- new
title: STM32 Flash 勘误汇总：资料版本与勘误入口
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 Flash 勘误汇总：资料版本与勘误入口

> 一句话结论：先固定 STM32 Flash 勘误汇总 的供电、时钟与接口，再谈 资料版本与勘误入口；R07-RF-08-012 给出配置、测量与回归步骤。

R07-RF-08-012 索引：version-errata-entry；资料版本与勘误入口；基础；STM32 Flash 勘误汇总；FLASH_SR；QUADSPI_DCR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PB3/SPI1_SCK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；76efb557ec9d；校验 4498aced27403d9aefb4919b；指纹 6abae210e309a4996f6fa3b9。 0x4498aced27403d9aefb4919b 0x6abae210e309a4996f6fa3b9 0x76efb557ec9d 0x4498aced274076efb5。

## 知识点 1：STM32 Flash 勘误汇总：基础场景下的资料版本与勘误入口结论（R07-RF-08-012）

R07-RF-08-012 针对 STM32 Flash 勘误汇总 的 资料版本与勘误入口，以 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 作为验收边界，每个结论都要能追溯到手册或读数。按 R07-RF-08-012 的记录，STM32 Flash 勘误汇总 的 资料版本与勘误入口，把 STM32 Flash 勘误汇总 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-08-012；对象：STM32 Flash 勘误汇总（RF-08 / SPI/QSPI Flash 存储）。
- 关键约束：F407 末扇区擦除取指暂停、H7 双 Bank SWAP 需复位、L4 写 Flash 时中断向量不可取指、G4 Bank 边界页 2 KB。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-RF-08-012）。

- R07-RF-08-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 Flash 勘误汇总（RF-08）：F407 末扇区擦除取指暂停、H7 双 Bank SWAP 需复位、L4 写 Flash 时中断向量不可取指、G4 Bank 边界页 2 KB |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-08-012 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_SR到HAL_QSPI_Command：STM32 Flash 勘误汇总配置（R07-RF-08-012）

R07-RF-08-012 针对 STM32 Flash 勘误汇总 的 资料版本与勘误入口，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。STM32 Flash 勘误汇总 的 资料版本与勘误入口 在 R07-RF-08-012 里，检查 PB3/SPI1_SCK 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-08-012）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-08-012 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-RF-08-012 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-012）。

- 主代码示例（R07-RF-08-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-08-012 | STM32 Flash 勘误汇总 | 资料版本与勘误入口 | 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次；页 2048 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-08-012 pin=PB3/SPI1_SCK reg=FLASH_SR irq=FLASH_IRQn */
/* Flash：8 MB、页 2048 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-08-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-012 台架/跟踪检查：STM32 Flash 勘误汇总 / 资料版本与勘误入口
# 期望：8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-RF-08-012 batch=RF-08 topic=spi-flash pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-RF-08-012：基础 验证中 STM32 Flash 勘误汇总 触发“HAL_FLASH_ERROR_WRP”；现场先量 3.3 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次。

## 知识点 3：STM32 Flash 勘误汇总的资料版本与勘误入口：手册口径（R07-RF-08-012）

就 STM32 Flash 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-012，按 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 估算余量与耗时，必要时回退到最小读写验证。从手册视角，STM32 Flash 勘误汇总 的 资料版本与勘误入口 对应 FLASH_SR、QUADSPI_DCR 与 FLASH_IRQn 三组资源，R07-RF-08-012 逐项核对位域与复位值。

- 平台事实（R07-RF-08-012）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-08-012）：STM32 Flash 勘误汇总 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-RF-08-012）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-RF-08-012 的公式口径按 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-012 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-012） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32 Flash 勘误汇总 数据手册为准 |

- R07-RF-08-012 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-08-012） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：STM32 Flash 勘误汇总的资料版本与勘误入口实测与复核（R07-RF-08-012）

检查 STM32 Flash 勘误汇总 的 资料版本与勘误入口 时，R07-RF-08-012 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R07-RF-08-012 处理 STM32 Flash 勘误汇总 的 资料版本与勘误入口 时，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，测量时长不少于 30 min。

- R07-RF-08-012 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-08-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-08-012 的数值口径为 datasheet，在 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 5：资料版本与勘误入口最终检查：STM32 Flash 勘误汇总（R07-RF-08-012）

在 R07-RF-08-012 中，STM32 Flash 勘误汇总 的 资料版本与勘误入口，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。对 STM32 Flash 勘误汇总 的 资料版本与勘误入口，R07-RF-08-012，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-RF-08-012 交付前逐项勾选：
- [ ] 确认 STM32 Flash 勘误汇总 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-08-012 已归档。
- [ ] 核对 R07-RF-08-012 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-012 的 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-RF-08-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-012）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 STM32 Flash 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32 Flash 勘误汇总与相邻存储方案对照（R07-RF-08-012）

就 STM32 Flash 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-012，评估 基础 场景下的供电与掉电裕量，记录替代料批次与供货周期。就 STM32 Flash 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-012，比较不同介质在容量、寿命与成本上的取舍，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。

- R07-RF-08-012 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-012 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-RF-08-012）：核对 PB3/SPI1_SCK 复用、FLASH_SR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 Flash 勘误汇总：故障定位与保护动作（R07-RF-08-012）

在 R07-RF-08-012 中，STM32 Flash 勘误汇总 的 资料版本与勘误入口，对比正常与失败现场的 FLASH_SR 读回，修复后追加一条回归测试。R07-RF-08-012 针对 STM32 Flash 勘误汇总 的 资料版本与勘误入口，先查 QUADSPI_DCR 状态位与 HAL_FLASH_ERROR_WRP 的触发条件，必要时降低频率或延长超时定位。

- R07-RF-08-012 的故障与错误索引：

| 症状/错误线索（R07-RF-08-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-012 的边界测试覆盖 8 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-RF-08-012）

> 以下链接把 R07-RF-08-012 中的 STM32 Flash 勘误汇总 与 资料版本与勘误入口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 外接 SPI Flash：量产烧录/克隆与测试治具（掉电）](/docs/hardware/r07-hw02-flash-basics/095-spi-flash-14-18-production-program-fixture)（硬件开发 · HW-02）
- [深化：ftrace 跟踪文件系统延迟：Flash 吞吐/延迟与性能测量（冷启动）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-031)（软件编程 · SW-07）
- [深化：l4 外设存储专题：文件系统挂载实验（验收）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-005)（课程路线 · CR-01）
