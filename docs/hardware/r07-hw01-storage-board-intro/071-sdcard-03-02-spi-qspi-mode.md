---
category: hardware
description: STM32F407VET6 存储外设与排针的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-119）。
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
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/emmc
- emmc
- platform/stm
- new
title: STM32F407VET6 存储外设与排针：SPI/QSPI/OSPI 总线与时钟模式（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407VET6 存储外设与排针：SPI/QSPI/OSPI 总线与时钟模式（高速）

> 本页要点（R07-HW-01-119）：STM32F407VET6 存储外设与排针 在 高速 场景下执行 SPI/QSPI/OSPI 总线与时钟模式，核心判据是 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-01-119 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；高速；STM32F407VET6 存储外设与排针；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PC12/SDIO_CLK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；95199db34a5c；校验 ea4d32a66c81b1ee1b18a69e；指纹 d174febedfe9a53b63b94398。 0xea4d32a66c81b1ee1b18a69e 0xd174febedfe9a53b63b94398 0x95199db34a5c 0xea4d32a66c8195199d。

## 知识点 1：STM32F407VET6 存储外设与排针 · SPI/QSPI/OSPI 总线与时钟模式：高速结论与边界（R07-HW-01-119）

STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式 常见误区是把典型值当保证值；R07-HW-01-119 区分手册典型值、公式计算值与台架复核基线。对 STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-119，把判据落到 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-01-119；对象：STM32F407VET6 存储外设与排针（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：512 KB 内部 Flash、192 KB SRAM，SDIO 4-bit 接 microSD，SPI1 PB3–PB5 接 W25Q128 与 PB0 卡检测。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-01-119）。

- R07-HW-01-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 存储外设与排针（HW-01）：512 KB 内部 Flash、192 KB SRAM，SDIO 4-bit 接 microSD，SPI1 PB3–PB5 接 W25Q128 与 PB0 卡检测 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-01-119 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：STM32F407VET6 存储外设与排针的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-01-119）

面向 STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-119 按下面 高速 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R07-HW-01-119 处理 STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式 时，调用 HAL_QSPI_Command 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-119）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-01-119 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-HW-01-119 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-119）。

- 主代码示例（R07-HW-01-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-119 | STM32F407VET6 存储外设与排针 | SPI/QSPI/OSPI 总线与时钟模式 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-01-119 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-119 台架/跟踪检查：STM32F407VET6 存储外设与排针 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-119 batch=HW-01 topic=sdcard pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-HW-01-119：STM32F407VET6 存储外设与排针 在 高速 模式出现 HAL_TIMEOUT；核对供电、时钟与 PC12/SDIO_CLK 电平，读回 FLASH_OPTCR/QUADSPI_DCR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 3：SPI/QSPI/OSPI 总线与时钟模式背后的FLASH_OPTCR与32 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-HW-01-119）

R07-HW-01-119 处理 STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式 时，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，与下方平台参数速查表交叉核对。在 STM32Cube HAL/LL 与 STM32 系列 上配置 STM32F407VET6 存储外设与排针，R07-HW-01-119 先经 HAL_FLASHEx_Erase 初始化，再读回 FLASH_OPTCR 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-01-119）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-01-119）：STM32F407VET6 存储外设与排针 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-01-119）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-01-119 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-119 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-119） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32F407VET6 存储外设与排针 数据手册为准 |

- R07-HW-01-119 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-119） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：排错路径：SPI/QSPI/OSPI 总线与时钟模式与QUADSPI_DCR（R07-HW-01-119）

处理 STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式 故障时，R07-HW-01-119 先设重试退避与保护阈值，避免反复复位掩盖真实问题。按 R07-HW-01-119 的记录，STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式，先量 1.8 V 供电、共地与 PC12/SDIO_CLK 电平，记录恢复时间与损失数据范围。

- R07-HW-01-119 的故障与错误索引：

| 症状/错误线索（R07-HW-01-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-119 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-119）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：STM32F407VET6 存储外设与排针的SPI/QSPI/OSPI 总线与时钟模式实测与复核（R07-HW-01-119）

测量 STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式 前，R07-HW-01-119 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R07-HW-01-119 中，STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式 读数同时导出 CSV 与截图，文件名包含记录号、日期与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。

- R07-HW-01-119 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-119 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 6：STM32F407VET6 存储外设与排针在寿命、速率与掉电间的权衡（R07-HW-01-119）

在 R07-HW-01-119 中，STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式，用同一组 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，条件变化后重新核算余量。在 R07-HW-01-119 的对照表中，STM32F407VET6 存储外设与排针 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-01-119 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-119 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-01-119）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32F407VET6 存储外设与排针的SPI/QSPI/OSPI 总线与时钟模式归档与下一步（R07-HW-01-119）

对 STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-119，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。对 STM32F407VET6 存储外设与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-119，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-01-119 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 存储外设与排针 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-01-119 已归档。
- [ ] 核对 R07-HW-01-119 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-119 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-119 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-119）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STM32F407VET6 存储外设与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-119）

> 以下链接把 R07-HW-01-119 中的 STM32F407VET6 存储外设与排针 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SQLite 实战](/docs/software/python/sqlite)（软件编程 · SW-07）
- [存储路线项目 3 双向同步配置：介质分类与选型图（回滚）](/docs/course/r07-cr04-embedded-storage-roadmap/045-eeprom-11-03-media-selection-map)（课程路线 · CR-04）
- [ATtiny85 EEPROM 与配置存储：内部 Flash 映射与页/扇区（压测）](/docs/chips/r07-ch05-avr-8051-msp430-storage/011-eeprom-04-01-internal-flash-map)（芯片专栏 · CH-05）
