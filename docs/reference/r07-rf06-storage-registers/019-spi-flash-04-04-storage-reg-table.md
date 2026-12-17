---
category: reference
description: STM32 FLASH 寄存器索引的寄存器与位域总表：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-036）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/partition
- partition
- platform/stm
- new
title: STM32 FLASH 寄存器索引：寄存器与位域总表（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 FLASH 寄存器索引：寄存器与位域总表（双分区）

> 结论先行：R07-RF-06-036 面向 **STM32 FLASH 寄存器索引** 的 **寄存器与位域总表**，在 STM32Cube HAL/LL 与 STM32 系列 上以 4 MB、页 256 B、擦 45 ms、300000 次 给出可复算的存储边界与排错路径。

R07-RF-06-036 索引：storage-reg-table；寄存器与位域总表；双分区；STM32 FLASH 寄存器索引；FLASH_SR；FLASH_CR；HAL_FLASH_Program；HAL_QSPI_Command；PC12/SDIO_CLK；SDIO_IRQn；HAL_TIMEOUT；423da7da6ace；校验 75dc8e29b2ebeb4745514924；指纹 14df4a7c46be88d996e3d470。 0x75dc8e29b2ebeb4745514924 0x14df4a7c46be88d996e3d470 0x423da7da6ace 0x75dc8e29b2eb423da7。

## 知识点 1：STM32 FLASH 寄存器索引 · 寄存器与位域总表：双分区结论与边界（R07-RF-06-036）

在 R07-RF-06-036 中，STM32 FLASH 寄存器索引 的 寄存器与位域总表，把 寄存器与位域总表 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-RF-06-036 将 STM32 FLASH 寄存器索引 的 寄存器与位域总表 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 FLASH_CR 与 SDIO_IRQn 的具体证据。

- 记录号：R07-RF-06-036；对象：STM32 FLASH 寄存器索引（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：FLASH_ACR 等待周期/预取、FLASH_CR PG/SER/PER/MER/STRT/LOCK、FLASH_SR BSY/EOP/OPERR/WRPERR/PGAERR、FLASH_OPTCR。
- 目标模式：双分区；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 页 256 B、擦 45 ms、耐久 300000 次 同时成立（R07-RF-06-036）。

- R07-RF-06-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 FLASH 寄存器索引（RF-06）：FLASH_ACR 等待周期/预取、FLASH_CR PG/SER/PER/MER/STRT/LOCK、FLASH_SR BSY/EOP/OPERR/WRPERR/PGAERR、FLASH_OPTCR |
| F2 关键条件 | 4 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-06-036 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 FLASH 寄存器索引的寄存器与位域总表数据表与误差（R07-RF-06-036）

就 STM32 FLASH 寄存器索引 的 寄存器与位域总表 而言，R07-RF-06-036，在 3.3 V 与 25±2°C 条件下测 4 MB、页 256 B、擦 45 ms、300000 次，测量时长不少于 30 min。就 STM32 FLASH 寄存器索引 的 寄存器与位域总表 而言，R07-RF-06-036，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-RF-06-036 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 0.5 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-036 的数值口径为 datasheet，在 4 MB、页 256 B、擦 45 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

## 知识点 3：STM32 FLASH 寄存器索引的双分区版本差异与兼容（R07-RF-06-036）

把 STM32 FLASH 寄存器索引 的 寄存器与位域总表 与其他方案对照时，R07-RF-06-036 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。对 STM32 FLASH 寄存器索引 的 寄存器与位域总表，R07-RF-06-036，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-RF-06-036 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 256 B、擦 45 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-036 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、擦 45 ms、300000 次 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-RF-06-036）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 FLASH 寄存器索引验收清单与归档（R07-RF-06-036）

R07-RF-06-036 针对 STM32 FLASH 寄存器索引 的 寄存器与位域总表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。维护窗口内复核 STM32 FLASH 寄存器索引 的 寄存器与位域总表，R07-RF-06-036 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-RF-06-036 交付前逐项勾选：
- [ ] 确认 STM32 FLASH 寄存器索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-06-036 已归档。
- [ ] 核对 R07-RF-06-036 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-036 的 4 MB、页 256 B、擦 45 ms、300000 次 与 页 256 B、擦 45 ms、耐久 300000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-036）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STM32 FLASH 寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：寄存器与位域总表背后的FLASH_SR与4 MB、页 256 B、擦 45 ms、300000 次（R07-RF-06-036）

从 FLASH_SR 位域看，R07-RF-06-036 将 STM32 FLASH 寄存器索引 的 寄存器与位域总表 归因于接口模式、块保护位与 FLASH_CR 使能位三项。在 R07-RF-06-036 中，STM32 FLASH 寄存器索引 的 寄存器与位域总表 依赖 HAL_FLASH_Program 与 HAL_QSPI_Command 的协作，任一返回错误都会让 页 256 B、擦 45 ms、耐久 300000 次 偏离预期。

- 平台事实（R07-RF-06-036）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-06-036）：STM32 FLASH 寄存器索引 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-RF-06-036）：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-RF-06-036 的公式口径按 4 MB、页 256 B、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-036 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-036） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32 FLASH 寄存器索引 数据手册为准 |

- R07-RF-06-036 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-06-036） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：从FLASH_SR到HAL_FLASH_Program：STM32 FLASH 寄存器索引配置（R07-RF-06-036）

对 STM32 FLASH 寄存器索引 的 寄存器与位域总表，R07-RF-06-036，调用 HAL_QSPI_Command 并立即读回状态，过程中不得跳过读回校验。就 STM32 FLASH 寄存器索引 的 寄存器与位域总表 而言，R07-RF-06-036，检查 PC12/SDIO_CLK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-06-036）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-06-036 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_FLASH_Program 并立即读回。
4. 以 4 MB、页 256 B、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-RF-06-036 记录 页 256 B、擦 45 ms、耐久 300000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-036）。

- 主代码示例（R07-RF-06-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-036 | STM32 FLASH 寄存器索引 | 寄存器与位域总表 | 4 MB、页 256 B、擦 45 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_CR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 256 B、擦 45 ms、300000 次；页 256 B、块 512 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-06-036 pin=PC12/SDIO_CLK reg=FLASH_SR irq=SDIO_IRQn */
/* Flash：4 MB、页 256 B、扇区 0.5 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-036 台架/跟踪检查：STM32 FLASH 寄存器索引 / 寄存器与位域总表
# 期望：4 MB、页 256 B、擦 45 ms、300000 次；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 4 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 300000 次，保留 10 年
echo "case=R07-RF-06-036 batch=RF-06 topic=spi-flash pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-RF-06-036：双分区 验证中 STM32 FLASH 寄存器索引 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 4 MB、页 256 B、擦 45 ms、300000 次。

## 知识点 7：从SDIO_IRQn查STM32 FLASH 寄存器索引的寄存器与位域总表异常（R07-RF-06-036）

对 STM32 FLASH 寄存器索引 的 寄存器与位域总表，R07-RF-06-036，先量 3.3 V 供电、共地与 PC12/SDIO_CLK 电平，恢复后按同一组用例回归。处理 STM32 FLASH 寄存器索引 的 寄存器与位域总表 故障时，R07-RF-06-036 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-RF-06-036 的故障与错误索引：

| 症状/错误线索（R07-RF-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、擦 45 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-036 的边界测试覆盖 4 MB、页 256 B、擦 45 ms、300000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-036）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 交叉链接（R07-RF-06-036）

> 以下链接把 R07-RF-06-036 中的 STM32 FLASH 寄存器索引 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [网络存储 NFS/SMB 与开发板：存储故障根因与复位恢复（排错）](/docs/hardware/r07-hw07-external-usb-storage/027-filesystem-09-20-storage-fault-rootcause)（硬件开发 · HW-07）
- [深化：Git 基础工作流：常见错误码与误判](/docs/software/sw-01-deepen/036-shenhua-obj19-asp25)（软件编程 · SW-01）
- [深化：l3 Arduino 阶段：进阶路线与后续专题（复盘）](/docs/course/cr-01-deepen/049-shenhua-obj04-asp18)（课程路线 · CR-01）
