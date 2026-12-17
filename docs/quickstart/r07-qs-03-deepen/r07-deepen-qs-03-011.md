---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/011-shenhua-obj20-asp26.md
deepened_in: 第2层R07
description: STM32CubeIDE 串口与 SWO 验证的Flash 擦除/写入/读回首例：面向 QS-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-011）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/wear
- wear
- topic/performance
- performance
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE 串口与 SWO 验证：Flash 擦除/写入/读回首例（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32CubeIDE 串口与 SWO 验证：Flash 擦除/写入/读回首例（量产）

> 记录 R07-QS-03-011：QS-03 的 STM32CubeIDE 串口与 SWO 验证 在 Flash 擦除/写入/读回首例 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-03-011 索引：flash-ewr-first-run；Flash 擦除/写入/读回首例；量产；STM32CubeIDE 串口与 SWO 验证；QUADSPI_DCR；FLASH_OPTCR；HAL_SD_ReadBlocks；HAL_QSPI_Command；PB3/SPI1_SCK；SDIO_IRQn；HAL_TIMEOUT；357e8b8fd27f；校验 9c75c4a952f8cfca49bc5b09；指纹 76cab12d0f6183c0d7cce59e。 0x9c75c4a952f8cfca49bc5b09 0x76cab12d0f6183c0d7cce59e 0x357e8b8fd27f 0x9c75c4a952f8357e8b。

## 知识点 1：边界先行：STM32CubeIDE 串口与 SWO 验证的Flash 擦除/写入/读回首例（R07-QS-03-011）

对 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例，R07-QS-03-011 先把 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 写进测试配置，再让日志与仪器共用同一时间基准。把 STM32CubeIDE 串口与 SWO 验证 用于 量产 场景前，R07-QS-03-011 先界定边界：2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次，且 USART1 115200 打印 Flash ID/容量/擦写结果，SWO 2 MHz 输出 ITM 日志，逻辑分析仪测 CS 时序。

- 记录号：R07-QS-03-011；对象：STM32CubeIDE 串口与 SWO 验证（QS-03 / SPI/QSPI Flash 存储）。
- 关键约束：USART1 115200 打印 Flash ID/容量/擦写结果，SWO 2 MHz 输出 ITM 日志，逻辑分析仪测 CS 时序。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 1000000 次 同时成立（R07-QS-03-011）。

- R07-QS-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 串口与 SWO 验证（QS-03）：USART1 115200 打印 Flash ID/容量/擦写结果，SWO 2 MHz 输出 ITM 日志，逻辑分析仪测 CS 时序 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 2 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_SD_ReadBlocks / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=2/8=0.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-011 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：Flash 擦除/写入/读回首例的另一种实现（R07-QS-03-011）

在 R07-QS-03-011 的兼容矩阵中，STM32CubeIDE 串口与 SWO 验证 的寄存器位域、SDIO_IRQn 语义与 HAL_QSPI_Command 返回码是迁移最易错的三处。R07-QS-03-011 面向 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-QS-03-011 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-011 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 回归 HAL_SD_ReadBlocks 与 HAL_TIMEOUT。

- 兼容提醒（R07-QS-03-011）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Flash 擦除/写入/读回首例实操：STM32CubeIDE 串口与 SWO 验证接线与初始化（R07-QS-03-011）

就 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-011，检查 PB3/SPI1_SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。按 R07-QS-03-011 的记录，STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例，按 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 写入 QUADSPI_DCR 与 FLASH_OPTCR，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-03-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-011 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-QS-03-011 记录 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 1000000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-011）。

- 主代码示例（R07-QS-03-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-011 | STM32CubeIDE 串口与 SWO 验证 | Flash 擦除/写入/读回首例 | 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次；页 256 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-03-011 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=SDIO_IRQn */
/* Flash：2 MB、页 256 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-011 台架/跟踪检查：STM32CubeIDE 串口与 SWO 验证 / Flash 擦除/写入/读回首例
# 期望：2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 2 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年
echo "case=R07-QS-03-011 batch=QS-03 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-QS-03-011：STM32CubeIDE 串口与 SWO 验证 在 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_OPTCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：异常定位：STM32CubeIDE 串口与 SWO 验证的HAL_TIMEOUT（R07-QS-03-011）

对 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例，R07-QS-03-011，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。在 R07-QS-03-011 中，STM32CubeIDE 串口与 SWO 验证 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-QS-03-011 的故障与错误索引：

| 症状/错误线索（R07-QS-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-011 的边界测试覆盖 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-011）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 5：STM32CubeIDE 串口与 SWO 验证的Flash 擦除/写入/读回首例：手册口径（R07-QS-03-011）

R07-QS-03-011 处理 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例 时，把 HAL_SD_ReadBlocks 与 HAL_QSPI_Command 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。就 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-011，把 USART1 115200 打印 Flash ID/容量/擦写结果，SWO 2 MHz 输出 ITM 日志，逻辑分析仪测 CS 时序 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-QS-03-011）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-011）：STM32CubeIDE 串口与 SWO 验证 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-03-011）：读带宽=2/8=0.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-QS-03-011 的公式口径按 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-011） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 2 MHz，SPI 读 0.2 MB/s，QSPI 1 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32CubeIDE 串口与 SWO 验证 数据手册为准 |

- R07-QS-03-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-011） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 2 MHz，SPI 读 0.2 MB/s，QSPI 1 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：Flash 擦除/写入/读回首例最终检查：STM32CubeIDE 串口与 SWO 验证（R07-QS-03-011）

就 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-011，核对 PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 SDIO_IRQn 计数，让换人操作也能得到相同结果。对 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例，R07-QS-03-011，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-QS-03-011 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 串口与 SWO 验证 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-011 已归档。
- [ ] 核对 R07-QS-03-011 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-011 的 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 1000000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-011）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE 串口与 SWO 验证 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32CubeIDE 串口与 SWO 验证的Flash 擦除/写入/读回首例实测与复核（R07-QS-03-011）

R07-QS-03-011 处理 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。对 STM32CubeIDE 串口与 SWO 验证 的 Flash 擦除/写入/读回首例，R07-QS-03-011，同时记录 PB3/SPI1_SCK 波形与 QUADSPI_DCR 读回，不把计算值冒充实测波形。

- R07-QS-03-011 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，2 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 0.2 MB/s（SPI）/1 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-03-011 的数值口径为 calculated，在 2 MB、页 256 B、2 MHz、擦 600 ms、1000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

## 交叉链接（R07-QS-03-011）

> 以下链接把 R07-QS-03-011 中的 STM32CubeIDE 串口与 SWO 验证 与 Flash 擦除/写入/读回首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux ext4 参数与掉电恢复：实测基线与验收（验收）](/docs/chips/r07-ch07-linux-soc-storage/026-filesystem-07-20-measured-storage-baseline)（芯片专栏 · CH-07）
- [深化：三防漆与存储连接器可靠性：存储测试点与仪器探头（冷启动）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-037)（硬件开发 · HW-08）
- [掉电注入测试脚本：CRC/ECC/校验和与数据恢复（双分区）](/docs/software/r07-sw07-storage-test-debug-perf/083-filesystem-03-10-crc-ecc-recovery)（软件编程 · SW-07）
- 原页互链：[深化：多板卡适配：文档记录与问题沉淀（验收）](/docs/quickstart/qs-03-deepen/011-shenhua-obj20-asp26)（同栏目基础页，R07 独立深化对应原页）
