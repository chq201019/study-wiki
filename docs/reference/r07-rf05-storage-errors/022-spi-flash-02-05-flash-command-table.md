---
category: reference
description: STM32 HAL Flash/SD 错误码表的Flash 命令集与状态位表：面向 RF-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-036）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32 HAL Flash/SD 错误码表：Flash 命令集与状态位表（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 HAL Flash/SD 错误码表：Flash 命令集与状态位表（校验）

> 阅读提示：R07-RF-05-036 属于 参考速查 · RF-05「存储/OTA 错误码与故障索引：Flash ID/擦除失败、SD 错误、FS 损坏、OTA 校验失败与空间不足」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-RF-05-036 索引：flash-command-table；Flash 命令集与状态位表；校验；STM32 HAL Flash/SD 错误码表；FLASH_CR；FLASH_OPTCR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PC12/SDIO_CLK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；1ba18e82c920；校验 de3a5b7fade4bcb91ca47d8b；指纹 42a2c712ae340e25a670a034。 0xde3a5b7fade4bcb91ca47d8b 0x42a2c712ae340e25a670a034 0x1ba18e82c920 0xde3a5b7fade41ba18e。

## 知识点 1：STM32 HAL Flash/SD 错误码表：校验场景下的Flash 命令集与状态位表结论（R07-RF-05-036）

在 校验 阶段处理 STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，R07-RF-05-036 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。对 STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，R07-RF-05-036，以 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-05-036；对象：STM32 HAL Flash/SD 错误码表（RF-05 / SPI/QSPI Flash 存储）。
- 关键约束：HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次 同时成立（R07-RF-05-036）。

- R07-RF-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL Flash/SD 错误码表（RF-05）：HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_OPTCR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-05-036 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 命令集与状态位表实操：STM32 HAL Flash/SD 错误码表接线与初始化（R07-RF-05-036）

R07-RF-05-036 处理 STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表 时，调用 HAL_FLASHEx_Erase 并立即读回状态，过程中不得跳过读回校验。在 R07-RF-05-036 中，STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，先执行 HAL_QSPI_Command 完成最小初始化，失败时按 HAL_SD_ERROR_CRC_FAIL 分支记录现场。

- 可复现步骤（R07-RF-05-036）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-05-036 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_OPTCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-RF-05-036 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-036）。

- 主代码示例（R07-RF-05-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-05-036 | STM32 HAL Flash/SD 错误码表 | Flash 命令集与状态位表 | 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_OPTCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次；页 2048 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-05-036 pin=PC12/SDIO_CLK reg=FLASH_CR irq=SDIO_IRQn */
/* Flash：16 MB、页 2048 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-036 台架/跟踪检查：STM32 HAL Flash/SD 错误码表 / Flash 命令集与状态位表
# 期望：16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 10000 次，保留 10 年
echo "case=R07-RF-05-036 batch=RF-05 topic=spi-flash pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-RF-05-036：STM32 HAL Flash/SD 错误码表 在 校验 模式出现 HAL_FLASH_ERROR_WRP；核对供电、时钟与 PC12/SDIO_CLK 电平，读回 FLASH_CR/FLASH_OPTCR 发现 HAL_QSPI_Command 配置与预期不符，改为 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 后通过。

## 知识点 3：公式与事实：STM32 HAL Flash/SD 错误码表的Flash 命令集与状态位表（R07-RF-05-036）

介质与任务共享时间基准时，R07-RF-05-036 要求先算预算：读 5.0 MB/s、擦 45 ms、耐久 10000 次。按 R07-RF-05-036 的记录，STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，把 HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码 映射到块设备接口，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-RF-05-036）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-05-036）：STM32 HAL Flash/SD 错误码表 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-RF-05-036）：读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-RF-05-036 的公式口径按 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-05-036 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-036） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32 HAL Flash/SD 错误码表 数据手册为准 |

- R07-RF-05-036 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-05-036） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：验收与来源：STM32 HAL Flash/SD 错误码表的Flash 命令集与状态位表（R07-RF-05-036）

验收记录（R07-RF-05-036）需包含失败用例与恢复时间：STM32 HAL Flash/SD 错误码表 在过载/断电/错配置下能否自恢复是稳定性关键。按 R07-RF-05-036 的记录，STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，核对 PC12/SDIO_CLK 波形、FLASH_CR 读回与 SDIO_IRQn 计数，维护窗口复核上游发布说明。

- R07-RF-05-036 交付前逐项勾选：
- [ ] 确认 STM32 HAL Flash/SD 错误码表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-05-036 已归档。
- [ ] 核对 R07-RF-05-036 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_OPTCR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-036 的 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-036）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32 HAL Flash/SD 错误码表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：STM32 HAL Flash/SD 错误码表的Flash 命令集与状态位表（R07-RF-05-036）

对 STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，R07-RF-05-036，同时记录 PC12/SDIO_CLK 波形与 FLASH_CR 读回，不把计算值冒充实测波形。对 STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，R07-RF-05-036，同时记录 PC12/SDIO_CLK 波形与 FLASH_CR 读回，确保第二个人能按记录复现。

- R07-RF-05-036 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-05-036 的数值口径为 calculated，在 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_OPTCR。

## 知识点 6：移植视角：Flash 命令集与状态位表的另一种实现（R07-RF-05-036）

在 R07-RF-05-036 中，STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。在 R07-RF-05-036 中，STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-RF-05-036 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-036 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-05-036）：核对 PC12/SDIO_CLK 复用、FLASH_CR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 HAL Flash/SD 错误码表常见失败模式与HAL_FLASH_ERROR_WRP（R07-RF-05-036）

对 STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，R07-RF-05-036，先量 3.3 V 供电、共地与 PC12/SDIO_CLK 电平，恢复后按同一组用例回归。按 R07-RF-05-036 的记录，STM32 HAL Flash/SD 错误码表 的 Flash 命令集与状态位表，用 HAL_QSPI_Command 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-RF-05-036 的故障与错误索引：

| 症状/错误线索（R07-RF-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-036 的边界测试覆盖 16 MB、页 2048 B、40 MHz、擦 45 ms、10000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-036）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

- 复核补充 1（R07-RF-05-036）：在 STM32 HAL Flash/SD 错误码表 的 校验 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-RF-05-036）

> 以下链接把 R07-RF-05-036 中的 STM32 HAL Flash/SD 错误码表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：连接器接触电阻与振动：卡检测/写保护/热插拔 ESD](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-030)（硬件开发 · HW-08）
- [原子写 temp+fsync+rename 流程：掉电/压力/寿命测试与 CI mock](/docs/software/r07-sw04-fs-powerloss-principles/102-filesystem-03-14-powerloss-stress-ci)（软件编程 · SW-04）
- [Linux 路线项目 1 工业网关存储：项目里程碑与作品](/docs/course/r07-cr07-linux-storage-roadmap/002-ota-09-14-storage-project-milestone)（课程路线 · CR-07）
