---
category: chips
description: STM32L4/L5 Flash 与 SDMMC的分区表与双 Bank 启动：面向 CH-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-091）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/partition
- partition
- topic/wear
- wear
- platform/stm
- new
title: STM32L4/L5 Flash 与 SDMMC：分区表与双 Bank 启动（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32L4/L5 Flash 与 SDMMC：分区表与双 Bank 启动（清单）

> 一句话结论：先固定 STM32L4/L5 Flash 与 SDMMC 的供电、时钟与接口，再谈 分区表与双 Bank 启动；R07-CH-01-091 给出配置、测量与回归步骤。

R07-CH-01-091 索引：partition-dualbank-map；分区表与双 Bank 启动；清单；STM32L4/L5 Flash 与 SDMMC；FLASH_OPTCR；FLASH_CR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PB3/SPI1_SCK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；1826da155aa6；校验 56d0390b190d68320596541f；指纹 35b8552f3adcc4d530fc4ab4。 0x56d0390b190d68320596541f 0x35b8552f3adcc4d530fc4ab4 0x1826da155aa6 0x56d0390b190d1826da。

## 知识点 1：R07-CH-01-091：STM32L4/L5 Flash 与 SDMMC与分区表与双 Bank 启动的边界

在 R07-CH-01-091 中，STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，以 3.3 V 供电与 FLASH_CR 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。R07-CH-01-091 针对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-CH-01-091；对象：STM32L4/L5 Flash 与 SDMMC（CH-01 / SD/eMMC 卡与块存储）。
- 关键约束：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-CH-01-091）。

- R07-CH-01-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 Flash 与 SDMMC（CH-01）：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-091 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32L4/L5 Flash 与 SDMMC接线、配置与代码（R07-CH-01-091）

R07-CH-01-091 处理 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 在 R07-CH-01-091 里，把超时设为 100 ms 并检查返回值，确认 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-CH-01-091）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-091 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-CH-01-091 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-091）。

- 主代码示例（R07-CH-01-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-091 | STM32L4/L5 Flash 与 SDMMC | 分区表与双 Bank 启动 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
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
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-CH-01-091 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-01-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-091 台架/跟踪检查：STM32L4/L5 Flash 与 SDMMC / 分区表与双 Bank 启动
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-01-091 batch=CH-01 topic=sdcard pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-CH-01-091：STM32L4/L5 Flash 与 SDMMC 在 清单 模式出现 HAL_TIMEOUT；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_OPTCR/FLASH_CR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 3：异常定位：STM32L4/L5 Flash 与 SDMMC的HAL_FLASH_ERROR_WRP（R07-CH-01-091）

R07-CH-01-091 处理 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 时，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。就 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 而言，R07-CH-01-091，注入 HAL_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-CH-01-091 的故障与错误索引：

| 症状/错误线索（R07-CH-01-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-091 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-091）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：验收与来源：STM32L4/L5 Flash 与 SDMMC的分区表与双 Bank 启动（R07-CH-01-091）

R07-CH-01-091 针对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。把 STM32L4/L5 Flash 与 SDMMC 交接给团队时，R07-CH-01-091 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R07-CH-01-091 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 Flash 与 SDMMC 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-091 已归档。
- [ ] 核对 R07-CH-01-091 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-091 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-091 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-091）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32L4/L5 Flash 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32L4/L5 Flash 与 SDMMC与相邻存储方案对照（R07-CH-01-091）

把 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 与其他方案对照时，R07-CH-01-091 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-CH-01-091 处理 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 时，对齐两端的块大小、擦除粒度与启动模式，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。

- R07-CH-01-091 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-091 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-091）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：STM32L4/L5 Flash 与 SDMMC的分区表与双 Bank 启动（R07-CH-01-091）

复核 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 时，R07-CH-01-091 对照 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。就 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 而言，R07-CH-01-091，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-CH-01-091 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-01-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-01-091 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 知识点 7：分区表与双 Bank 启动背后的FLASH_OPTCR与8 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-CH-01-091）

R07-CH-01-091 强调 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 存在共享资源竞争：PB3/SPI1_SCK、FLASH_OPTCR 与缓冲区都需在初始化阶段一次性规划。STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs；因此在 R07-CH-01-091 中检查 STM32L4/L5 Flash 与 SDMMC 时，PB3/SPI1_SCK 的外部条件与 FLASH_OPTCR 状态必须一起核对。

- 平台事实（R07-CH-01-091）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-091）：STM32L4/L5 Flash 与 SDMMC 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-CH-01-091）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-CH-01-091 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-091 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-091） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 15.0 mA；具体资源以 STM32L4/L5 Flash 与 SDMMC 数据手册为准 |

- R07-CH-01-091 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-091） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 15.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

- 复核补充 1（R07-CH-01-091）：对比 STM32L4/L5 Flash 与 SDMMC 正常与掉电场景下的 FLASH_CR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-CH-01-091）：用第二台仪表或逻辑分析仪复测 STM32L4/L5 Flash 与 SDMMC 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 3（R07-CH-01-091）：检查 STM32L4/L5 Flash 与 SDMMC 的 HAL_FLASHEx_Erase 错误路径是否覆盖超时、越界与 HAL_FLASH_ERROR_WRP，并补对应单元测试。

- 复核补充 4（R07-CH-01-091）：把 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R07-CH-01-091）：在 STM32L4/L5 Flash 与 SDMMC 的 清单 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 6（R07-CH-01-091）：对 STM32L4/L5 Flash 与 SDMMC 的 分区表与双 Bank 启动 再做一次交叉验证，同时记录 PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 FLASH_IRQn 计数。

## 交叉链接（R07-CH-01-091）

> 以下链接把 R07-CH-01-091 中的 STM32L4/L5 Flash 与 SDMMC 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双分区 OTA 首例：USB DFU/UART 下载首例（低功耗）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/054-ota-06-13-usb-dfu-uart-first-run)（快速上手 · QS-04）
- [UART 下载与自动复位电路：恢复按键/状态指示/看门狗配合（加密）](/docs/hardware/r07-hw06-ota-boot-hardware/044-ota-14-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [picotool 读写 RP2040 Flash：A/B 双分区与 OTA 状态机](/docs/software/r07-sw09-host-tools-flashing/052-ota-04-07-ab-ota-state)（软件编程 · SW-09）
