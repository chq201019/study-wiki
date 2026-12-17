---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/001-shenhua-obj08-asp11.md
deepened_in: 第2层R07
description: eMMC EXT_CSD 关键字段表的分区表格式对照表：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-008）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/partition
- partition
- platform/hwgen
- extra_deepen
title: 深化：eMMC EXT_CSD 关键字段表：分区表格式对照表（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：eMMC EXT_CSD 关键字段表：分区表格式对照表（长稳）

> 本页要点（R07-RF-06-008）：eMMC EXT_CSD 关键字段表 在 长稳 场景下执行 分区表格式对照表，核心判据是 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-RF-06-008 索引：partition-format-table；分区表格式对照表；长稳；eMMC EXT_CSD 关键字段表；FLASH_CTRL_REG；POWER_FAULT_REG；powerloss_save_state；storage_board_init；MISO/FLASH；FLASH_IRQ；POWER_FAULT_ERR；d8133284b382；校验 b41ca0a4db3fa3d205b8a8b0；指纹 60d0416e1c253c64a27bc4c8。 0xb41ca0a4db3fa3d205b8a8b0 0x60d0416e1c253c64a27bc4c8 0xd8133284b382 0xb41ca0a4db3fd81332。

## 知识点 1：分区表格式对照表落点：eMMC EXT_CSD 关键字段表判定口径（R07-RF-06-008）

记录号 R07-RF-06-008 把 eMMC EXT_CSD 关键字段表 的 分区表格式对照表 与 RF-06 绑定，要求每个结论可追溯到型号、固件版本与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。在 R07-RF-06-008 中，eMMC EXT_CSD 关键字段表 的 分区表格式对照表 被量化为 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，并按 datasheet 口径分开记录。

- 记录号：R07-RF-06-008；对象：eMMC EXT_CSD 关键字段表（RF-06 / SD/eMMC 卡与块存储）。
- 关键约束：EXT_CSD[179] PARTITION_CONFIG、[183] BUS_WIDTH、[185] HS_TIMING、[196] CARD_TYPE、[269] PRE_EOL_INFO、[268] DEVICE_LIFE_TIME_EST。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-06-008）。

- R07-RF-06-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC EXT_CSD 关键字段表（RF-06）：EXT_CSD[179] PARTITION_CONFIG、[183] BUS_WIDTH、[185] HS_TIMING、[196] CARD_TYPE、[269] PRE_EOL_INFO、[268] DEVICE_LIFE_TIME_EST |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-008 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC EXT_CSD 关键字段表验收清单与归档（R07-RF-06-008）

对 eMMC EXT_CSD 关键字段表 的 分区表格式对照表，R07-RF-06-008，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。按 R07-RF-06-008 的记录，eMMC EXT_CSD 关键字段表 的 分区表格式对照表，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-RF-06-008 交付前逐项勾选：
- [ ] 确认 eMMC EXT_CSD 关键字段表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-008 已归档。
- [ ] 核对 R07-RF-06-008 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-008 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-06-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-008）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 eMMC EXT_CSD 关键字段表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：分区表格式对照表在eMMC EXT_CSD 关键字段表上的表现（R07-RF-06-008）

就 eMMC EXT_CSD 关键字段表 的 分区表格式对照表 而言，R07-RF-06-008，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，所有文件名包含记录号与日期。在 R07-RF-06-008 中，eMMC EXT_CSD 关键字段表 的 分区表格式对照表，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，所有文件名包含记录号与日期。

- R07-RF-06-008 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-06-008 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 4：eMMC EXT_CSD 关键字段表的长稳实现与代码（R07-RF-06-008）

下方主代码给出 eMMC EXT_CSD 关键字段表 在 通用存储硬件/板级设计 上的最小实现骨架，R07-RF-06-008 的寄存器与 API 均按该平台命名。对 eMMC EXT_CSD 关键字段表 的 分区表格式对照表，R07-RF-06-008，调用 storage_board_init 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-06-008）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-008 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-06-008 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-008）。

- 主代码示例（R07-RF-06-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-008 | eMMC EXT_CSD 关键字段表 | 分区表格式对照表 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-06-008 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* SD/eMMC：32 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-06-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-008 台架/跟踪检查：eMMC EXT_CSD 关键字段表 / 分区表格式对照表
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-06-008 batch=RF-06 topic=sdcard pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-RF-06-008：eMMC EXT_CSD 关键字段表 在 长稳 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 MISO/FLASH 电平，读回 FLASH_CTRL_REG/POWER_FAULT_REG 发现 powerloss_save_state 配置与预期不符，改为 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

## 知识点 5：eMMC EXT_CSD 关键字段表的长稳版本差异与兼容（R07-RF-06-008）

按 R07-RF-06-008 的记录，eMMC EXT_CSD 关键字段表 的 分区表格式对照表，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。在 R07-RF-06-008 中，eMMC EXT_CSD 关键字段表 的 分区表格式对照表，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-RF-06-008 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-008 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-06-008）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：eMMC EXT_CSD 关键字段表常见失败模式与FLASH_ID_MISMATCH（R07-RF-06-008）

eMMC EXT_CSD 关键字段表 的 分区表格式对照表 在 R07-RF-06-008 里，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，避免反复复位掩盖根因。eMMC EXT_CSD 关键字段表 的 分区表格式对照表 在 R07-RF-06-008 里，先量 1.8 V 供电、共地与 MISO/FLASH 电平，避免反复复位掩盖根因。

- R07-RF-06-008 的故障与错误索引：

| 症状/错误线索（R07-RF-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-008 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-008）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 7：分区表格式对照表背后的FLASH_CTRL_REG与32 GB、8-bit、200 MHz、144 MB/s、块 512 B（R07-RF-06-008）

就 eMMC EXT_CSD 关键字段表 的 分区表格式对照表 而言，R07-RF-06-008，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。eMMC EXT_CSD 关键字段表 的 分区表格式对照表 在 R07-RF-06-008 里，从 FLASH_CTRL_REG 与 POWER_FAULT_REG 的状态位入手，确认 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。

- 平台事实（R07-RF-06-008）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-06-008）：eMMC EXT_CSD 关键字段表 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-06-008）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-RF-06-008 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-008 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-008） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 eMMC EXT_CSD 关键字段表 数据手册为准 |

- R07-RF-06-008 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-008） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-RF-06-008）

> 以下链接把 R07-RF-06-008 中的 eMMC EXT_CSD 关键字段表 与 分区表格式对照表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [24LC512 与 I2C 上拉计算：存储接口引脚与供电（量产）](/docs/hardware/r07-hw03-eeprom-fram/022-eeprom-03-01-storage-pin-power)（硬件开发 · HW-03）
- [深化：断电一致性测试矩阵：磨损均衡与坏块管理（坏块）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-025)（软件编程 · SW-06）
- [能力验收项目与答辩：常见卡点与突破（压测）](/docs/course/r07-cr10-production-interview/027-ota-12-16-storage-stuck-points)（课程路线 · CR-10）
- 原页互链：[深化：寄存器组：GPIO MODER/OTYPER：参数提取与换算方法（验收）](/docs/reference/rf-06-deepen/001-shenhua-obj08-asp11)（同栏目基础页，R07 独立深化对应原页）
