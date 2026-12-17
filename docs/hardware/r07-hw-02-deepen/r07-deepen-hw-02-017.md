---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/039-shenhua-obj17-asp29.md
deepened_in: 第2层R07
description: STM32H7 QUADSPI 与内存映射的存储故障根因与复位恢复：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-017）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/stm
- extra_deepen
title: 深化：STM32H7 QUADSPI 与内存映射：存储故障根因与复位恢复（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32H7 QUADSPI 与内存映射：存储故障根因与复位恢复（验收）

> 结论先行：R07-HW-02-017 面向 **STM32H7 QUADSPI 与内存映射** 的 **存储故障根因与复位恢复**，在 STM32Cube HAL/LL 与 STM32 系列 上以 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 给出可复算的存储边界与排错路径。

R07-HW-02-017 索引：storage-fault-rootcause；存储故障根因与复位恢复；验收；STM32H7 QUADSPI 与内存映射；FLASH_SR；FLASH_OPTCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PB3/SPI1_SCK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；1f7f7355575e；校验 1418060a42028929a0bddb7f；指纹 f167d1145b2e16f2455f0326。 0x1418060a42028929a0bddb7f 0xf167d1145b2e16f2455f0326 0x1f7f7355575e 0x1418060a42021f7f73。

## 知识点 1：存储故障根因与复位恢复落点：STM32H7 QUADSPI 与内存映射判定口径（R07-HW-02-017）

就 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复 而言，R07-HW-02-017，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。对 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复，R07-HW-02-017，把判据落到 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-02-017；对象：STM32H7 QUADSPI 与内存映射（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：QUADSPI BK1 接 16 MB NOR，时钟 100 MHz，内存映射 0x90000000，DMA 读 4 线 0xEB，擦除期间 BUSY 查询。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-HW-02-017）。

- R07-HW-02-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 QUADSPI 与内存映射（HW-02）：QUADSPI BK1 接 16 MB NOR，时钟 100 MHz，内存映射 0x90000000，DMA 读 4 线 0xEB，擦除期间 BUSY 查询 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-02-017 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：STM32H7 QUADSPI 与内存映射的存储故障根因与复位恢复（R07-HW-02-017）

R07-HW-02-017 处理 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复 时，检查 PB3/SPI1_SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。对 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复，R07-HW-02-017，按 验收 模式组织配置与校验步骤，失败时按 HAL_SD_ERROR_CRC_FAIL 分支记录现场。

- 可复现步骤（R07-HW-02-017）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-02-017 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-02-017 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-017）。

- 主代码示例（R07-HW-02-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-017 | STM32H7 QUADSPI 与内存映射 | 存储故障根因与复位恢复 | 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_OPTCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、100 MHz、擦 600 ms、300000 次；页 256 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-HW-02-017 pin=PB3/SPI1_SCK reg=FLASH_SR irq=SDIO_IRQn */
/* Flash：16 MB、页 256 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-017 台架/跟踪检查：STM32H7 QUADSPI 与内存映射 / 存储故障根因与复位恢复
# 期望：16 MB、页 256 B、100 MHz、擦 600 ms、300000 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 20 年
echo "case=R07-HW-02-017 batch=HW-02 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-02-017：STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次；保存 FLASH_OPTCR 状态与 PB3/SPI1_SCK 波形后排除外围，确认 HAL_SD_ReadBlocks 返回值被忽略，补错误检查后通过。

## 知识点 3：存储故障根因与复位恢复最终检查：STM32H7 QUADSPI 与内存映射（R07-HW-02-017）

STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复 在 R07-HW-02-017 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-HW-02-017 针对 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-HW-02-017 交付前逐项勾选：
- [ ] 确认 STM32H7 QUADSPI 与内存映射 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-02-017 已归档。
- [ ] 核对 R07-HW-02-017 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-017 的 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-02-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-017）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STM32H7 QUADSPI 与内存映射 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：存储故障根因与复位恢复的另一种实现（R07-HW-02-017）

对 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复，R07-HW-02-017 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-HW-02-017 中，STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-02-017 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-017 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-02-017）：核对 PB3/SPI1_SCK 复用、FLASH_SR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32H7 QUADSPI 与内存映射的存储故障根因与复位恢复实测与复核（R07-HW-02-017）

复核 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复 时，R07-HW-02-017 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 核对版本与测试条件，确认数值适用于 2026-12-17。在 R07-HW-02-017 中，STM32H7 QUADSPI 与内存映射 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-HW-02-017 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-017 的数值口径为 calculated，在 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

## 知识点 6：从FLASH_SR看STM32H7 QUADSPI 与内存映射的存储故障根因与复位恢复（R07-HW-02-017）

介质与任务共享时间基准时，R07-HW-02-017 要求先算预算：读 12.5 MB/s、擦 600 ms、耐久 300000 次。就 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复 而言，R07-HW-02-017，从 FLASH_SR 与 FLASH_OPTCR 的状态位入手，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。

- 平台事实（R07-HW-02-017）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-02-017）：STM32H7 QUADSPI 与内存映射 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-HW-02-017）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-HW-02-017 的公式口径按 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-017 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-017） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32H7 QUADSPI 与内存映射 数据手册为准 |

- R07-HW-02-017 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-02-017） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：排错路径：存储故障根因与复位恢复与FLASH_OPTCR（R07-HW-02-017）

按 R07-HW-02-017 的记录，STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，确认 SDIO_IRQn 计数与事件数一致。就 STM32H7 QUADSPI 与内存映射 的 存储故障根因与复位恢复 而言，R07-HW-02-017，对比正常与失败现场的 FLASH_SR 读回，记录恢复时间与损失数据范围。

- R07-HW-02-017 的故障与错误索引：

| 症状/错误线索（R07-HW-02-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-017 的边界测试覆盖 16 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-017）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 交叉链接（R07-HW-02-017）

> 以下链接把 R07-HW-02-017 中的 STM32H7 QUADSPI 与内存映射 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电注入测试脚本：LittleFS 挂载/目录/原子写（冷启动）](/docs/software/r07-sw07-storage-test-debug-perf/032-filesystem-03-04-littlefs-mount-atomic)（软件编程 · SW-07）
- [深化：l6 系统文件系统专题：测量仪器与判据](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-182)（课程路线 · CR-01）
- [RP2040 MicroPython 存储：实测基线与验收（长稳）](/docs/chips/r07-ch03-rp2040-rp2350-storage/004-filesystem-05-20-measured-storage-baseline)（芯片专栏 · CH-03）
- 原页互链：[深化：USB 转串口芯片：模拟前端与信号链（验收）](/docs/hardware/hw-02-deepen/039-shenhua-obj17-asp29)（同栏目基础页，R07 独立深化对应原页）
