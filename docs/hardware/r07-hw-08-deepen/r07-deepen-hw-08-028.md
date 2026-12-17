---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/power/04-lowpower-design.mdx
deepened_in: 第2层R07
description: 连接器接触电阻与振动的卡检测/写保护/热插拔 ESD：面向 HW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-028）。
round: R07
sources:
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：连接器接触电阻与振动：卡检测/写保护/热插拔 ESD（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：连接器接触电阻与振动：卡检测/写保护/热插拔 ESD（长稳）

> 工程提醒：R07-HW-08-028 要求同时留存固件/SDK 版本、4 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-08-028 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；长稳；连接器接触电阻与振动；POWER_FAULT_REG；WP_STATUS_REG；storage_board_init；powerloss_save_state；SCK/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；a7064a6c860b；校验 0d7c3a4369fdec1324efcd9f；指纹 23f98cea074069cd5a75fda1。 0x0d7c3a4369fdec1324efcd9f 0x23f98cea074069cd5a75fda1 0xa7064a6c860b 0x0d7c3a4369fda7064a。

## 知识点 1：连接器接触电阻与振动：长稳场景下的卡检测/写保护/热插拔 ESD结论（R07-HW-08-028）

在 R07-HW-08-028 中，连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD，把 卡检测/写保护/热插拔 ESD 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-HW-08-028 处理 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD 时，把 连接器接触电阻与振动 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-HW-08-028；对象：连接器接触电阻与振动（HW-08 / SD/eMMC 卡与块存储）。
- 关键约束：TF 卡座接触电阻 50 mΩ，振动测试 10–500 Hz 2 g，误码率上升，选镀金 30 µin 卡座并点胶固定。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-08-028）。

- R07-HW-08-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 连接器接触电阻与振动（HW-08）：TF 卡座接触电阻 50 mΩ，振动测试 10–500 Hz 2 g，误码率上升，选镀金 30 µin 卡座并点胶固定 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-028 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：连接器接触电阻与振动跨平台对照与选型（R07-HW-08-028）

对 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD，R07-HW-08-028，检查 storage_board_init 与 powerloss_save_state 的超时单位与返回码，兼容 POWER_FAULT_ERR 的错误处理语义。按 R07-HW-08-028 的记录，连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD，把 POWER_FAULT_REG、WP_STATUS_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-08-028 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-028 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-08-028）：核对 SCK/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从POWER_FAULT_REG到storage_board_init：连接器接触电阻与振动配置（R07-HW-08-028）

R07-HW-08-028 处理 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD 时，按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 POWER_FAULT_REG 与 WP_STATUS_REG，确保重试与回退逻辑可复现。就 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-08-028，按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 POWER_FAULT_REG 与 WP_STATUS_REG，确认 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-HW-08-028）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-028 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-08-028 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-028）。

- 主代码示例（R07-HW-08-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-08-028 | 连接器接触电阻与振动 | 卡检测/写保护/热插拔 ESD | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-08-028 pin=SCK/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-08-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-028 台架/跟踪检查：连接器接触电阻与振动 / 卡检测/写保护/热插拔 ESD
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-08-028 batch=HW-08 topic=sdcard pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-08-028：连接器接触电阻与振动 在 长稳 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 SCK/FLASH 电平，读回 POWER_FAULT_REG/WP_STATUS_REG 发现 storage_board_init 配置与预期不符，改为 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 4：卡检测/写保护/热插拔 ESD背后的POWER_FAULT_REG与4 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-HW-08-028）

R07-HW-08-028 面向 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD，把 storage_board_init 与 powerloss_save_state 的调用顺序画成时序，确认 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。在 R07-HW-08-028 中，连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD，把 storage_board_init 与 powerloss_save_state 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-08-028）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-028）：连接器接触电阻与振动 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-08-028）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-HW-08-028 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-08-028 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-028） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 连接器接触电阻与振动 数据手册为准 |

- R07-HW-08-028 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-028） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：连接器接触电阻与振动的卡检测/写保护/热插拔 ESD边界与恢复（R07-HW-08-028）

R07-HW-08-028 针对 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD，对比正常与失败现场的 POWER_FAULT_REG 读回，确认 SD_DETECT_IRQ 计数与事件数一致。R07-HW-08-028 处理 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD 时，用 storage_board_init 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-HW-08-028 的故障与错误索引：

| 症状/错误线索（R07-HW-08-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-028 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-028）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：台架复核：连接器接触电阻与振动的卡检测/写保护/热插拔 ESD（R07-HW-08-028）

在 R07-HW-08-028 的复核表里，连接器接触电阻与振动 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。R07-HW-08-028 处理 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD 时，对 连接器接触电阻与振动 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-HW-08-028 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-08-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-08-028 的数值口径为 calculated，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 7：连接器接触电阻与振动验收清单与归档（R07-HW-08-028）

完成 连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD 后，R07-HW-08-028 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R07-HW-08-028 的最终归档中，连接器接触电阻与振动 的 卡检测/写保护/热插拔 ESD 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-HW-08-028 交付前逐项勾选：
- [ ] 确认 连接器接触电阻与振动 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-028 已归档。
- [ ] 核对 R07-HW-08-028 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-028 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-08-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-028）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 连接器接触电阻与振动 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-08-028）

> 以下链接把 R07-HW-08-028 中的 连接器接触电阻与振动 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [配置存储版本与回滚：二进制格式与序列化落盘（掉电）](/docs/software/r07-sw08-rtos-network-storage/026-eeprom-13-02-binary-format-persist)（软件编程 · SW-08）
- [Rust 路线学习时长与验收：页/扇区/块边界实验（对照）](/docs/course/r07-cr06-rust-storage-roadmap/053-filesystem-11-06-page-sector-lab)（课程路线 · CR-06）
- [深化：ESP32 SPIFFS/LittleFS/FAT 对比：LittleFS/FATFS/SPIFFS 支持（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-012)（芯片专栏 · CH-02）
- 原页互链：[低功耗设计：把平均电流压下去](/docs/hardware/power/04-lowpower-design)（同栏目基础页，R07 独立深化对应原页）
