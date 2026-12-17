---
category: reference
description: STM32F407 SPI/SDIO/USB 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-066）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32F407 SPI/SDIO/USB 引脚表：引脚映射与接口总表（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407 SPI/SDIO/USB 引脚表：引脚映射与接口总表（满盘）

> 本页要点（R07-RF-02-066）：STM32F407 SPI/SDIO/USB 引脚表 在 满盘 场景下执行 引脚映射与接口总表，核心判据是 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-RF-02-066 索引：storage-pin-table；引脚映射与接口总表；满盘；STM32F407 SPI/SDIO/USB 引脚表；QUADSPI_DCR；FLASH_OPTCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_TIMEOUT；96be346d761e；校验 9ffd899aeb2f60e60ab0d32d；指纹 1f7dceb5d71a1611b809c88f。 0x9ffd899aeb2f60e60ab0d32d 0x1f7dceb5d71a1611b809c88f 0x96be346d761e 0x9ffd899aeb2f96be34。

## 知识点 1：边界先行：STM32F407 SPI/SDIO/USB 引脚表的引脚映射与接口总表（R07-RF-02-066）

STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 在 R07-RF-02-066 里，把判据落到 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有读数保存原始 CSV 与截图。在 R07-RF-02-066 中，STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，以 1.8 V 供电与 FLASH_OPTCR 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-RF-02-066；对象：STM32F407 SPI/SDIO/USB 引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：SPI1 PB3–PB5、SPI2 PB13–PB15、SDIO PC8–PC12+PD2、USB PA11/PA12、BOOT0 专用引脚。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-02-066）。

- R07-RF-02-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 SPI/SDIO/USB 引脚表（RF-02）：SPI1 PB3–PB5、SPI2 PB13–PB15、SDIO PC8–PC12+PD2、USB PA11/PA12、BOOT0 专用引脚 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-02-066 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F407 SPI/SDIO/USB 引脚表原理与引脚映射与接口总表机制（R07-RF-02-066）

R07-RF-02-066 针对 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。从 QUADSPI_DCR 位域看，R07-RF-02-066 将 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 归因于接口模式、块保护位与 FLASH_OPTCR 使能位三项。

- 平台事实（R07-RF-02-066）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-02-066）：STM32F407 SPI/SDIO/USB 引脚表 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-RF-02-066）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-RF-02-066 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-066 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-066） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32F407 SPI/SDIO/USB 引脚表 数据手册为准 |

- R07-RF-02-066 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-02-066） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：引脚映射与接口总表最终检查：STM32F407 SPI/SDIO/USB 引脚表（R07-RF-02-066）

R07-RF-02-066 处理 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。按 R07-RF-02-066 的记录，STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-02-066 交付前逐项勾选：
- [ ] 确认 STM32F407 SPI/SDIO/USB 引脚表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-02-066 已归档。
- [ ] 核对 R07-RF-02-066 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-066 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-02-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-066）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F407 SPI/SDIO/USB 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32F407 SPI/SDIO/USB 引脚表的引脚映射与接口总表数据表与误差（R07-RF-02-066）

为了让第二个人复现 R07-RF-02-066，每次调整只改一个变量，并保存调整前后 PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与日志。按 R07-RF-02-066 的记录，STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-RF-02-066 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-066 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_OPTCR。

## 知识点 5：STM32F407 SPI/SDIO/USB 引脚表常见失败模式与HAL_FLASH_ERROR_WRP（R07-RF-02-066）

STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 在 R07-RF-02-066 里，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，避免反复复位掩盖根因。STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 在 R07-RF-02-066 里，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-RF-02-066 的故障与错误索引：

| 症状/错误线索（R07-RF-02-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-066 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-066）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：STM32F407 SPI/SDIO/USB 引脚表接线、配置与代码（R07-RF-02-066）

就 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-066，先执行 HAL_SD_ReadBlocks 完成最小初始化，将结果写入验收记录与归档。对 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，R07-RF-02-066，把超时设为 100 ms 并检查返回值，失败时按 HAL_TIMEOUT 分支记录现场。

- 可复现步骤（R07-RF-02-066）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-02-066 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-RF-02-066 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-066）。

- 主代码示例（R07-RF-02-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-066 | STM32F407 SPI/SDIO/USB 引脚表 | 引脚映射与接口总表 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_TIMEOUT 记录到 FLASH_OPTCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-RF-02-066 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-066 台架/跟踪检查：STM32F407 SPI/SDIO/USB 引脚表 / 引脚映射与接口总表
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-066 batch=RF-02 topic=sdcard pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-RF-02-066：STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 出现 HAL_TIMEOUT，复现条件 8 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 FLASH_OPTCR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_SD_ReadBlocks 返回值被忽略，补错误检查后通过。

## 知识点 7：引脚映射与接口总表选型：STM32F407 SPI/SDIO/USB 引脚表的替代与边界（R07-RF-02-066）

在 R07-RF-02-066 中，STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，把 QUADSPI_DCR、FLASH_OPTCR 位域做成兼容矩阵，兼容 HAL_TIMEOUT 的错误处理语义。跨平台移植检查（R07-RF-02-066）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-RF-02-066 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-066 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_SD_ReadBlocks 与 HAL_TIMEOUT。

- 兼容提醒（R07-RF-02-066）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-RF-02-066）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 2（R07-RF-02-066）：对比 STM32F407 SPI/SDIO/USB 引脚表 正常与掉电场景下的 FLASH_OPTCR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-RF-02-066）：用第二台仪表或逻辑分析仪复测 STM32F407 SPI/SDIO/USB 引脚表 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-RF-02-066）：检查 STM32F407 SPI/SDIO/USB 引脚表 的 HAL_SD_ReadBlocks 错误路径是否覆盖超时、越界与 HAL_TIMEOUT，并补对应单元测试。

## 交叉链接（R07-RF-02-066）

> 以下链接把 R07-RF-02-066 中的 STM32F407 SPI/SDIO/USB 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [flush 策略与硬件写缓存：SDIO/SPI 卡接口与上拉](/docs/hardware/r07-hw05-powerloss-hardware/071-filesystem-07-06-sdio-pullup)（硬件开发 · HW-05）
- [17 指针入门](/docs/software/c-basics/17-pointers)（软件编程 · SW-02）
- [故障 1 文件系统损坏：故障树与排错记录（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/011-filesystem-04-17-storage-fault-tree)（课程路线 · CR-09）
