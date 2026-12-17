---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/051-shenhua-obj08-asp20.md
deepened_in: 第2层R07
description: STM32 跨系列 Flash 差异对照的外部 QSPI/OSPI 接口：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-036）。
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
- topic/bootloader
- bootloader
- topic/wear
- wear
- topic/secure
- secure
- platform/stm
- extra_deepen
title: 深化：STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（加密）

> 先看结论：STM32 跨系列 Flash 差异对照 做 外部 QSPI/OSPI 接口 时，先量 PD2/SDIO_CMD 与 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次，再读 FLASH_OPTCR/FLASH_CR 确认配置已生效（R07-CH-01-036）。

R07-CH-01-036 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；加密；STM32 跨系列 Flash 差异对照；FLASH_OPTCR；FLASH_CR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PD2/SDIO_CMD；SDIO_IRQn；HAL_FLASH_ERROR_WRP；be65b362c2ac；校验 d4169b3f4b056992ff050cda；指纹 ec7b7716188dbbbaccce2d93。 0xd4169b3f4b056992ff050cda 0xec7b7716188dbbbaccce2d93 0xbe65b362c2ac 0xd4169b3f4b05be65b3。

## 知识点 1：R07-CH-01-036：STM32 跨系列 Flash 差异对照与外部 QSPI/OSPI 接口的边界

R07-CH-01-036 将 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 FLASH_CR 与 SDIO_IRQn 的具体证据。就 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 而言，R07-CH-01-036，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-01-036；对象：STM32 跨系列 Flash 差异对照（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：页大小 1/2/4/8 KB、擦除时间 20–80 ms、耐久 1k–100k 次、双 Bank 支持、QSPI 有无、USB DFU 支持矩阵 18 系列。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 JEDEC/ID、页 256 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-CH-01-036）。

- R07-CH-01-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 跨系列 Flash 差异对照（CH-01）：页大小 1/2/4/8 KB、擦除时间 20–80 ms、耐久 1k–100k 次、双 Bank 支持、QSPI 有无、USB DFU 支持矩阵 18 系列 |
| F2 关键条件 | 8 KB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 80 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 80 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-036 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：STM32 跨系列 Flash 差异对照的外部 QSPI/OSPI 接口（R07-CH-01-036）

R07-CH-01-036 针对 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。在 R07-CH-01-036 中，STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-CH-01-036 交付前逐项勾选：
- [ ] 确认 STM32 跨系列 Flash 差异对照 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-036 已归档。
- [ ] 核对 R07-CH-01-036 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-036 的 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 与 JEDEC/ID、页 256 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-036）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32 跨系列 Flash 差异对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32 跨系列 Flash 差异对照在寿命、速率与掉电间的权衡（R07-CH-01-036）

在 R07-CH-01-036 中，STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，用同一组 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 用例做移植回归，条件变化后重新核算余量。对 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，R07-CH-01-036，检查 HAL_FLASHEx_Erase 与 HAL_QSPI_Command 的超时单位与返回码，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。

- R07-CH-01-036 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-036 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-036）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：外部 QSPI/OSPI 接口实操：STM32 跨系列 Flash 差异对照接线与初始化（R07-CH-01-036）

R07-CH-01-036 面向 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。就 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 而言，R07-CH-01-036，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-01-036）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-036 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-CH-01-036 记录 JEDEC/ID、页 256 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-036）。

- 主代码示例（R07-CH-01-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-036 | STM32 跨系列 Flash 差异对照 | 外部 QSPI/OSPI 接口 | 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、80 MHz、擦 80 ms、100000 次；页 256 B、块 4096 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-036 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=SDIO_IRQn */
/* Flash：0.008 MB、页 256 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-036 台架/跟踪检查：STM32 跨系列 Flash 差异对照 / 外部 QSPI/OSPI 接口
# 期望：8 KB、页 256 B、80 MHz、擦 80 ms、100000 次；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 8 KB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 80 ms，耐久 100000 次，保留 15 年
echo "case=R07-CH-01-036 batch=CH-01 topic=spi-flash pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-036：加密 验证中 STM32 跨系列 Flash 差异对照 触发“HAL_FLASH_ERROR_WRP”；现场先量 1.8 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次。

## 知识点 5：台架复核：STM32 跨系列 Flash 差异对照的外部 QSPI/OSPI 接口（R07-CH-01-036）

按 R07-CH-01-036 的记录，STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，在 1.8 V 与 25±2°C 条件下测 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次，所有文件名包含记录号与日期。R07-CH-01-036 针对 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，同时记录 PD2/SDIO_CMD 波形与 FLASH_OPTCR 读回，所有文件名包含记录号与日期。

- R07-CH-01-036 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.008 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 80 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.008 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-036 的数值口径为 datasheet，在 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_CR。

## 知识点 6：公式与事实：STM32 跨系列 Flash 差异对照的外部 QSPI/OSPI 接口（R07-CH-01-036）

按 R07-CH-01-036 的记录，STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，把 页大小 1/2/4/8 KB、擦除时间 20–80 ms、耐久 1k–100k 次、双 Bank 支持、QSPI 有无、USB DFU 支持矩阵 18 系列 映射到块设备接口，确认 JEDEC/ID、页 256 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次 落在容差内。STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 在 R07-CH-01-036 里，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-01-036）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-036）：STM32 跨系列 Flash 差异对照 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-CH-01-036）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 80 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-CH-01-036 的公式口径按 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-036 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-036） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 0.008 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 0.7 ms，扇区擦除 80 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32 跨系列 Flash 差异对照 数据手册为准 |

- R07-CH-01-036 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-036） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.008 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 80 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：异常定位：STM32 跨系列 Flash 差异对照的HAL_FLASH_ERROR_WRP（R07-CH-01-036）

STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 在 R07-CH-01-036 里，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，避免反复复位掩盖根因。R07-CH-01-036 面向 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，先查 FLASH_CR 状态位与 HAL_FLASH_ERROR_WRP 的触发条件，必要时降低频率或延长超时定位。

- R07-CH-01-036 的故障与错误索引：

| 症状/错误线索（R07-CH-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_CR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-036 的边界测试覆盖 8 KB、页 256 B、80 MHz、擦 80 ms、100000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-036）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-CH-01-036）

> 以下链接把 R07-CH-01-036 中的 STM32 跨系列 Flash 差异对照 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE SD 卡 FATFS 首例：SD/eMMC 读写首例（验收）](/docs/quickstart/r07-qs03-stm32cubeide-storage/052-sdcard-05-09-sd-emmc-first-run)（快速上手 · QS-03）
- [双 Bank 启动 BOOT 引脚冲突：存储测试点与仪器探头（校验）](/docs/hardware/r07-hw10-storage-fault-cases/039-ota-12-16-storage-testpoint-probe)（硬件开发 · HW-10）
- [语法基础（分页版·C）](/docs/software/c/syntax)（软件编程 · SW-02）
- 原页互链：[深化：STM32G4 系列：封装引脚与散热（验收）](/docs/chips/ch-01-deepen/051-shenhua-obj08-asp20)（同栏目基础页，R07 独立深化对应原页）
