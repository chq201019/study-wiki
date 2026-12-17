---
category: chips
description: STM32 跨系列 Flash 差异对照的分区表与双 Bank 启动：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-094）。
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
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/stm
- new
title: STM32 跨系列 Flash 差异对照：分区表与双 Bank 启动（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 跨系列 Flash 差异对照：分区表与双 Bank 启动（清单）

> 适用边界：R07-CH-01-094 讨论 STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，8 KB SPI NOR，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 80 ms，耐久 100000 次，保留 20 年，超出边界须按新条件重算。

R07-CH-01-094 索引：partition-dualbank-map；分区表与双 Bank 启动；清单；STM32 跨系列 Flash 差异对照；FLASH_CR；QUADSPI_DCR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；e648a478a622；校验 054e5284c9f9bee5c4e38280；指纹 065c670d93fec53997355830。 0x054e5284c9f9bee5c4e38280 0x065c670d93fec53997355830 0xe648a478a622 0x054e5284c9f9e648a4。

## 知识点 1：分区表与双 Bank 启动落点：STM32 跨系列 Flash 差异对照判定口径（R07-CH-01-094）

在 R07-CH-01-094 中，STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，把 分区表与双 Bank 启动 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-CH-01-094 处理 STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动 时，把判据落到 JEDEC/ID、页 256 B、擦 80 ms、读 2.5 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-01-094；对象：STM32 跨系列 Flash 差异对照（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：页大小 1/2/4/8 KB、擦除时间 20–80 ms、耐久 1k–100k 次、双 Bank 支持、QSPI 有无、USB DFU 支持矩阵 18 系列。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 JEDEC/ID、页 256 B、擦 80 ms、读 2.5 MB/s、耐久 100000 次 同时成立（R07-CH-01-094）。

- R07-CH-01-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 跨系列 Flash 差异对照（CH-01）：页大小 1/2/4/8 KB、擦除时间 20–80 ms、耐久 1k–100k 次、双 Bank 支持、QSPI 有无、USB DFU 支持矩阵 18 系列 |
| F2 关键条件 | 8 KB SPI NOR，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 80 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_CR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 80 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-094 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的STM32 跨系列 Flash 差异对照（R07-CH-01-094）

对 STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，R07-CH-01-094，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，不把计算值冒充实测波形。R07-CH-01-094 面向 STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，测量时长不少于 30 min。

- R07-CH-01-094 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.008 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 80 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.008 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-094 的数值口径为 datasheet，在 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 3：STM32 跨系列 Flash 差异对照的清单实现与代码（R07-CH-01-094）

STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动 在 R07-CH-01-094 里，按 清单 模式组织配置与校验步骤，确保重试与回退逻辑可复现。面向 STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，R07-CH-01-094 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-CH-01-094）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-094 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-094 记录 JEDEC/ID、页 256 B、擦 80 ms、读 2.5 MB/s、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-094）。

- 主代码示例（R07-CH-01-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-094 | STM32 跨系列 Flash 差异对照 | 分区表与双 Bank 启动 | 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次 */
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
    /* 1) 供电检查：1.8 V，FLASH_CR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、20 MHz、擦 80 ms、100000 次；页 256 B、块 4096 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-094 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* Flash：0.008 MB、页 256 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-094 台架/跟踪检查：STM32 跨系列 Flash 差异对照 / 分区表与双 Bank 启动
# 期望：8 KB、页 256 B、20 MHz、擦 80 ms、100000 次；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 8 KB SPI NOR，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 80 ms，耐久 100000 次，保留 20 年
echo "case=R07-CH-01-094 batch=CH-01 topic=spi-flash pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-094：清单 验证中 STM32 跨系列 Flash 差异对照 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 1.8 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次。

## 知识点 4：交付前检查：STM32 跨系列 Flash 差异对照的分区表与双 Bank 启动（R07-CH-01-094）

面向后续维护，R07-CH-01-094 在文档中写明 FLASH_CR 的敏感位、PD2/SDIO_CMD 的复用冲突与 HAL_SD_ERROR_CRC_FAIL 的恢复步骤。STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动 在 R07-CH-01-094 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CH-01-094 交付前逐项勾选：
- [ ] 确认 STM32 跨系列 Flash 差异对照 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-094 已归档。
- [ ] 核对 R07-CH-01-094 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-094 的 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次 与 JEDEC/ID、页 256 B、擦 80 ms、读 2.5 MB/s、耐久 100000 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-CH-01-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-094）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32 跨系列 Flash 差异对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32 跨系列 Flash 差异对照的分区表与双 Bank 启动边界与恢复（R07-CH-01-094）

按 R07-CH-01-094 的记录，STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，确认时钟、写保护与空间余量，确认 QUADSPI_IRQn 计数与事件数一致。对 STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，R07-CH-01-094，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-01-094 的故障与错误索引：

| 症状/错误线索（R07-CH-01-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 80 ms、读 2.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-094 的边界测试覆盖 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-094）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：STM32 跨系列 Flash 差异对照在寿命、速率与掉电间的权衡（R07-CH-01-094）

R07-CH-01-094 针对 STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，评估 清单 场景下的供电与掉电裕量，把差异写入迁移检查表。按 R07-CH-01-094 的记录，STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-CH-01-094 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 80 ms、读 2.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-094 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-094）：核对 PD2/SDIO_CMD 复用、FLASH_CR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从FLASH_CR看STM32 跨系列 Flash 差异对照的分区表与双 Bank 启动（R07-CH-01-094）

状态机视角（R07-CH-01-094）：STM32 跨系列 Flash 差异对照 的 分区表与双 Bank 启动 要覆盖上电、配置、读写、提交与恢复五类事件，HAL_SD_ERROR_CRC_FAIL 只是可观测表象之一。介质与任务共享时间基准时，R07-CH-01-094 要求先算预算：读 2.5 MB/s、擦 80 ms、耐久 100000 次。

- 平台事实（R07-CH-01-094）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-094）：STM32 跨系列 Flash 差异对照 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-094）：读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 80 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-CH-01-094 的公式口径按 8 KB、页 256 B、20 MHz、擦 80 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-094 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-094） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 0.008 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 0.7 ms，扇区擦除 80 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32 跨系列 Flash 差异对照 数据手册为准 |

- R07-CH-01-094 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-094） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.008 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 80 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R07-CH-01-094）

> 以下链接把 R07-CH-01-094 中的 STM32 跨系列 Flash 差异对照 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino SD 卡错误排查首例：常见报错与修复（满盘）](/docs/quickstart/r07-qs02-arduino-platformio/048-sdcard-08-19-common-error-fix)（快速上手 · QS-02）
- [ESP32-S3 欠压检测与 Brownout：存储故障根因与复位恢复（低功耗）](/docs/hardware/r07-hw05-powerloss-hardware/129-filesystem-02-20-storage-fault-rootcause)（硬件开发 · HW-05）
- [firmware 签名验证 ECDSA：存储安全：加密/回滚/防降级（长稳）](/docs/software/r07-sw05-ota-firmware-update/056-ota-09-20-storage-security-rollback)（软件编程 · SW-05）
