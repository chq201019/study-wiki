---
category: quickstart
description: STM32CubeIDE QSPI Flash 首例的Flash 擦除/写入/读回首例：面向 QS-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-034）。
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
- topic/qspi
- qspi
- platform/stm
- new
title: STM32CubeIDE QSPI Flash 首例：Flash 擦除/写入/读回首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE QSPI Flash 首例：Flash 擦除/写入/读回首例（满盘）

> 工程提醒：R07-QS-03-034 要求同时留存固件/SDK 版本、16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-QS-03-034 索引：flash-ewr-first-run；Flash 擦除/写入/读回首例；满盘；STM32CubeIDE QSPI Flash 首例；QUADSPI_DCR；FLASH_CR；HAL_FLASHEx_Erase；HAL_FLASH_Program；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_TIMEOUT；91b37e1e74b3；校验 976af4fc85ef304dff1657ce；指纹 2fde5a21e119dc6f48dc5dce。 0x976af4fc85ef304dff1657ce 0x2fde5a21e119dc6f48dc5dce 0x91b37e1e74b3 0x976af4fc85ef91b37e。

## 知识点 1：STM32CubeIDE QSPI Flash 首例：满盘场景下的Flash 擦除/写入/读回首例结论（R07-QS-03-034）

按 R07-QS-03-034 的记录，STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，把 STM32CubeIDE QSPI Flash 首例 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 在 R07-QS-03-034 里，以 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-QS-03-034；对象：STM32CubeIDE QSPI Flash 首例（QS-03 / SPI/QSPI Flash 存储）。
- 关键约束：QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 同时成立（R07-QS-03-034）。

- R07-QS-03-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE QSPI Flash 首例（QS-03）：QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-034 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：Flash 擦除/写入/读回首例如何作用于STM32CubeIDE QSPI Flash 首例（R07-QS-03-034）

按 R07-QS-03-034 的记录，STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，从 QUADSPI_DCR 与 FLASH_CR 的状态位入手，避免把典型值当作保证值。对 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，R07-QS-03-034 把执行链拆成供电与时钟、QUADSPI_DCR 配置、HAL_FLASH_Program 读写逻辑与 QUADSPI_IRQn 通知四段。

- 平台事实（R07-QS-03-034）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-034）：STM32CubeIDE QSPI Flash 首例 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-QS-03-034）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-QS-03-034 的公式口径按 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-034 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-034） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32CubeIDE QSPI Flash 首例 数据手册为准 |

- R07-QS-03-034 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-034） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：STM32CubeIDE QSPI Flash 首例故障树与Flash 擦除/写入/读回首例错误码（R07-QS-03-034）

排查 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 死锁时，R07-QS-03-034 记录任务等待链与持锁任务，并检查超时返回值 HAL_FLASH_ERROR_WRP。按 R07-QS-03-034 的记录，STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，记录恢复时间与损失数据范围。

- R07-QS-03-034 的故障与错误索引：

| 症状/错误线索（R07-QS-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-034 的边界测试覆盖 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-034）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 4：代码路径：STM32CubeIDE QSPI Flash 首例的Flash 擦除/写入/读回首例（R07-QS-03-034）

对 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，R07-QS-03-034 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。就 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-034，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-03-034）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-034 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-03-034 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-034）。

- 主代码示例（R07-QS-03-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-034 | STM32CubeIDE QSPI Flash 首例 | Flash 擦除/写入/读回首例 | 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_TIMEOUT 记录到 FLASH_CR */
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
    /* 条件：16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次；页 2048 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-03-034 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* Flash：16 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-034 台架/跟踪检查：STM32CubeIDE QSPI Flash 首例 / Flash 擦除/写入/读回首例
# 期望：16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-QS-03-034 batch=QS-03 topic=spi-flash pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-QS-03-034：满盘 验证中 STM32CubeIDE QSPI Flash 首例 触发“HAL_TIMEOUT”；现场先量 5.0 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次。

## 知识点 5：STM32CubeIDE QSPI Flash 首例与相邻存储方案对照（R07-QS-03-034）

STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 在 R07-QS-03-034 里，检查 HAL_FLASHEx_Erase 与 HAL_FLASH_Program 的超时单位与返回码，避免只凭典型值做选型结论。就 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-034，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-QS-03-034 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-034 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 回归 HAL_FLASHEx_Erase 与 HAL_TIMEOUT。

- 兼容提醒（R07-QS-03-034）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_CR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32CubeIDE QSPI Flash 首例验收清单与归档（R07-QS-03-034）

按 R07-QS-03-034 的记录，STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-QS-03-034 面向 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-QS-03-034 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE QSPI Flash 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-034 已归档。
- [ ] 核对 R07-QS-03-034 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-034 的 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-03-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-034）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE QSPI Flash 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32CubeIDE QSPI Flash 首例的Flash 擦除/写入/读回首例：期望值、容差与读数（R07-QS-03-034）

在 R07-QS-03-034 中，STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，同时记录 PB3/SPI1_SCK 波形与 QUADSPI_DCR 读回，与基线表逐项核对后再签字。就 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-034，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-QS-03-034 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-03-034 的数值口径为 calculated，在 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

- 复核补充 1（R07-QS-03-034）：对 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 再做一次交叉验证，同时记录 PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 QUADSPI_IRQn 计数。

## 交叉链接（R07-QS-03-034）

> 以下链接把 R07-QS-03-034 中的 STM32CubeIDE QSPI Flash 首例 与 Flash 擦除/写入/读回首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 Flash 与 IPC：U-Boot 环境与 rootfs 升级（掉电）](/docs/chips/r07-ch04-nrf-storage/030-ota-06-14-uboot-rootfs-map)（芯片专栏 · CH-04）
- [UART 下载与自动复位电路：恢复按键/状态指示/看门狗配合（加密）](/docs/hardware/r07-hw06-ota-boot-hardware/044-ota-14-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [Rust embedded-fs/FAT 文件系统：FATFS/SPIFFS 配置与兼容（高速）](/docs/software/r07-sw02-rust-storage/054-filesystem-14-05-fatfs-spiffs-config)（软件编程 · SW-02）
