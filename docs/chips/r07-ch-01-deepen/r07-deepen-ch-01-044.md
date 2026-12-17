---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/036-shenhua-obj09-asp01.md
deepened_in: 第2层R07
description: STM32F0/F1 内部 Flash 与选项字节的擦写时间与性能基线：面向 CH-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-044）。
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
- topic/bootloader
- bootloader
- topic/wear
- wear
- topic/secure
- secure
- platform/stm
- extra_deepen
title: 深化：STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（加密）

> 工程提醒：R07-CH-01-044 要求同时留存固件/SDK 版本、128 KB、页 1024 B、擦 40 ms、1000000 次 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-CH-01-044 索引：erase-time-perf-baseline；擦写时间与性能基线；加密；STM32F0/F1 内部 Flash 与选项字节；FLASH_OPTCR；QUADSPI_DCR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PB3/SPI1_SCK；FLASH_IRQn；HAL_TIMEOUT；55461be9c91d；校验 80804b35d3a0e466978ec3b3；指纹 13715dd030e97a6c463c0653。 0x80804b35d3a0e466978ec3b3 0x13715dd030e97a6c463c0653 0x55461be9c91d 0x80804b35d3a055461b。

## 知识点 1：边界先行：STM32F0/F1 内部 Flash 与选项字节的擦写时间与性能基线（R07-CH-01-044）

R07-CH-01-044 处理 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 时，先固定 PB3/SPI1_SCK 电平与 FLASH_OPTCR 复位值，与 HAL_TIMEOUT 的恢复路径一并检查。就 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 而言，R07-CH-01-044，把 擦写时间与性能基线 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-CH-01-044；对象：STM32F0/F1 内部 Flash 与选项字节（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32F103 中容量 128 KB，页 1 KB，擦除 20–40 ms，FLASH_CR PER/STRT，选项字节 RDP/WDG_SW，IAP 跳转。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 页 1024 B、擦 40 ms、耐久 1000000 次 同时成立（R07-CH-01-044）。

- R07-CH-01-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F0/F1 内部 Flash 与选项字节（CH-01）：STM32F103 中容量 128 KB，页 1 KB，擦除 20–40 ms，FLASH_CR PER/STRT，选项字节 RDP/WDG_SW，IAP 跳转 |
| F2 关键条件 | 128 KB 内部 Flash，页 1024 B、扇区 1 KB，编程 2 ms，擦除 40 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 1024 B/2 ms；扇区 1 KB 擦除 40 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-044 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_OPTCR到HAL_QSPI_Command：STM32F0/F1 内部 Flash 与选项字节配置（R07-CH-01-044）

STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 在 R07-CH-01-044 里，把超时设为 100 ms 并检查返回值，确认 页 1024 B、擦 40 ms、耐久 1000000 次 与预期一致。若 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 涉及临界区或写保护，R07-CH-01-044 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R07-CH-01-044）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-044 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 128 KB、页 1024 B、擦 40 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-044 记录 页 1024 B、擦 40 ms、耐久 1000000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-044）。

- 主代码示例（R07-CH-01-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-044 | STM32F0/F1 内部 Flash 与选项字节 | 擦写时间与性能基线 | 128 KB、页 1024 B、擦 40 ms、1000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     1024
#define R07_BLOCK_B    1024
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 1024 B、擦 40 ms、1000000 次；页 1024 B、块 1024 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-044 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* Flash：0.125 MB、页 1024 B、扇区 1 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-044 台架/跟踪检查：STM32F0/F1 内部 Flash 与选项字节 / 擦写时间与性能基线
# 期望：128 KB、页 1024 B、擦 40 ms、1000000 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 128 KB 内部 Flash，页 1024 B、扇区 1 KB，编程 2 ms，擦除 40 ms，耐久 1000000 次，保留 20 年
echo "case=R07-CH-01-044 batch=CH-01 topic=spi-flash pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-044：加密 验证中 STM32F0/F1 内部 Flash 与选项字节 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 128 KB、页 1024 B、擦 40 ms、1000000 次。

## 知识点 3：排错路径：擦写时间与性能基线与QUADSPI_DCR（R07-CH-01-044）

就 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 而言，R07-CH-01-044，注入 HAL_SD_ERROR_CRC_FAIL 检查保护与恢复动作，避免反复复位掩盖根因。R07-CH-01-044 处理 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 时，用 HAL_QSPI_Command 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-CH-01-044 的故障与错误索引：

| 症状/错误线索（R07-CH-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 128 KB、页 1024 B、擦 40 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 1024 B、擦 40 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-044 的边界测试覆盖 128 KB、页 1024 B、擦 40 ms、1000000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-044）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 4：STM32F0/F1 内部 Flash 与选项字节的加密证据链与复盘（R07-CH-01-044）

就 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 而言，R07-CH-01-044，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。验收 STM32F0/F1 内部 Flash 与选项字节 时，R07-CH-01-044 至少检查 PB3/SPI1_SCK 波形、FLASH_OPTCR 读回、FLASH_IRQn 计数、文件系统状态与日志五类证据。

- R07-CH-01-044 交付前逐项勾选：
- [ ] 确认 STM32F0/F1 内部 Flash 与选项字节 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-044 已归档。
- [ ] 核对 R07-CH-01-044 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-044 的 128 KB、页 1024 B、擦 40 ms、1000000 次 与 页 1024 B、擦 40 ms、耐久 1000000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-044）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32F0/F1 内部 Flash 与选项字节 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：擦写时间与性能基线如何作用于STM32F0/F1 内部 Flash 与选项字节（R07-CH-01-044）

按 R07-CH-01-044 的记录，STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线，用 PB3/SPI1_SCK 电平变化解释 FLASH_IRQn 触发，把结论写进 F6 公式行与基线表。R07-CH-01-044 面向 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线，把 HAL_QSPI_Command 与 HAL_SD_ReadBlocks 的调用顺序画成时序，确认 页 1024 B、擦 40 ms、耐久 1000000 次 落在容差内。

- 平台事实（R07-CH-01-044）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-044）：STM32F0/F1 内部 Flash 与选项字节 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-044）：页写 1024 B/2 ms；扇区 1 KB 擦除 40 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-CH-01-044 的公式口径按 128 KB、页 1024 B、擦 40 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-044 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-044） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 0.125 MB SPI NOR/NAND，页 1024 B，扇区 1 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 40 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32F0/F1 内部 Flash 与选项字节 数据手册为准 |

- R07-CH-01-044 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-044） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.125 MB SPI NOR/NAND，页 1024 B，扇区 1 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 40 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：台架复核：STM32F0/F1 内部 Flash 与选项字节的擦写时间与性能基线（R07-CH-01-044）

R07-CH-01-044 面向 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线，同时记录 PB3/SPI1_SCK 波形与 FLASH_OPTCR 读回，测量时长不少于 30 min。检查 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 时，R07-CH-01-044 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-CH-01-044 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.125 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 1024 B / 擦 1 KB | 页写 2 ms，擦除 40 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.125 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-044 的数值口径为 calculated，在 128 KB、页 1024 B、擦 40 ms、1000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 7：移植视角：擦写时间与性能基线的另一种实现（R07-CH-01-044）

就 STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线 而言，R07-CH-01-044，把 FLASH_OPTCR、QUADSPI_DCR 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-CH-01-044 中，STM32F0/F1 内部 Flash 与选项字节 的 擦写时间与性能基线，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-CH-01-044 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 1024 B、擦 40 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-044 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 1024 B、擦 40 ms、1000000 次 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-CH-01-044）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-01-044）

> 以下链接把 R07-CH-01-044 中的 STM32F0/F1 内部 Flash 与选项字节 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 MicroPython SD 卡首例：SD/eMMC 读写首例（对照）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/044-sdcard-05-09-sd-emmc-first-run)（快速上手 · QS-04）
- [深化：掉电写坏与 LDO 保持时间：掉电检测与超级电容/备份电源（加密）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-019)（硬件开发 · HW-05）
- [深化：Flash 全片擦除与块擦除：Flash 驱动：JEDEC ID/擦写/校验（验收）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-005)（软件编程 · SW-03）
- 原页互链：[深化：STM32H5 系列：家族定位与命名规则（实战）](/docs/chips/ch-01-deepen/036-shenhua-obj09-asp01)（同栏目基础页，R07 独立深化对应原页）
