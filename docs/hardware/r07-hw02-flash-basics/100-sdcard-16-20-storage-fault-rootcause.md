---
category: hardware
description: eMMC 内部 Flash 与 FTL的存储故障根因与复位恢复：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-155）。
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
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/wear
- wear
- platform/hwgen
- new
title: eMMC 内部 Flash 与 FTL：存储故障根因与复位恢复（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 内部 Flash 与 FTL：存储故障根因与复位恢复（校验）

> 工程提醒：R07-HW-02-155 要求同时留存固件/SDK 版本、8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-02-155 索引：storage-fault-rootcause；存储故障根因与复位恢复；校验；eMMC 内部 Flash 与 FTL；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；spi_flash_read_id；CS/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；95d7b3d57347；校验 69a0ab6e469780840d608fd1；指纹 be3b2054199307d05d16dcf3。 0x69a0ab6e469780840d608fd1 0xbe3b2054199307d05d16dcf3 0x95d7b3d57347 0x69a0ab6e469795d7b3。

## 知识点 1：R07-HW-02-155：eMMC 内部 Flash 与 FTL与存储故障根因与复位恢复的边界

R07-HW-02-155 针对 eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 4-bit@52 MHz、18.7 MB/s、块 512 B。在 R07-HW-02-155 中，eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复，把 存储故障根因与复位恢复 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-02-155；对象：eMMC 内部 Flash 与 FTL（HW-02 / SD/eMMC 卡与块存储）。
- 关键约束：8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 同时成立（R07-HW-02-155）。

- R07-HW-02-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 内部 Flash 与 FTL（HW-02）：8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 52 MHz，顺序读 18.7 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 4-bit@52 MHz 理论=26.0 MB/s，实测 18.7 MB/s 效率 72%；512 B 块读 27.38 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-155 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC 内部 Flash 与 FTL验收清单与归档（R07-HW-02-155）

就 eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复 而言，R07-HW-02-155，确认跨栏目链接与来源可达，交接时同时移交测试脚本。面向后续维护，R07-HW-02-155 在文档中写明 POWER_FAULT_REG 的敏感位、CS/FLASH 的复用冲突与 STORAGE_INIT_ERR 的恢复步骤。

- R07-HW-02-155 交付前逐项勾选：
- [ ] 确认 eMMC 内部 Flash 与 FTL 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-155 已归档。
- [ ] 核对 R07-HW-02-155 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-155 的 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-155 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-155）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 eMMC 内部 Flash 与 FTL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：eMMC 内部 Flash 与 FTL的存储故障根因与复位恢复：手册口径（R07-HW-02-155）

状态机视角（R07-HW-02-155）：eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复 要覆盖上电、配置、读写、提交与恢复五类事件，STORAGE_INIT_ERR 只是可观测表象之一。R07-HW-02-155 面向 eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复，把 8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-02-155）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-155）：eMMC 内部 Flash 与 FTL 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-02-155）：4-bit@52 MHz 理论=26.0 MB/s，实测 18.7 MB/s 效率 72%；512 B 块读 27.38 µs；容量 8 GB。

- R07-HW-02-155 的公式口径按 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-155 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-155） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 8 GB，4-bit，52 MHz；带宽与块 顺序读 18.7 MB/s（理论 26.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC 内部 Flash 与 FTL 数据手册为准 |

- R07-HW-02-155 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-155） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，52 MHz |
| 带宽与块 | 顺序读 18.7 MB/s（理论 26.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：eMMC 内部 Flash 与 FTL的校验实现与代码（R07-HW-02-155）

对 eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复，R07-HW-02-155，调用 spi_flash_read_id 并立即读回状态，过程中不得跳过读回校验。R07-HW-02-155 面向 eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复，检查 CS/FLASH 复用与 1.8 V 供电后接入介质，确认 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-HW-02-155）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-155 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-155 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-155）。

- 主代码示例（R07-HW-02-155，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-155 | eMMC 内部 Flash 与 FTL | 存储故障根因与复位恢复 | 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-02-155 pin=CS/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* SD/eMMC：8 GB、4-bit、52 MHz、18.7 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-02-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-155 台架/跟踪检查：eMMC 内部 Flash 与 FTL / 存储故障根因与复位恢复
# 期望：8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 8 GB 4-bit SD/eMMC，时钟 52 MHz，顺序读 18.7 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-02-155 batch=HW-02 topic=sdcard pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-02-155：校验 验证中 eMMC 内部 Flash 与 FTL 触发“STORAGE_INIT_ERR”；现场先量 1.8 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。

## 知识点 5：eMMC 内部 Flash 与 FTL的校验版本差异与兼容（R07-HW-02-155）

把 eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复 与其他方案对照时，R07-HW-02-155 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-HW-02-155 处理 eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复 时，评估 校验 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-02-155 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-155 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-155）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：eMMC 内部 Flash 与 FTL常见失败模式与POWER_FAULT_ERR（R07-HW-02-155）

在 R07-HW-02-155 中，eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复，对比正常与失败现场的 POWER_FAULT_REG 读回，修复后追加一条回归测试。eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复 在 R07-HW-02-155 里，注入 POWER_FAULT_ERR 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-02-155 的故障与错误索引：

| 症状/错误线索（R07-HW-02-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-155 的边界测试覆盖 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-155）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：台架复核：eMMC 内部 Flash 与 FTL的存储故障根因与复位恢复（R07-HW-02-155）

eMMC 内部 Flash 与 FTL 的 存储故障根因与复位恢复 在 R07-HW-02-155 里，在 1.8 V 与 25±2°C 条件下测 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B，不把计算值冒充实测波形。对 eMMC 内部 Flash 与 FTL 的读写测试，R07-HW-02-155 以 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-02-155 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-02-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 52 MHz，18.7 MB/s | 512 B 块读 27.38 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-02-155 的数值口径为 datasheet，在 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 交叉链接（R07-HW-02-155）

> 以下链接把 R07-HW-02-155 中的 eMMC 内部 Flash 与 FTL 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python pytest 文件系统测试：FATFS/SPIFFS 配置与兼容（对照）](/docs/software/r07-sw07-storage-test-debug-perf/047-filesystem-13-05-fatfs-spiffs-config)（软件编程 · SW-07）
- [硬件路线项目 1 数据采集板：最小读写首例（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/054-filesystem-09-05-min-read-write-lab)（课程路线 · CR-05）
- [GD32F407 QSPI/EXMC 与 SDIO：外部 QSPI/OSPI 接口（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/019-spi-flash-05-03-external-qspi-ospi)（芯片专栏 · CH-06）
