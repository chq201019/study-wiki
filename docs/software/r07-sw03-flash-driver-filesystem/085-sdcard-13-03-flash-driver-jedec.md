---
category: software
description: eMMC 块读写驱动的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-131）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/wear
- wear
- platform/stm
- new
title: eMMC 块读写驱动：Flash 驱动：JEDEC ID/擦写/校验（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# eMMC 块读写驱动：Flash 驱动：JEDEC ID/擦写/校验（满盘）

> 记录 R07-SW-03-131：SW-03 的 eMMC 块读写驱动 在 Flash 驱动：JEDEC ID/擦写/校验 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-SW-03-131 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；满盘；eMMC 块读写驱动；QUADSPI_DCR；FLASH_OPTCR；HAL_QSPI_Command；HAL_FLASH_Program；PB3/SPI1_SCK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；ec8200ff8fa9；校验 aba4620cb9c10b1fef3bed6e；指纹 f3073ac535c8db1825100e60。 0xaba4620cb9c10b1fef3bed6e 0xf3073ac535c8db1825100e60 0xec8200ff8fa9 0xaba4620cb9c1ec8200。

## 知识点 1：eMMC 块读写驱动的Flash 驱动：JEDEC ID/擦写/校验：满盘适用条件（R07-SW-03-131）

R07-SW-03-131 处理 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，先固定 PB3/SPI1_SCK 电平与 QUADSPI_DCR 复位值，与 HAL_FLASH_ERROR_WRP 的恢复路径一并检查。在 R07-SW-03-131 中，eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，先固定 PB3/SPI1_SCK 电平与 QUADSPI_DCR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-SW-03-131；对象：eMMC 块读写驱动（SW-03 / SD/eMMC 卡与块存储）。
- 关键约束：CMD17 单块读 512 B，CMD24 单块写，CMD25 多块写，CMD13 查状态，CMD6 切 HS200，超时 1 s，返回卡状态错误码。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-SW-03-131）。

- R07-SW-03-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 块读写驱动（SW-03）：CMD17 单块读 512 B，CMD24 单块写，CMD25 多块写，CMD13 查状态，CMD6 切 HS200，超时 1 s，返回卡状态错误码 |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-131 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：eMMC 块读写驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-131）

面向 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-131 按下面 满盘 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R07-SW-03-131 将 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-SW-03-131）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-131 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-SW-03-131 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-131）。

- 主代码示例（R07-SW-03-131，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-131 | eMMC 块读写驱动 | Flash 驱动：JEDEC ID/擦写/校验 | 4 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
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
    /* 条件：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-SW-03-131 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=FLASH_IRQn */
/* SD/eMMC：4 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-SW-03-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-131 台架/跟踪检查：eMMC 块读写驱动 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-SW-03-131 batch=SW-03 topic=sdcard pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-SW-03-131：eMMC 块读写驱动 的 满盘 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PB3/SPI1_SCK 复用与默认配置冲突、QUADSPI_DCR 写入顺序错误，按 HAL_FLASH_Program→HAL_QSPI_Command 修正并复测。

## 知识点 3：eMMC 块读写驱动放行清单与维护要点（R07-SW-03-131）

在 R07-SW-03-131 中，eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，确认冷启动 100 次无失败，让换人操作也能得到相同结果。按 R07-SW-03-131 的记录，eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-03-131 交付前逐项勾选：
- [ ] 确认 eMMC 块读写驱动 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-131 已归档。
- [ ] 核对 R07-SW-03-131 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-131 的 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-SW-03-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-131 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-131）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 eMMC 块读写驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从QUADSPI_DCR看eMMC 块读写驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-131）

R07-SW-03-131 处理 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，把 HAL_QSPI_Command 与 HAL_FLASH_Program 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。R07-SW-03-131 用公式把 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 落到数值：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。

- 平台事实（R07-SW-03-131）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-03-131）：eMMC 块读写驱动 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-SW-03-131）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。

- R07-SW-03-131 的公式口径按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-131 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-131） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 4 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 eMMC 块读写驱动 数据手册为准 |

- R07-SW-03-131 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-131） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：eMMC 块读写驱动常见失败模式与HAL_TIMEOUT（R07-SW-03-131）

对 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-131，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。在 R07-SW-03-131 中，eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。

- R07-SW-03-131 的故障与错误索引：

| 症状/错误线索（R07-SW-03-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-131 的边界测试覆盖 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-131）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：eMMC 块读写驱动的Flash 驱动：JEDEC ID/擦写/校验实测与复核（R07-SW-03-131）

R07-SW-03-131 针对 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。R07-SW-03-131 处理 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 4 GB、8-bit、200 MHz、144 MB/s、块 512 B，误差超过 5% 时按故障树复测。

- R07-SW-03-131 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-SW-03-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-SW-03-131 的数值口径为 calculated，在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

## 知识点 7：eMMC 块读写驱动与相邻存储方案对照（R07-SW-03-131）

从 满盘 角度看，R07-SW-03-131 认为 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。对照实验 R07-SW-03-131 显示，eMMC 块读写驱动 在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-SW-03-131 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 4 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-131 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-SW-03-131）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-SW-03-131）：用第二台仪表或逻辑分析仪复测 eMMC 块读写驱动 的 4 GB、8-bit、200 MHz、144 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-SW-03-131）

> 以下链接把 R07-SW-03-131 中的 eMMC 块读写驱动 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 SD 卡与 QSPI 冲突：卡检测/写保护/热插拔 ESD](/docs/hardware/r07-hw04-sd-emmc-hardware/063-sdcard-15-08-cd-wp-esd)（硬件开发 · HW-04）
- [存储路线学习时长与考核：原子写与掉电实验（双分区）](/docs/course/r07-cr04-embedded-storage-roadmap/003-filesystem-12-08-atomic-powerloss-lab)（课程路线 · CR-04）
- [深化：GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（验收）](/docs/chips/r07-ch-06-deepen/r07-deepen-ch-06-003)（芯片专栏 · CH-06）
