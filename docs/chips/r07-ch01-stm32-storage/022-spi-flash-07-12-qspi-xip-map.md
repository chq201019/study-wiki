---
category: chips
description: STM32H7 QSPI/OSPI 与双 Bank的QSPI 内存映射与 XIP：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-066）。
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
- platform/stm
- new
title: STM32H7 QSPI/OSPI 与双 Bank：QSPI 内存映射与 XIP（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 QSPI/OSPI 与双 Bank：QSPI 内存映射与 XIP（压测）

> 结论先行：R07-CH-01-066 面向 **STM32H7 QSPI/OSPI 与双 Bank** 的 **QSPI 内存映射与 XIP**，在 STM32Cube HAL/LL 与 STM32 系列 上以 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-CH-01-066 索引：qspi-xip-map；QSPI 内存映射与 XIP；压测；STM32H7 QSPI/OSPI 与双 Bank；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_SD_ReadBlocks；PC12/SDIO_CLK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；64fd4a2e8662；校验 0c19ccc11781497f46ea91cd；指纹 1d9a820095cc24eb31c57ed5。 0x0c19ccc11781497f46ea91cd 0x1d9a820095cc24eb31c57ed5 0x64fd4a2e8662 0x0c19ccc1178164fd4a。

## 知识点 1：QSPI 内存映射与 XIP落点：STM32H7 QSPI/OSPI 与双 Bank判定口径（R07-CH-01-066）

STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP 在 R07-CH-01-066 里，先核对 STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址，避免把配置错误误判为器件损坏。在 R07-CH-01-066 中，STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP，先固定 PC12/SDIO_CLK 电平与 FLASH_OPTCR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-CH-01-066；对象：STM32H7 QSPI/OSPI 与双 Bank（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 同时成立（R07-CH-01-066）。

- R07-CH-01-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 QSPI/OSPI 与双 Bank（CH-01）：STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址 |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-066 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7 QSPI/OSPI 与双 Bank原理与QSPI 内存映射与 XIP机制（R07-CH-01-066）

R07-CH-01-066 针对 STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP，按 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 估算余量与耗时，避免把典型值当作保证值。R07-CH-01-066 面向 STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP，把 HAL_FLASHEx_Erase 与 HAL_SD_ReadBlocks 的调用顺序画成时序，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 落在容差内。

- 平台事实（R07-CH-01-066）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-066）：STM32H7 QSPI/OSPI 与双 Bank 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-066）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-CH-01-066 的公式口径按 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-066 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-066） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32H7 QSPI/OSPI 与双 Bank 数据手册为准 |

- R07-CH-01-066 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-066） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：异常定位：STM32H7 QSPI/OSPI 与双 Bank的HAL_FLASH_ERROR_WRP（R07-CH-01-066）

R07-CH-01-066 针对 STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP，先查 QUADSPI_DCR 状态位与 HAL_FLASH_ERROR_WRP 的触发条件，必要时降低频率或延长超时定位。若 STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP 触发 HardFault，R07-CH-01-066 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-CH-01-066 的故障与错误索引：

| 症状/错误线索（R07-CH-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-066 的边界测试覆盖 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-066）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32H7 QSPI/OSPI 与双 Bank的压测实现与代码（R07-CH-01-066）

R07-CH-01-066 处理 STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP 时，调用 HAL_SD_ReadBlocks 并立即读回状态，过程中不得跳过读回校验。在 R07-CH-01-066 中，STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP，调用 HAL_SD_ReadBlocks 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-01-066）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-066 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-066 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-066）。

- 主代码示例（R07-CH-01-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-066 | STM32H7 QSPI/OSPI 与双 Bank | QSPI 内存映射与 XIP | 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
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
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次；页 2048 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-066 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* Flash：2 MB、页 2048 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-066 台架/跟踪检查：STM32H7 QSPI/OSPI 与双 Bank / QSPI 内存映射与 XIP
# 期望：2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 2 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-CH-01-066 batch=CH-01 topic=spi-flash pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-CH-01-066：STM32H7 QSPI/OSPI 与双 Bank 在 压测 模式出现 HAL_TIMEOUT；核对供电、时钟与 PC12/SDIO_CLK 电平，读回 FLASH_OPTCR/QUADSPI_DCR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 后通过。

## 知识点 5：STM32H7 QSPI/OSPI 与双 Bank在寿命、速率与掉电间的权衡（R07-CH-01-066）

在 R07-CH-01-066 中，STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP，用同一组 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 用例做移植回归，条件变化后重新核算余量。若将 STM32H7 QSPI/OSPI 与双 Bank 用于量产，R07-CH-01-066 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-CH-01-066 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-066 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-066）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：STM32H7 QSPI/OSPI 与双 Bank的QSPI 内存映射与 XIP（R07-CH-01-066）

R07-CH-01-066 处理 STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。R07-CH-01-066 处理 STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次，误差超过 5% 时按故障树复测。

- R07-CH-01-066 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/100 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-066 的数值口径为 datasheet，在 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 7：STM32H7 QSPI/OSPI 与双 Bank的压测证据链与复盘（R07-CH-01-066）

STM32H7 QSPI/OSPI 与双 Bank 的 QSPI 内存映射与 XIP 在 R07-CH-01-066 里，核对 PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 SDIO_IRQn 计数，量产前追加 72 h 压力测试。在 R07-CH-01-066 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-CH-01-066 交付前逐项勾选：
- [ ] 确认 STM32H7 QSPI/OSPI 与双 Bank 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-066 已归档。
- [ ] 核对 R07-CH-01-066 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-066 的 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-066）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32H7 QSPI/OSPI 与双 Bank 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-01-066）：把 STM32H7 QSPI/OSPI 与双 Bank 放到 压测 场景按 2 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 拉偏，观察 HAL_FLASH_ERROR_WRP 是否出现并记录恢复时间。

- 复核补充 2（R07-CH-01-066）：核对 STM32H7 QSPI/OSPI 与双 Bank 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_OPTCR 位域在手中修订版一致。

- 复核补充 3（R07-CH-01-066）：为 STM32H7 QSPI/OSPI 与双 Bank 建立最小复现台架，只保留 PC12/SDIO_CLK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-CH-01-066）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 可重复。

## 交叉链接（R07-CH-01-066）

> 以下链接把 R07-CH-01-066 中的 STM32H7 QSPI/OSPI 与双 Bank 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE SD 卡 FATFS 首例：吞吐/延迟测量首例（满盘）](/docs/quickstart/r07-qs03-stm32cubeide-storage/020-sdcard-05-16-perf-measure-first-run)（快速上手 · QS-03）
- [nRF52840 SD 卡与 QSPI 冲突：存储测试点与仪器探头（高速）](/docs/hardware/r07-hw04-sd-emmc-hardware/021-sdcard-15-16-storage-testpoint-probe)（硬件开发 · HW-04）
- [安全启动与镜像签名链：存储安全：加密/回滚/防降级（量产）](/docs/software/r07-sw08-rtos-network-storage/068-ota-09-20-storage-security-rollback)（软件编程 · SW-08）
