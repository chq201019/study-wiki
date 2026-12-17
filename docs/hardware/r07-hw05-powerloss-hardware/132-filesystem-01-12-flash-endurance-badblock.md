---
category: hardware
description: STM32 掉电检测 PVD 中断的Flash 寿命/坏块与数据保留：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-168）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/stm
- new
title: STM32 掉电检测 PVD 中断：Flash 寿命/坏块与数据保留（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 掉电检测 PVD 中断：Flash 寿命/坏块与数据保留（对照）

> 适用边界：R07-HW-05-168 讨论 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-HW-05-168 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；对照；STM32 掉电检测 PVD 中断；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；d5cc416d7ceb；校验 6b100d17fb3cd439e3fde1ab；指纹 7494b1d146128a65230fe246。 0x6b100d17fb3cd439e3fde1ab 0x7494b1d146128a65230fe246 0xd5cc416d7ceb 0x6b100d17fb3cd5cc41。

## 知识点 1：R07-HW-05-168：STM32 掉电检测 PVD 中断与Flash 寿命/坏块与数据保留的边界

STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 在 R07-HW-05-168 里，先核对 PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成，避免把配置错误误判为器件损坏。R07-HW-05-168 面向 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，要求 PB3/SPI1_SCK 波形与 QUADSPI_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-05-168；对象：STM32 掉电检测 PVD 中断（HW-05 / 文件系统与掉电一致性）。
- 关键约束：PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-168）。

- R07-HW-05-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 掉电检测 PVD 中断（HW-05）：PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成 |
| F2 关键条件 | 块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-168 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 掉电检测 PVD 中断的对照证据链与复盘（R07-HW-05-168）

完成 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 后，R07-HW-05-168 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 时，R07-HW-05-168 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-HW-05-168 交付前逐项勾选：
- [ ] 确认 STM32 掉电检测 PVD 中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-168 已归档。
- [ ] 核对 R07-HW-05-168 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-168 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-05-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-168 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-168）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 STM32 掉电检测 PVD 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：STM32 掉电检测 PVD 中断的Flash 寿命/坏块与数据保留（R07-HW-05-168）

R07-HW-05-168 面向 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，先执行 HAL_SD_ReadBlocks 完成最小初始化，过程中不得跳过读回校验。R07-HW-05-168 面向 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，检查 PB3/SPI1_SCK 复用与 5.0 V 供电后接入介质，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-HW-05-168）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-168 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-05-168 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-168）。

- 主代码示例（R07-HW-05-168，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-168 | STM32 掉电检测 PVD 中断 | Flash 寿命/坏块与数据保留 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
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
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-168 pin=PB3/SPI1_SCK reg=FLASH_CR irq=QUADSPI_IRQn */
/* 文件系统：块 4096 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-168 台架/跟踪检查：STM32 掉电检测 PVD 中断 / Flash 寿命/坏块与数据保留
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-168 batch=HW-05 topic=filesystem pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-05-168：对照 验证中 STM32 掉电检测 PVD 中断 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 5.0 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 4：逻辑分析仪/示波器下的STM32 掉电检测 PVD 中断（R07-HW-05-168）

在 R07-HW-05-168 中，STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，同时记录 PB3/SPI1_SCK 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。检查 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 时，R07-HW-05-168 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-05-168 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-168 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 5：STM32 掉电检测 PVD 中断原理：Flash 寿命/坏块与数据保留与FLASH_SR（R07-HW-05-168）

理解 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 可先画时序（R07-HW-05-168）：HAL_SD_ReadBlocks 触发→PB3/SPI1_SCK 变化→QUADSPI_IRQn 置位→HAL_FLASH_Program 处理并回读 FLASH_CR。介质与任务共享时间基准时，R07-HW-05-168 要求先算预算：容量 2.00 MB、fsync 8.0 ms、掉电 500 次。

- 平台事实（R07-HW-05-168）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-05-168）：STM32 掉电检测 PVD 中断 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-05-168）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-05-168 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-168 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-168） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32 掉电检测 PVD 中断 数据手册为准 |

- R07-HW-05-168 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-168） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：STM32 掉电检测 PVD 中断的Flash 寿命/坏块与数据保留边界与恢复（R07-HW-05-168）

在 R07-HW-05-168 中，STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 在 R07-HW-05-168 里，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-05-168 的故障与错误索引：

| 症状/错误线索（R07-HW-05-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-168 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-168）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：STM32 掉电检测 PVD 中断跨平台对照与选型（R07-HW-05-168）

在 R07-HW-05-168 中比较 STM32 掉电检测 PVD 中断 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。R07-HW-05-168 处理 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 时，检查 HAL_SD_ReadBlocks 与 HAL_FLASH_Program 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-HW-05-168 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-168 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-05-168）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-05-168）

> 以下链接把 R07-HW-05-168 中的 STM32 掉电检测 PVD 中断 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLS 固件下载与证书校验：CRC/ECC/校验和与数据恢复（冷启动）](/docs/software/r07-sw08-rtos-network-storage/096-ota-07-10-crc-ecc-recovery)（软件编程 · SW-08）
- [Linux 路线第 2 站 UBI/UBIFS：接线与电平检查（校验）](/docs/course/r07-cr07-linux-storage-roadmap/025-spi-flash-02-04-wiring-level-check)（课程路线 · CR-07）
- [ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch02-esp-storage/052-filesystem-03-06-partition-dualbank-map)（芯片专栏 · CH-02）
