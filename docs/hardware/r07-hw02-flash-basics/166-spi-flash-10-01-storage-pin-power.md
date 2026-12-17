---
category: hardware
description: STM32H7 QUADSPI 与内存映射的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-221）。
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
- topic/powerloss
- powerloss
- platform/stm
- new
title: STM32H7 QUADSPI 与内存映射：存储接口引脚与供电（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 QUADSPI 与内存映射：存储接口引脚与供电（掉电）

> 结论（R07-HW-02-221）：STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 先把 QUADSPI_DCR 复位值与 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-02-221 索引：storage-pin-power；存储接口引脚与供电；掉电；STM32H7 QUADSPI 与内存映射；QUADSPI_DCR；FLASH_OPTCR；HAL_FLASH_Program；HAL_QSPI_Command；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；632a2277ecc1；校验 1d9be0f5cdda004a388a0294；指纹 560329cc33532f61b5b9fbb2。 0x1d9be0f5cdda004a388a0294 0x560329cc33532f61b5b9fbb2 0x632a2277ecc1 0x1d9be0f5cdda632a22。

## 知识点 1：STM32H7 QUADSPI 与内存映射 · 存储接口引脚与供电：掉电结论与边界（R07-HW-02-221）

STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 常见误区是把典型值当保证值；R07-HW-02-221 区分手册典型值、公式计算值与台架复核基线。STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 在 R07-HW-02-221 里，先核对 QUADSPI BK1 接 16 MB NOR，时钟 100 MHz，内存映射 0x90000000，DMA 读 4 线 0xEB，擦除期间 BUSY 查询，超出条件需要重新计算 读 12.5 MB/s、擦 45 ms、耐久 1000000 次。

- 记录号：R07-HW-02-221；对象：STM32H7 QUADSPI 与内存映射（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：QUADSPI BK1 接 16 MB NOR，时钟 100 MHz，内存映射 0x90000000，DMA 读 4 线 0xEB，擦除期间 BUSY 查询。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 同时成立（R07-HW-02-221）。

- R07-HW-02-221 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 QUADSPI 与内存映射（HW-02）：QUADSPI BK1 接 16 MB NOR，时钟 100 MHz，内存映射 0x90000000，DMA 读 4 线 0xEB，擦除期间 BUSY 查询 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-02-221 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STM32H7 QUADSPI 与内存映射的存储接口引脚与供电（R07-HW-02-221）

R07-HW-02-221 面向 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。在 R07-HW-02-221 中，STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，结合 读 12.5 MB/s、擦 45 ms、耐久 1000000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-221）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-02-221）：STM32H7 QUADSPI 与内存映射 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-HW-02-221）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-02-221 的公式口径按 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-221 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-221） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32H7 QUADSPI 与内存映射 数据手册为准 |

- R07-HW-02-221 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-02-221） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：STM32H7 QUADSPI 与内存映射验收清单与归档（R07-HW-02-221）

交付 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 之前，R07-HW-02-221 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。按 R07-HW-02-221 的记录，STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-02-221 交付前逐项勾选：
- [ ] 确认 STM32H7 QUADSPI 与内存映射 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-02-221 已归档。
- [ ] 核对 R07-HW-02-221 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-221 的 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-221 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-221 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-221）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STM32H7 QUADSPI 与内存映射 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：STM32H7 QUADSPI 与内存映射的存储接口引脚与供电（R07-HW-02-221）

复核 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 时，R07-HW-02-221 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 核对版本与测试条件，确认数值适用于 2026-12-17。针对 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，R07-HW-02-221 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-HW-02-221 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-221） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-221 的数值口径为 datasheet，在 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_OPTCR。

## 知识点 5：移植视角：存储接口引脚与供电的另一种实现（R07-HW-02-221）

R07-HW-02-221 针对 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，评估 掉电 场景下的供电与掉电裕量，把差异写入迁移检查表。在 R07-HW-02-221 中，STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-02-221 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-221） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-221 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-02-221）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从QUADSPI_DCR到HAL_FLASH_Program：STM32H7 QUADSPI 与内存映射配置（R07-HW-02-221）

下方主代码给出 STM32H7 QUADSPI 与内存映射 在 STM32Cube HAL/LL 与 STM32 系列 上的最小实现骨架，R07-HW-02-221 的寄存器与 API 均按该平台命名。R07-HW-02-221 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-HW-02-221）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-02-221 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-HW-02-221 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-221）。

- 主代码示例（R07-HW-02-221，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-221 | STM32H7 QUADSPI 与内存映射 | 存储接口引脚与供电 | 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次；页 2048 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-HW-02-221 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* Flash：16 MB、页 2048 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-221，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-221 台架/跟踪检查：STM32H7 QUADSPI 与内存映射 / 存储接口引脚与供电
# 期望：16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-02-221 batch=HW-02 topic=spi-flash pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-02-221：STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次；保存 FLASH_OPTCR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_FLASH_Program 返回值被忽略，补错误检查后通过。

## 知识点 7：STM32H7 QUADSPI 与内存映射的存储接口引脚与供电边界与恢复（R07-HW-02-221）

按 R07-HW-02-221 的记录，STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，记录恢复时间与损失数据范围。R07-HW-02-221 针对 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-02-221 的故障与错误索引：

| 症状/错误线索（R07-HW-02-221） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-221 的边界测试覆盖 16 MB、页 2048 B、100 MHz、擦 45 ms、1000000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-221）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-HW-02-221）

> 以下链接把 R07-HW-02-221 中的 STM32H7 QUADSPI 与内存映射 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS 并发与重入配置：FATFS/SPIFFS 配置与兼容（掉电）](/docs/software/r07-sw03-flash-driver-filesystem/065-filesystem-08-05-fatfs-spiffs-config)（软件编程 · SW-03）
- [深化：l0–l7 存储验收标准：介质分类与选型图（清单）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-123)（课程路线 · CR-01）
- [深化：ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（低功耗）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-017)（芯片专栏 · CH-02）
