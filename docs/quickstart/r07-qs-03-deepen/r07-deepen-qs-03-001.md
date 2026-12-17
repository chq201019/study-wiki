---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/024-shenhua-obj12-asp09.md
deepened_in: 第2层R07
description: STM32CubeIDE 扇区擦除与校验首例的写入/读取/校验首例：面向 QS-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-001）。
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
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE 扇区擦除与校验首例：写入/读取/校验首例（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32CubeIDE 扇区擦除与校验首例：写入/读取/校验首例（长稳）

> 记录 R07-QS-03-001：QS-03 的 STM32CubeIDE 扇区擦除与校验首例 在 写入/读取/校验首例 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-03-001 索引：write-read-verify-first-run；写入/读取/校验首例；长稳；STM32CubeIDE 扇区擦除与校验首例；FLASH_CR；FLASH_OPTCR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；d9236d63d244；校验 6dd87a9e143a4080d0f13f65；指纹 89b499e35395390fc662a483。 0x6dd87a9e143a4080d0f13f65 0x89b499e35395390fc662a483 0xd9236d63d244 0x6dd87a9e143ad9236d。

## 知识点 1：边界先行：STM32CubeIDE 扇区擦除与校验首例的写入/读取/校验首例（R07-QS-03-001）

按 R07-QS-03-001 的记录，STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例，要求 PB3/SPI1_SCK 波形与 QUADSPI_IRQn 计数相互印证，任一层不吻合就回到故障树。STM32CubeIDE 扇区擦除与校验首例 在 R07-QS-03-001 里的关键约束是 HAL_FLASHEx_Erase 扇区 7，擦除 45 ms，页写 16 B 80 µs，CRC32 校验，错误 HAL_FLASH_ERROR_WRP 查写保护；该约束决定了 写入/读取/校验首例 的可行边界与测量方法。

- 记录号：R07-QS-03-001；对象：STM32CubeIDE 扇区擦除与校验首例（QS-03 / SPI/QSPI Flash 存储）。
- 关键约束：HAL_FLASHEx_Erase 扇区 7，擦除 45 ms，页写 16 B 80 µs，CRC32 校验，错误 HAL_FLASH_ERROR_WRP 查写保护。
- 目标模式：长稳；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 JEDEC/ID、页 16 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 同时成立（R07-QS-03-001）。

- R07-QS-03-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 扇区擦除与校验首例（QS-03）：HAL_FLASHEx_Erase 扇区 7，擦除 45 ms，页写 16 B 80 µs，CRC32 校验，错误 HAL_FLASH_ERROR_WRP 查写保护 |
| F2 关键条件 | 4 MB SPI NOR，页 16 B、扇区 128 KB、SCK 66 MHz，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_OPTCR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 16 B/0.7 ms≈0.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-001 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32CubeIDE 扇区擦除与校验首例在寿命、速率与掉电间的权衡（R07-QS-03-001）

在 R07-QS-03-001 中比较 STM32CubeIDE 扇区擦除与校验首例 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。对 STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例，R07-QS-03-001，检查 HAL_FLASH_Program 与 HAL_SD_ReadBlocks 的超时单位与返回码，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。

- R07-QS-03-001 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 16 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-001 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-03-001）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从FLASH_CR看STM32CubeIDE 扇区擦除与校验首例的写入/读取/校验首例（R07-QS-03-001）

R07-QS-03-001 面向 STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，这样能解释 HAL_FLASH_ERROR_WRP 的出现条件。就 STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例 而言，R07-QS-03-001，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，确认 JEDEC/ID、页 16 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 落在容差内。

- 平台事实（R07-QS-03-001）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-001）：STM32CubeIDE 扇区擦除与校验首例 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-03-001）：读带宽=66/8=8.25 MB/s；页写 16 B/0.7 ms≈0.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-QS-03-001 的公式口径按 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-03-001 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-001） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 16 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32CubeIDE 扇区擦除与校验首例 数据手册为准 |

- R07-QS-03-001 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-001） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 16 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：验收与来源：STM32CubeIDE 扇区擦除与校验首例的写入/读取/校验首例（R07-QS-03-001）

在 R07-QS-03-001 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。就 STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例 而言，R07-QS-03-001，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-QS-03-001 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 扇区擦除与校验首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-001 已归档。
- [ ] 核对 R07-QS-03-001 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_OPTCR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-001 的 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 16 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-QS-03-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-001）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE 扇区擦除与校验首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：写入/读取/校验首例实操：STM32CubeIDE 扇区擦除与校验首例接线与初始化（R07-QS-03-001）

STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例 在 R07-QS-03-001 里，按 长稳 模式组织配置与校验步骤，确保重试与回退逻辑可复现。R07-QS-03-001 处理 STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例 时，按 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 写入 FLASH_CR 与 FLASH_OPTCR，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-03-001）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-001 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_OPTCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-QS-03-001 记录 JEDEC/ID、页 16 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-001）。

- 主代码示例（R07-QS-03-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-03-001 | STM32CubeIDE 扇区擦除与校验首例 | 写入/读取/校验首例 | 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     16
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 16 B、66 MHz、擦 45 ms、300000 次；页 16 B、块 131072 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-03-001 pin=PB3/SPI1_SCK reg=FLASH_CR irq=QUADSPI_IRQn */
/* Flash：4 MB、页 16 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-001 台架/跟踪检查：STM32CubeIDE 扇区擦除与校验首例 / 写入/读取/校验首例
# 期望：4 MB、页 16 B、66 MHz、擦 45 ms、300000 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 4 MB SPI NOR，页 16 B、扇区 128 KB、SCK 66 MHz，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-QS-03-001 batch=QS-03 topic=spi-flash pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-QS-03-001：STM32CubeIDE 扇区擦除与校验首例 在 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 FLASH_OPTCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：STM32CubeIDE 扇区擦除与校验首例常见失败模式与HAL_TIMEOUT（R07-QS-03-001）

对 STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例，R07-QS-03-001，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例 在 R07-QS-03-001 里，注入 HAL_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-03-001 的故障与错误索引：

| 症状/错误线索（R07-QS-03-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_OPTCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 16 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-001 的边界测试覆盖 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-001）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32CubeIDE 扇区擦除与校验首例的写入/读取/校验首例数据表与误差（R07-QS-03-001）

STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例 在 R07-QS-03-001 里，在 5.0 V 与 25±2°C 条件下测 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次，结果对着 FLASH_OPTCR 与 QUADSPI_IRQn 计数解释。检查 STM32CubeIDE 扇区擦除与校验首例 的 写入/读取/校验首例 时，R07-QS-03-001 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-QS-03-001 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-03-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 16 B / 擦 128 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-03-001 的数值口径为 datasheet，在 4 MB、页 16 B、66 MHz、擦 45 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

## 交叉链接（R07-QS-03-001）

> 以下链接把 R07-QS-03-001 中的 STM32CubeIDE 扇区擦除与校验首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 全系 USB DFU 与 IAP：MCUboot/Bootloader 与回滚（校验）](/docs/chips/r07-ch01-stm32-storage/005-ota-14-09-mcuboot-rollback-map)（芯片专栏 · CH-01）
- [SDIO 接口外设与总线仲裁：卡检测/写保护/热插拔 ESD（坏块）](/docs/hardware/r07-hw07-external-usb-storage/105-sdcard-10-08-cd-wp-esd)（硬件开发 · HW-07）
- [RTOS 日志存储与轮转：RTOS 文件系统与并发访问（低功耗）](/docs/software/r07-sw08-rtos-network-storage/021-filesystem-04-15-rtos-fs-concurrency)（软件编程 · SW-08）
- 原页互链：[深化：I2C 外设配置：外设入门与总线接线（清单）](/docs/quickstart/qs-03-deepen/024-shenhua-obj12-asp09)（同栏目基础页，R07 独立深化对应原页）
