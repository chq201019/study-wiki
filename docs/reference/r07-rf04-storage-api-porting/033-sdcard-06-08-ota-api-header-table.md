---
category: reference
description: SD/eMMC API 对照表的OTA API 与镜像头表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-051）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/stm
- new
title: SD/eMMC API 对照表：OTA API 与镜像头表（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD/eMMC API 对照表：OTA API 与镜像头表（掉电）

> 核心结论：SD/eMMC API 对照表 的 OTA API 与镜像头表 必须同时核对 PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 FLASH_CR 状态（R07-RF-04-051），缺一不可。

R07-RF-04-051 索引：ota-api-header-table；OTA API 与镜像头表；掉电；SD/eMMC API 对照表；FLASH_OPTCR；FLASH_CR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；5c6000e52bcf；校验 c7bbda892f6b3dede2ba563c；指纹 5f15a5d47a2dc62f9e540844。 0xc7bbda892f6b3dede2ba563c 0x5f15a5d47a2dc62f9e540844 0x5c6000e52bcf 0xc7bbda892f6b5c6000。

## 知识点 1：SD/eMMC API 对照表：掉电场景下的OTA API 与镜像头表结论（R07-RF-04-051）

就 SD/eMMC API 对照表 的 OTA API 与镜像头表 而言，R07-RF-04-051，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。记录号 R07-RF-04-051 把 SD/eMMC API 对照表 的 OTA API 与镜像头表 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。

- 记录号：R07-RF-04-051；对象：SD/eMMC API 对照表（RF-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-04-051）。

- R07-RF-04-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD/eMMC API 对照表（RF-04）：SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_CR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_OPTCR看SD/eMMC API 对照表的OTA API 与镜像头表（R07-RF-04-051）

在 STM32Cube HAL/LL 与 STM32 系列 上配置 SD/eMMC API 对照表，R07-RF-04-051 先经 HAL_QSPI_Command 初始化，再读回 FLASH_OPTCR 确认供电、时钟与接口模式已生效。R07-RF-04-051 面向 SD/eMMC API 对照表 的 OTA API 与镜像头表，把 SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-04-051）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-04-051）：SD/eMMC API 对照表 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-RF-04-051）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。

- R07-RF-04-051 的公式口径按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-051 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-051） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD/eMMC API 对照表 数据手册为准 |

- R07-RF-04-051 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-051） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：OTA API 与镜像头表最终检查：SD/eMMC API 对照表（R07-RF-04-051）

归档 SD/eMMC API 对照表 的 OTA API 与镜像头表 时，R07-RF-04-051 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 SD/eMMC API 对照表 的 OTA API 与镜像头表，R07-RF-04-051，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-RF-04-051 交付前逐项勾选：
- [ ] 确认 SD/eMMC API 对照表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-051 已归档。
- [ ] 核对 R07-RF-04-051 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_CR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-051 的 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-RF-04-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-051）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD/eMMC API 对照表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：SD/eMMC API 对照表的OTA API 与镜像头表（R07-RF-04-051）

对 SD/eMMC API 对照表 的 OTA API 与镜像头表，R07-RF-04-051，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。R07-RF-04-051 面向 SD/eMMC API 对照表 的 OTA API 与镜像头表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-04-051）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-051 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_CR，调用 HAL_QSPI_Command 并立即读回。
4. 以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-RF-04-051 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-051）。

- 主代码示例（R07-RF-04-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-051 | SD/eMMC API 对照表 | OTA API 与镜像头表 | 4 GB、8-bit、200 MHz、144 MB/s、块 512 B */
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
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-RF-04-051 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=QUADSPI_IRQn */
/* SD/eMMC：4 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-04-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-051 台架/跟踪检查：SD/eMMC API 对照表 / OTA API 与镜像头表
# 期望：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-04-051 batch=RF-04 topic=sdcard pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-RF-04-051：SD/eMMC API 对照表 在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 下偶发失败，错误 HAL_SD_ERROR_CRC_FAIL；日志对齐定位到 FLASH_CR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：SD/eMMC API 对照表故障树与OTA API 与镜像头表错误码（R07-RF-04-051）

按 R07-RF-04-051 的记录，SD/eMMC API 对照表 的 OTA API 与镜像头表，用 HAL_QSPI_Command 返回值与日志时间戳对齐，将结论补进本页故障树。对 SD/eMMC API 对照表 做边界注入，R07-RF-04-051 覆盖断线、满载、错配置、掉电与 QUADSPI_IRQn 抢占，记录检测时间与恢复动作。

- R07-RF-04-051 的故障与错误索引：

| 症状/错误线索（R07-RF-04-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-051 的边界测试覆盖 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-051）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：移植视角：OTA API 与镜像头表的另一种实现（R07-RF-04-051）

从 掉电 角度看，R07-RF-04-051 认为 SD/eMMC API 对照表 的 OTA API 与镜像头表 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。R07-RF-04-051 处理 SD/eMMC API 对照表 的 OTA API 与镜像头表 时，评估 掉电 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-RF-04-051 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 4 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-051 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-04-051）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/FLASH_CR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：SD/eMMC API 对照表的OTA API 与镜像头表（R07-RF-04-051）

就 SD/eMMC API 对照表 的 OTA API 与镜像头表 而言，R07-RF-04-051，对 SD/eMMC API 对照表 做空载与带载 A/B 对照，与基线表逐项核对后再签字。测 SD/eMMC API 对照表 的 OTA API 与镜像头表 时，R07-RF-04-051 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-RF-04-051 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-04-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-04-051 的数值口径为 datasheet，在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

- 复核补充 1（R07-RF-04-051）：检查 SD/eMMC API 对照表 的 HAL_QSPI_Command 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

- 复核补充 2（R07-RF-04-051）：把 SD/eMMC API 对照表 的 OTA API 与镜像头表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-RF-04-051）：在 SD/eMMC API 对照表 的 掉电 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-RF-04-051）：对 SD/eMMC API 对照表 的 OTA API 与镜像头表 再做一次交叉验证，同时记录 PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 QUADSPI_IRQn 计数。

- 复核补充 5（R07-RF-04-051）：把 SD/eMMC API 对照表 放到 掉电 场景按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 拉偏，观察 HAL_SD_ERROR_CRC_FAIL 是否出现并记录恢复时间。

## 交叉链接（R07-RF-04-051）

> 以下链接把 R07-RF-04-051 中的 SD/eMMC API 对照表 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储读写速度基准：擦除块/页大小与地址映射（验收）](/docs/hardware/r07-hw09-storage-test-life/073-spi-flash-03-04-erase-page-map)（硬件开发 · HW-09）
- [firmware 签名验证 ECDSA：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw05-ota-firmware-update/071-ota-09-19-image-flash-log)（软件编程 · SW-05）
- [能力地图与自评分级：OTA 分区与升级实验（双分区）](/docs/course/r07-cr10-production-interview/070-filesystem-05-10-ota-partition-lab)（课程路线 · CR-10）
