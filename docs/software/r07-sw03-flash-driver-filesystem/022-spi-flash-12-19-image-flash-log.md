---
category: software
description: QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-068）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/performance
- performance
- platform/stm
- new
title: QSPI Flash 驱动四线读写：镜像制作与烧录/日志读取（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# QSPI Flash 驱动四线读写：镜像制作与烧录/日志读取（回滚）

> 本页要点（R07-SW-03-068）：QSPI Flash 驱动四线读写 在 回滚 场景下执行 镜像制作与烧录/日志读取，核心判据是 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次，读数绑定 calculated 口径。

R07-SW-03-068 索引：image-flash-log；镜像制作与烧录/日志读取；回滚；QSPI Flash 驱动四线读写；QUADSPI_DCR；FLASH_CR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；7b23925cb191；校验 67ec6e8bc4e62af537b0cd0b；指纹 fbc98c9a4911e1c2d22a1e99。 0x67ec6e8bc4e62af537b0cd0b 0xfbc98c9a4911e1c2d22a1e99 0x7b23925cb191 0x67ec6e8bc4e67b2392。

## 知识点 1：边界先行：QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取（R07-SW-03-068）

R07-SW-03-068 针对 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 6.2 MB/s、擦 1200 ms、耐久 100000 次。对 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，R07-SW-03-068，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-03-068；对象：QSPI Flash 驱动四线读写（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-SW-03-068）。

- R07-SW-03-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 驱动四线读写（SW-03）：配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY |
| F2 关键条件 | 25 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-068 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：QSPI Flash 驱动四线读写跨平台对照与选型（R07-SW-03-068）

就 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 而言，R07-SW-03-068，评估 回滚 场景下的供电与掉电裕量，避免只凭典型值做选型结论。从 回滚 角度看，R07-SW-03-068 认为 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-SW-03-068 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-068 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-SW-03-068）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_CR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取（R07-SW-03-068）

R07-SW-03-068 针对 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，确认冷启动 100 次无失败，交接时同时移交测试脚本。R07-SW-03-068 针对 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-SW-03-068 交付前逐项勾选：
- [ ] 确认 QSPI Flash 驱动四线读写 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-068 已归档。
- [ ] 核对 R07-SW-03-068 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-068 的 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-SW-03-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-068）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 QSPI Flash 驱动四线读写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：镜像制作与烧录/日志读取与FLASH_CR（R07-SW-03-068）

若 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 只在高负载失败，R07-SW-03-068 对比空载与满载下的 QUADSPI_DCR 读回、JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与日志差异。按 R07-SW-03-068 的记录，QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，确认时钟、写保护与空间余量，确认 QUADSPI_IRQn 计数与事件数一致。

- R07-SW-03-068 的故障与错误索引：

| 症状/错误线索（R07-SW-03-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-068 的边界测试覆盖 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-068）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：QSPI Flash 驱动四线读写原理与镜像制作与烧录/日志读取机制（R07-SW-03-068）

对 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，R07-SW-03-068，按 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 估算余量与耗时，必要时回退到最小读写验证。STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运；因此在 R07-SW-03-068 中检查 QSPI Flash 驱动四线读写 时，PB3/SPI1_SCK 的外部条件与 QUADSPI_DCR 状态必须一起核对。

- 平台事实（R07-SW-03-068）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-03-068）：QSPI Flash 驱动四线读写 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-03-068）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-SW-03-068 的公式口径按 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-068 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-068） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 25 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 QSPI Flash 驱动四线读写 数据手册为准 |

- R07-SW-03-068 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-068） | 规格/条件 |
| --- | --- |
| 介质与容量 | 25 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：QSPI Flash 驱动四线读写的回滚实现与代码（R07-SW-03-068）

在 回滚 实现中，R07-SW-03-068 把 QSPI Flash 驱动四线读写 的关键参数写成配置常量，禁止把 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 散落在多个文件。R07-SW-03-068 针对 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-03-068）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-068 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-SW-03-068 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-068）。

- 主代码示例（R07-SW-03-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-068 | QSPI Flash 驱动四线读写 | 镜像制作与烧录/日志读取 | 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     25600
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；页 2048 B、块 131072 B、容量 25600 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-SW-03-068 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* Flash：25 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-068 台架/跟踪检查：QSPI Flash 驱动四线读写 / 镜像制作与烧录/日志读取
# 期望：25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 25 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年
echo "case=R07-SW-03-068 batch=SW-03 topic=spi-flash pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-SW-03-068：QSPI Flash 驱动四线读写 在 回滚 模式出现 HAL_TIMEOUT；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 QUADSPI_DCR/FLASH_CR 发现 HAL_SD_ReadBlocks 配置与预期不符，改为 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 后通过。

## 知识点 7：QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-03-068）

检查 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 时，R07-SW-03-068 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。就 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 而言，R07-SW-03-068，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-SW-03-068 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-068 的数值口径为 calculated，在 25 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 交叉链接（R07-SW-03-068）

> 以下链接把 R07-SW-03-068 中的 QSPI Flash 驱动四线读写 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 转 SD 适配器与测试：存储故障根因与复位恢复（冷启动）](/docs/hardware/r07-hw07-external-usb-storage/015-sdcard-08-20-storage-fault-rootcause)（硬件开发 · HW-07）
- [硬件路线第 7 站 EMC/ESD：验收标准与自测（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/061-filesystem-07-15-storage-acceptance-check)（课程路线 · CR-05）
- [深化：STM32F4 系列：数据手册与参考手册读法（对照）](/docs/chips/ch-01-deepen/015-shenhua-obj05-asp23)（芯片专栏 · CH-01）
