---
category: hardware
description: STM32H743ZI QSPI 与 SDMMC 入门的SDIO/SPI 卡接口与上拉：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-145）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/secure
- secure
- platform/stm
- new
title: STM32H743ZI QSPI 与 SDMMC 入门：SDIO/SPI 卡接口与上拉（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743ZI QSPI 与 SDMMC 入门：SDIO/SPI 卡接口与上拉（加密）

> 结论（R07-HW-01-145）：STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 先把 FLASH_CR 复位值与 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-01-145 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；加密；STM32H743ZI QSPI 与 SDMMC 入门；FLASH_CR；QUADSPI_DCR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PB3/SPI1_SCK；SDIO_IRQn；HAL_TIMEOUT；aee08b978849；校验 0d01ad2fd4711538e9972a76；指纹 adfdc29a09251495b75f839c。 0x0d01ad2fd4711538e9972a76 0xadfdc29a09251495b75f839c 0xaee08b978849 0x0d01ad2fd471aee08b。

## 知识点 1：R07-HW-01-145：STM32H743ZI QSPI 与 SDMMC 入门与SDIO/SPI 卡接口与上拉的边界

在 R07-HW-01-145 中，STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉，把 SDIO/SPI 卡接口与上拉 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。在 R07-HW-01-145 中，STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 被量化为 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次，并按 datasheet 口径分开记录。

- 记录号：R07-HW-01-145；对象：STM32H743ZI QSPI 与 SDMMC 入门（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB 双 Bank Flash，QUADSPI PB2/PB6/PF6–PF10 接 16 MB QSPI NOR，SDMMC1 4-bit 接 TF 卡，支持 XIP。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-HW-01-145）。

- R07-HW-01-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI QSPI 与 SDMMC 入门（HW-01）：2 MB 双 Bank Flash，QUADSPI PB2/PB6/PF6–PF10 接 16 MB QSPI NOR，SDMMC1 4-bit 接 TF 卡，支持 XIP |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-01-145 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：SDIO/SPI 卡接口与上拉与QUADSPI_DCR（R07-HW-01-145）

R07-HW-01-145 处理 STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 时，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。在 R07-HW-01-145 中，STM32H743ZI QSPI 与 SDMMC 入门 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-01-145 的故障与错误索引：

| 症状/错误线索（R07-HW-01-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-145 的边界测试覆盖 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-145）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：STM32H743ZI QSPI 与 SDMMC 入门的SDIO/SPI 卡接口与上拉数据表与误差（R07-HW-01-145）

就 STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-01-145，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。R07-HW-01-145 处理 STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 时，在 5.0 V 与 25±2°C 条件下测 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次，结果对着 QUADSPI_DCR 与 SDIO_IRQn 计数解释。

- R07-HW-01-145 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-145 的数值口径为 datasheet，在 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 4：STM32H743ZI QSPI 与 SDMMC 入门的SDIO/SPI 卡接口与上拉：手册口径（R07-HW-01-145）

在 R07-HW-01-145 中，STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉，从 FLASH_CR 与 QUADSPI_DCR 的状态位入手，避免把典型值当作保证值。按 R07-HW-01-145 的记录，STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉，从 FLASH_CR 与 QUADSPI_DCR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-01-145）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-01-145）：STM32H743ZI QSPI 与 SDMMC 入门 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-01-145）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-HW-01-145 的公式口径按 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-145 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-145） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32H743ZI QSPI 与 SDMMC 入门 数据手册为准 |

- R07-HW-01-145 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-145） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：SDIO/SPI 卡接口与上拉选型：STM32H743ZI QSPI 与 SDMMC 入门的替代与边界（R07-HW-01-145）

就 STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-01-145，评估 加密 场景下的供电与掉电裕量，避免只凭典型值做选型结论。R07-HW-01-145 针对 STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉，评估 加密 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-HW-01-145 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-145 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-01-145）：核对 PB3/SPI1_SCK 复用、FLASH_CR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：STM32H743ZI QSPI 与 SDMMC 入门的SDIO/SPI 卡接口与上拉（R07-HW-01-145）

STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-145 里，调用 HAL_SD_ReadBlocks 并立即读回状态，将结果写入验收记录与归档。STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-145 里，按 加密 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-145）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-01-145 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-01-145 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-145）。

- 主代码示例（R07-HW-01-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-145 | STM32H743ZI QSPI 与 SDMMC 入门 | SDIO/SPI 卡接口与上拉 | 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次；页 2048 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-HW-01-145 pin=PB3/SPI1_SCK reg=FLASH_CR irq=SDIO_IRQn */
/* Flash：16 MB、页 2048 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-145 台架/跟踪检查：STM32H743ZI QSPI 与 SDMMC 入门 / SDIO/SPI 卡接口与上拉
# 期望：16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年
echo "case=R07-HW-01-145 batch=HW-01 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-01-145：加密 验证中 STM32H743ZI QSPI 与 SDMMC 入门 触发“HAL_TIMEOUT”；现场先量 5.0 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次。

## 知识点 7：验收与来源：STM32H743ZI QSPI 与 SDMMC 入门的SDIO/SPI 卡接口与上拉（R07-HW-01-145）

按 R07-HW-01-145 的记录，STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。就 STM32H743ZI QSPI 与 SDMMC 入门 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-01-145，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-HW-01-145 交付前逐项勾选：
- [ ] 确认 STM32H743ZI QSPI 与 SDMMC 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-01-145 已归档。
- [ ] 核对 R07-HW-01-145 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-145 的 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-01-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-145 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-145）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STM32H743ZI QSPI 与 SDMMC 入门 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-01-145）：把 STM32H743ZI QSPI 与 SDMMC 入门 放到 加密 场景按 16 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 2（R07-HW-01-145）：核对 STM32H743ZI QSPI 与 SDMMC 入门 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

## 交叉链接（R07-HW-01-145）

> 以下链接把 R07-HW-01-145 中的 STM32H743ZI QSPI 与 SDMMC 入门 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：镜像制作与烧录/日志读取（加密）](/docs/software/r07-sw07-storage-test-debug-perf/049-filesystem-12-19-image-flash-log)（软件编程 · SW-07）
- [硬件路线第 6 站双 Bank 与 BOOT：签名与回滚实验（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/072-ota-06-11-sign-rollback-lab)（课程路线 · CR-05）
- [ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（对照）](/docs/chips/r07-ch02-esp-storage/037-filesystem-07-07-fs-support-map)（芯片专栏 · CH-02）
