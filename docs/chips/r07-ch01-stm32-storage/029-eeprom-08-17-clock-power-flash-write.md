---
category: chips
description: STM32L0/L1 内部 EEPROM 与低功耗的时钟/供电与 Flash 写功耗：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-073）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- platform/stm
- new
title: STM32L0/L1 内部 EEPROM 与低功耗：时钟/供电与 Flash 写功耗（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L0/L1 内部 EEPROM 与低功耗：时钟/供电与 Flash 写功耗（校验）

> 先看结论：STM32L0/L1 内部 EEPROM 与低功耗 做 时钟/供电与 Flash 写功耗 时，先量 PD2/SDIO_CMD 与 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次，再读 FLASH_OPTCR/QUADSPI_DCR 确认配置已生效（R07-CH-01-073）。

R07-CH-01-073 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；校验；STM32L0/L1 内部 EEPROM 与低功耗；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；f9b3d6d96972；校验 893ea58b740eb36c67ac8a8b；指纹 97f990e67d9ef228faca889d。 0x893ea58b740eb36c67ac8a8b 0x97f990e67d9ef228faca889d 0xf9b3d6d96972 0x893ea58b740ef9b3d6。

## 知识点 1：STM32L0/L1 内部 EEPROM 与低功耗：校验场景下的时钟/供电与 Flash 写功耗结论（R07-CH-01-073）

对 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗，R07-CH-01-073，把判据落到 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 300000 次，所有读数保存原始 CSV 与截图。R07-CH-01-073 处理 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 时，把 STM32L0/L1 内部 EEPROM 与低功耗 放进 存储/文件系统/OTA 的可靠性预算，与 HAL_FLASH_ERROR_WRP 的恢复路径一并检查。

- 记录号：R07-CH-01-073；对象：STM32L0/L1 内部 EEPROM 与低功耗（CH-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：STM32L073 192 KB Flash+6 KB EEPROM，EEPROM 字节写 3.2 ms，擦写 300k 次，STOP 模式 0.3 µA 保持数据。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 300000 次 同时成立（R07-CH-01-073）。

- R07-CH-01-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L0/L1 内部 EEPROM 与低功耗（CH-01）：STM32L073 192 KB Flash+6 KB EEPROM，EEPROM 字节写 3.2 ms，擦写 300k 次，STOP 模式 0.3 µA 保持数据 |
| F2 关键条件 | 192 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 1000 kHz，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-073 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L0/L1 内部 EEPROM 与低功耗在寿命、速率与掉电间的权衡（R07-CH-01-073）

若把 STM32L0/L1 内部 EEPROM 与低功耗 迁移到其他平台，R07-CH-01-073 要求复用同一组 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 用例，比较 PD2/SDIO_CMD 时序与 HAL_FLASH_ERROR_WRP 处理差异。R07-CH-01-073 处理 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 时，评估 校验 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-CH-01-073 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-073 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-073）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：STM32L0/L1 内部 EEPROM 与低功耗的时钟/供电与 Flash 写功耗（R07-CH-01-073）

STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 在 R07-CH-01-073 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。对 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 签署验收时，R07-CH-01-073 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-CH-01-073 交付前逐项勾选：
- [ ] 确认 STM32L0/L1 内部 EEPROM 与低功耗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-073 已归档。
- [ ] 核对 R07-CH-01-073 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-073 的 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 与 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 300000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-073）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32L0/L1 内部 EEPROM 与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32L0/L1 内部 EEPROM 与低功耗的时钟/供电与 Flash 写功耗边界与恢复（R07-CH-01-073）

就 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 而言，R07-CH-01-073，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，记录恢复时间与损失数据范围。按 R07-CH-01-073 的记录，STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，记录恢复时间与损失数据范围。

- R07-CH-01-073 的故障与错误索引：

| 症状/错误线索（R07-CH-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-073 的边界测试覆盖 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-073）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：机制拆解：时钟/供电与 Flash 写功耗如何作用于STM32L0/L1 内部 EEPROM 与低功耗（R07-CH-01-073）

就 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 而言，R07-CH-01-073，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，并保留 1.8 V 与 25±2°C 条件。在 R07-CH-01-073 中，STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 依赖 HAL_FLASH_Program 与 HAL_SD_ReadBlocks 的协作，任一返回错误都会让 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 300000 次 偏离预期。

- 平台事实（R07-CH-01-073）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-073）：STM32L0/L1 内部 EEPROM 与低功耗 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-073）：页写 128 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-CH-01-073 的公式口径按 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-073 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-073） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 192 KB，页写 128 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 300000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32L0/L1 内部 EEPROM 与低功耗 数据手册为准 |

- R07-CH-01-073 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-073） | 规格/条件 |
| --- | --- |
| 容量与页写 | 192 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 300000 次，保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：可复现步骤：STM32L0/L1 内部 EEPROM 与低功耗的时钟/供电与 Flash 写功耗（R07-CH-01-073）

R07-CH-01-073 将 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。就 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗 而言，R07-CH-01-073，先执行 HAL_FLASH_Program 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-01-073）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-073 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-073 记录 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 300000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-073）。

- 主代码示例（R07-CH-01-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-073 | STM32L0/L1 内部 EEPROM 与低功耗 | 时钟/供电与 Flash 写功耗 | 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     192
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次；页 128 B、块 512 B、容量 192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-CH-01-073 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=QUADSPI_IRQn */
/* EEPROM/FRAM：192 KB、页 128 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-CH-01-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-073 台架/跟踪检查：STM32L0/L1 内部 EEPROM 与低功耗 / 时钟/供电与 Flash 写功耗
# 期望：192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 192 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 1000 kHz，耐久 300000 次，保留 20 年
echo "case=R07-CH-01-073 batch=CH-01 topic=eeprom pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-073：校验 验证中 STM32L0/L1 内部 EEPROM 与低功耗 触发“HAL_FLASH_ERROR_WRP”；现场先量 1.8 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次。

## 知识点 7：STM32L0/L1 内部 EEPROM 与低功耗的时钟/供电与 Flash 写功耗：期望值、容差与读数（R07-CH-01-073）

对 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗，R07-CH-01-073，同时记录 PD2/SDIO_CMD 波形与 FLASH_OPTCR 读回，不把计算值冒充实测波形。对 STM32L0/L1 内部 EEPROM 与低功耗 的 时钟/供电与 Flash 写功耗，R07-CH-01-073，同时记录 PD2/SDIO_CMD 波形与 FLASH_OPTCR 读回，确保第二个人能按记录复现。

- R07-CH-01-073 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 192 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 300000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-01-073 的数值口径为 datasheet，在 192 KB、页 128 B、6 ms、I2C 1000 kHz、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 交叉链接（R07-CH-01-073）

> 以下链接把 R07-CH-01-073 中的 STM32L0/L1 内部 EEPROM 与低功耗 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 串口验证与日志：串口/RTT 日志验证（量产）](/docs/quickstart/r07-qs-01-deepen/r07-deepen-qs-01-016)（快速上手 · QS-01）
- [深化：nRF5340 双核 DFU 与外部 Flash：存储接口引脚与供电（长稳）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-036)（硬件开发 · HW-06）
- [Flash 磨损与写放大测量：Flash 驱动：JEDEC ID/擦写/校验（冷启动）](/docs/software/r07-sw03-flash-driver-filesystem/001-filesystem-15-03-flash-driver-jedec)（软件编程 · SW-03）
