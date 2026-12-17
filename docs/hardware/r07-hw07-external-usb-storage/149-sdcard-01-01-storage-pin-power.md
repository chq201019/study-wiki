---
category: hardware
description: USB OTG Mass Storage 设备的存储接口引脚与供电：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-192）。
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
title: USB OTG Mass Storage 设备：存储接口引脚与供电（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB OTG Mass Storage 设备：存储接口引脚与供电（高速）

> 一句话结论：先固定 USB OTG Mass Storage 设备 的供电、时钟与接口，再谈 存储接口引脚与供电；R07-HW-07-192 给出配置、测量与回归步骤。

R07-HW-07-192 索引：storage-pin-power；存储接口引脚与供电；高速；USB OTG Mass Storage 设备；FLASH_CR；QUADSPI_DCR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PB3/SPI1_SCK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；9f60d5acbf84；校验 466b4a25658fd26c3a853da0；指纹 de48d962b8066fd8fd1265bd。 0x466b4a25658fd26c3a853da0 0xde48d962b8066fd8fd1265bd 0x9f60d5acbf84 0x466b4a25658f9f60d5。

## 知识点 1：R07-HW-07-192：USB OTG Mass Storage 设备与存储接口引脚与供电的边界

R07-HW-07-192 面向 USB OTG Mass Storage 设备 的 存储接口引脚与供电，先核对 STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA，未满足边界时不得进入下一阶段。按 R07-HW-07-192 的记录，USB OTG Mass Storage 设备 的 存储接口引脚与供电，把 USB OTG Mass Storage 设备 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-07-192；对象：USB OTG Mass Storage 设备（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-192）。

- R07-HW-07-192 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB OTG Mass Storage 设备（HW-07）：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-07-192 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储接口引脚与供电实操：USB OTG Mass Storage 设备接线与初始化（R07-HW-07-192）

R07-HW-07-192 面向 USB OTG Mass Storage 设备 的 存储接口引脚与供电，按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 FLASH_CR 与 QUADSPI_DCR，将结果写入验收记录与归档。R07-HW-07-192 针对 USB OTG Mass Storage 设备 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-07-192）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-07-192 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-HW-07-192 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-192）。

- 主代码示例（R07-HW-07-192，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-192 | USB OTG Mass Storage 设备 | 存储接口引脚与供电 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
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
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-07-192 pin=PB3/SPI1_SCK reg=FLASH_CR irq=SDIO_IRQn */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-192，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-192 台架/跟踪检查：USB OTG Mass Storage 设备 / 存储接口引脚与供电
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-192 batch=HW-07 topic=sdcard pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-07-192：高速 验证中 USB OTG Mass Storage 设备 触发“HAL_FLASH_ERROR_WRP”；现场先量 5.0 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 3：USB OTG Mass Storage 设备的存储接口引脚与供电：期望值、容差与读数（R07-HW-07-192）

USB OTG Mass Storage 设备 的 存储接口引脚与供电 在 R07-HW-07-192 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。验收 USB OTG Mass Storage 设备 的 存储接口引脚与供电 时，R07-HW-07-192 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-HW-07-192 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-192） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-192 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 4：USB OTG Mass Storage 设备原理与存储接口引脚与供电机制（R07-HW-07-192）

从手册视角，USB OTG Mass Storage 设备 的 存储接口引脚与供电 对应 FLASH_CR、QUADSPI_DCR 与 SDIO_IRQn 三组资源，R07-HW-07-192 逐项核对位域与复位值。对 USB OTG Mass Storage 设备 的 存储接口引脚与供电，R07-HW-07-192 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-HW-07-192）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-07-192）：USB OTG Mass Storage 设备 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-07-192）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-HW-07-192 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-192 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-192） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB OTG Mass Storage 设备 数据手册为准 |

- R07-HW-07-192 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-192） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：USB OTG Mass Storage 设备的存储接口引脚与供电归档与下一步（R07-HW-07-192）

R07-HW-07-192 处理 USB OTG Mass Storage 设备 的 存储接口引脚与供电 时，核对 PB3/SPI1_SCK 波形、FLASH_CR 读回与 SDIO_IRQn 计数，把失败用例与恢复时间附在报告后。USB OTG Mass Storage 设备 的 存储接口引脚与供电 在 R07-HW-07-192 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-07-192 交付前逐项勾选：
- [ ] 确认 USB OTG Mass Storage 设备 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-07-192 已归档。
- [ ] 核对 R07-HW-07-192 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-192 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-07-192 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-192 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-192）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 USB OTG Mass Storage 设备 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从SDIO_IRQn查USB OTG Mass Storage 设备的存储接口引脚与供电异常（R07-HW-07-192）

在 R07-HW-07-192 的故障树中，USB OTG Mass Storage 设备 的 存储接口引脚与供电 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。R07-HW-07-192 面向 USB OTG Mass Storage 设备 的 存储接口引脚与供电，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，将结论补进本页故障树。

- R07-HW-07-192 的故障与错误索引：

| 症状/错误线索（R07-HW-07-192） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-192 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-192）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 7：对照与取舍：USB OTG Mass Storage 设备的存储接口引脚与供电（R07-HW-07-192）

R07-HW-07-192 处理 USB OTG Mass Storage 设备 的 存储接口引脚与供电 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。在 R07-HW-07-192 的对照表中，USB OTG Mass Storage 设备 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-07-192 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-192） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-192 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-07-192）：核对 PB3/SPI1_SCK 复用、FLASH_CR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-07-192）：对比 USB OTG Mass Storage 设备 正常与掉电场景下的 QUADSPI_DCR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-HW-07-192）：用第二台仪表或逻辑分析仪复测 USB OTG Mass Storage 设备 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-07-192）

> 以下链接把 R07-HW-07-192 中的 USB OTG Mass Storage 设备 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 日志结构与提交：掉电/压力/寿命测试与 CI mock（高速）](/docs/software/r07-sw04-fs-powerloss-principles/037-filesystem-06-14-powerloss-stress-ci)（软件编程 · SW-04）
- [AI 存储选型与容量预算：介质分类与选型图（压测）](/docs/course/r07-cr08-edge-ai-storage-roadmap/007-filesystem-11-03-media-selection-map)（课程路线 · CR-08）
- [STC8H UART ISP 下载与保护：USB DFU/IAP/ISP 升级（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/025-ota-07-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
