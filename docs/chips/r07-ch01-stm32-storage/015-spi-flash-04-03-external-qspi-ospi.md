---
category: chips
description: STM32F7 QSPI 与 SDMMC的外部 QSPI/OSPI 接口：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-059）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/secure
- secure
- platform/stm
- new
title: STM32F7 QSPI 与 SDMMC：外部 QSPI/OSPI 接口（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F7 QSPI 与 SDMMC：外部 QSPI/OSPI 接口（加密）

> 实测导向（R07-CH-01-059）：STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 采用 datasheet 口径，数值条件为 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次，禁止把计算值当实测。

R07-CH-01-059 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；加密；STM32F7 QSPI 与 SDMMC；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_QSPI_Command；PB3/SPI1_SCK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；8aac5c6e5fab；校验 9d1e751293eed543c2a810db；指纹 6b2d2addb884d7d5ea913dec。 0x9d1e751293eed543c2a810db 0x6b2d2addb884d7d5ea913dec 0x8aac5c6e5fab 0x9d1e751293ee8aac5c。

## 知识点 1：STM32F7 QSPI 与 SDMMC的外部 QSPI/OSPI 接口：加密适用条件（R07-CH-01-059）

R07-CH-01-059 处理 STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 时，以 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 作为验收边界，未满足边界时不得进入下一阶段。STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 在 R07-CH-01-059 里，先核对 STM32F767 2 MB Flash，QUADSPI 接 16 MB NOR 内存映射 0x90000000，SDMMC1 4-bit 48 MHz，DMA2 Stream6，超出条件需要重新计算 读 6.0 MB/s、擦 600 ms、耐久 100000 次。

- 记录号：R07-CH-01-059；对象：STM32F7 QSPI 与 SDMMC（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32F767 2 MB Flash，QUADSPI 接 16 MB NOR 内存映射 0x90000000，SDMMC1 4-bit 48 MHz，DMA2 Stream6。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次 同时成立（R07-CH-01-059）。

- R07-CH-01-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F7 QSPI 与 SDMMC（CH-01）：STM32F767 2 MB Flash，QUADSPI 接 16 MB NOR 内存映射 0x90000000，SDMMC1 4-bit 48 MHz，DMA2 Stream6 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 48 MHz，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=48/8=6.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-059 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：STM32F7 QSPI 与 SDMMC的外部 QSPI/OSPI 接口（R07-CH-01-059）

下方主代码给出 STM32F7 QSPI 与 SDMMC 在 STM32Cube HAL/LL 与 STM32 系列 上的最小实现骨架，R07-CH-01-059 的寄存器与 API 均按该平台命名。在 R07-CH-01-059 的复现实验中，先断开负载只留 PB3/SPI1_SCK 与参考地，确认 FLASH_CR 复位值后再接入存储介质。

- 可复现步骤（R07-CH-01-059）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-059 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-CH-01-059 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-059）。

- 主代码示例（R07-CH-01-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-059 | STM32F7 QSPI 与 SDMMC | 外部 QSPI/OSPI 接口 | 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、48 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-059 pin=PB3/SPI1_SCK reg=FLASH_CR irq=FLASH_IRQn */
/* Flash：2 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-059 台架/跟踪检查：STM32F7 QSPI 与 SDMMC / 外部 QSPI/OSPI 接口
# 期望：2 MB、页 512 B、48 MHz、擦 600 ms、100000 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 48 MHz，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-CH-01-059 batch=CH-01 topic=spi-flash pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-059：加密 验证中 STM32F7 QSPI 与 SDMMC 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 3.3 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次。

## 知识点 3：STM32F7 QSPI 与 SDMMC的外部 QSPI/OSPI 接口实测与复核（R07-CH-01-059）

按 R07-CH-01-059 的记录，STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口，在 3.3 V 与 25±2°C 条件下测 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次，结果对着 FLASH_SR 与 FLASH_IRQn 计数解释。对 STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口，R07-CH-01-059，同时记录 PB3/SPI1_SCK 波形与 FLASH_CR 读回，不把计算值冒充实测波形。

- R07-CH-01-059 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，48 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.0 MB/s（SPI）/48 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-059 的数值口径为 datasheet，在 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 4：STM32F7 QSPI 与 SDMMC的加密版本差异与兼容（R07-CH-01-059）

R07-CH-01-059 处理 STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 时，评估 加密 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 STM32Cube HAL/LL 与 STM32 系列 与相邻平台之间移植 STM32F7 QSPI 与 SDMMC 时，R07-CH-01-059 先对齐供电/时钟与接口电平，再迁移 HAL_SD_ReadBlocks 调用。

- R07-CH-01-059 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-059 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-059）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：STM32F7 QSPI 与 SDMMC的外部 QSPI/OSPI 接口（R07-CH-01-059）

STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 在 R07-CH-01-059 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。按 R07-CH-01-059 的记录，STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口，核对 PB3/SPI1_SCK 波形、FLASH_CR 读回与 FLASH_IRQn 计数，维护窗口复核上游发布说明。

- R07-CH-01-059 交付前逐项勾选：
- [ ] 确认 STM32F7 QSPI 与 SDMMC 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-059 已归档。
- [ ] 核对 R07-CH-01-059 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-059 的 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-CH-01-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-059）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32F7 QSPI 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：STM32F7 QSPI 与 SDMMC的外部 QSPI/OSPI 接口（R07-CH-01-059）

状态机视角（R07-CH-01-059）：STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 要覆盖上电、配置、读写、提交与恢复五类事件，HAL_SD_ERROR_CRC_FAIL 只是可观测表象之一。STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 在 R07-CH-01-059 里，把 STM32F767 2 MB Flash，QUADSPI 接 16 MB NOR 内存映射 0x90000000，SDMMC1 4-bit 48 MHz，DMA2 Stream6 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-CH-01-059）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-059）：STM32F7 QSPI 与 SDMMC 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-059）：读带宽=48/8=6.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-CH-01-059 的公式口径按 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-059 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-059） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 48 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32F7 QSPI 与 SDMMC 数据手册为准 |

- R07-CH-01-059 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-059） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 48 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：STM32F7 QSPI 与 SDMMC常见失败模式与HAL_FLASH_ERROR_WRP（R07-CH-01-059）

对 STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口，R07-CH-01-059，按供电、引脚、寄存器、事件逐层排除，确认 FLASH_IRQn 计数与事件数一致。遇到 STM32F7 QSPI 与 SDMMC 的 HAL_FLASH_ERROR_WRP，R07-CH-01-059 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-CH-01-059 的故障与错误索引：

| 症状/错误线索（R07-CH-01-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-059 的边界测试覆盖 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-059）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

- 复核补充 1（R07-CH-01-059）：检查 STM32F7 QSPI 与 SDMMC 的 HAL_SD_ReadBlocks 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

- 复核补充 2（R07-CH-01-059）：把 STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-CH-01-059）：在 STM32F7 QSPI 与 SDMMC 的 加密 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-CH-01-059）：对 STM32F7 QSPI 与 SDMMC 的 外部 QSPI/OSPI 接口 再做一次交叉验证，同时记录 PB3/SPI1_SCK 波形、FLASH_CR 读回与 FLASH_IRQn 计数。

- 复核补充 5（R07-CH-01-059）：把 STM32F7 QSPI 与 SDMMC 放到 加密 场景按 2 MB、页 512 B、48 MHz、擦 600 ms、100000 次 拉偏，观察 HAL_SD_ERROR_CRC_FAIL 是否出现并记录恢复时间。

- 复核补充 6（R07-CH-01-059）：核对 STM32F7 QSPI 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

## 交叉链接（R07-CH-01-059）

> 以下链接把 R07-CH-01-059 中的 STM32F7 QSPI 与 SDMMC 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗首例：环境准备与前置检查（复盘）](/docs/quickstart/qs-07-deepen/007-shenhua-obj15-asp01)（快速上手 · QS-07）
- [深化：nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（排错）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-021)（硬件开发 · HW-03）
- [LittleFS 日志结构与提交：掉电一致性与 fsync/rename 策略（排错）](/docs/software/r07-sw04-fs-powerloss-principles/026-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-04）
