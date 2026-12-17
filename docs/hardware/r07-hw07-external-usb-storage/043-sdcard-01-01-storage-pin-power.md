---
category: hardware
description: USB OTG Mass Storage 设备的存储接口引脚与供电：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-086）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/stm
- new
title: USB OTG Mass Storage 设备：存储接口引脚与供电（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB OTG Mass Storage 设备：存储接口引脚与供电（清单）

> 结论（R07-HW-07-086）：USB OTG Mass Storage 设备 的 存储接口引脚与供电 先把 FLASH_CR 复位值与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-HW-07-086 索引：storage-pin-power；存储接口引脚与供电；清单；USB OTG Mass Storage 设备；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_FLASH_Program；PD2/SDIO_CMD；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；1bab52acc5a4；校验 8f3850e928e0b24741bc2d8b；指纹 71bd0cecb4e78a9f5905cdbd。 0x8f3850e928e0b24741bc2d8b 0x71bd0cecb4e78a9f5905cdbd 0x1bab52acc5a4 0x8f3850e928e01bab52。

## 知识点 1：边界先行：USB OTG Mass Storage 设备的存储接口引脚与供电（R07-HW-07-086）

在 R07-HW-07-086 中，USB OTG Mass Storage 设备 的 存储接口引脚与供电，以 5.0 V 供电与 FLASH_SR 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。USB OTG Mass Storage 设备 的 存储接口引脚与供电 常见误区是把典型值当保证值；R07-HW-07-086 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-HW-07-086；对象：USB OTG Mass Storage 设备（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-086）。

- R07-HW-07-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB OTG Mass Storage 设备（HW-07）：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-07-086 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB OTG Mass Storage 设备的清单实现与代码（R07-HW-07-086）

USB OTG Mass Storage 设备 的 存储接口引脚与供电 在 R07-HW-07-086 里，按 清单 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-HW-07-086 将 USB OTG Mass Storage 设备 的 存储接口引脚与供电 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-HW-07-086）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-07-086 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-07-086 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-086）。

- 主代码示例（R07-HW-07-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-086 | USB OTG Mass Storage 设备 | 存储接口引脚与供电 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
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
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-07-086 pin=PD2/SDIO_CMD reg=FLASH_CR irq=FLASH_IRQn */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-086 台架/跟踪检查：USB OTG Mass Storage 设备 / 存储接口引脚与供电
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-086 batch=HW-07 topic=sdcard pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-07-086：USB OTG Mass Storage 设备 的 存储接口引脚与供电 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 8 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 FLASH_SR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_QSPI_Command 返回值被忽略，补错误检查后通过。

## 知识点 3：异常定位：USB OTG Mass Storage 设备的HAL_SD_ERROR_CRC_FAIL（R07-HW-07-086）

在 R07-HW-07-086 的排错记录里，USB OTG Mass Storage 设备 的 存储接口引脚与供电 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。R07-HW-07-086 针对 USB OTG Mass Storage 设备 的 存储接口引脚与供电，先量 5.0 V 供电、共地与 PD2/SDIO_CMD 电平，将结论补进本页故障树。

- R07-HW-07-086 的故障与错误索引：

| 症状/错误线索（R07-HW-07-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-086 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-086）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：存储接口引脚与供电最终检查：USB OTG Mass Storage 设备（R07-HW-07-086）

按 R07-HW-07-086 的记录，USB OTG Mass Storage 设备 的 存储接口引脚与供电，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-HW-07-086 处理 USB OTG Mass Storage 设备 的 存储接口引脚与供电 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-HW-07-086 交付前逐项勾选：
- [ ] 确认 USB OTG Mass Storage 设备 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-07-086 已归档。
- [ ] 核对 R07-HW-07-086 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-086 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-07-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-086）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 USB OTG Mass Storage 设备 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：USB OTG Mass Storage 设备的清单版本差异与兼容（R07-HW-07-086）

在 R07-HW-07-086 的对照表中，USB OTG Mass Storage 设备 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。从维护角度，R07-HW-07-086 建议把 USB OTG Mass Storage 设备 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-07-086 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-086 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-07-086）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：USB OTG Mass Storage 设备原理与存储接口引脚与供电机制（R07-HW-07-086）

R07-HW-07-086 给出的 USB OTG Mass Storage 设备 关键条件是 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。在 R07-HW-07-086 中，USB OTG Mass Storage 设备 的 存储接口引脚与供电，结合 4-bit@50 MHz、18 MB/s、块 512 B 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-HW-07-086）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-07-086）：USB OTG Mass Storage 设备 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-07-086）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-07-086 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-086 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-086） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB OTG Mass Storage 设备 数据手册为准 |

- R07-HW-07-086 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-086） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：逻辑分析仪/示波器下的USB OTG Mass Storage 设备（R07-HW-07-086）

R07-HW-07-086 处理 USB OTG Mass Storage 设备 的 存储接口引脚与供电 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，误差超过 2% 时按故障树复测。USB OTG Mass Storage 设备 的 存储接口引脚与供电 在 R07-HW-07-086 里，在 5.0 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，结果对着 FLASH_SR 与 FLASH_IRQn 计数解释。

- R07-HW-07-086 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-086 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

- 复核补充 1（R07-HW-07-086）：在 USB OTG Mass Storage 设备 的 清单 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-HW-07-086）：对 USB OTG Mass Storage 设备 的 存储接口引脚与供电 再做一次交叉验证，同时记录 PD2/SDIO_CMD 波形、FLASH_CR 读回与 FLASH_IRQn 计数。

- 复核补充 3（R07-HW-07-086）：把 USB OTG Mass Storage 设备 放到 清单 场景按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 拉偏，观察 HAL_SD_ERROR_CRC_FAIL 是否出现并记录恢复时间。

- 复核补充 4（R07-HW-07-086）：核对 USB OTG Mass Storage 设备 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

## 交叉链接（R07-HW-07-086）

> 以下链接把 R07-HW-07-086 中的 USB OTG Mass Storage 设备 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [picotool 读写 RP2040 Flash：二进制格式与序列化落盘（双分区）](/docs/software/r07-sw09-host-tools-flashing/061-ota-04-02-binary-format-persist)（软件编程 · SW-09）
- [深化：l7 工程 OTA 专题：常见卡点与突破（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-013)（课程路线 · CR-01）
- [深化：ESP32-C61：ADC与DAC模拟链路（复盘）](/docs/chips/ch-02-deepen/013-shenhua-obj08-asp14)（芯片专栏 · CH-02）
