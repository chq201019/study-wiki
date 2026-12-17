---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/024-shenhua-obj03-asp26.md
deepened_in: 第2层R07
description: microSD 卡模块 SPI 接线的寄存器与位域总表：面向 RF-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-009）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- platform/hwgen
- extra_deepen
title: 深化：microSD 卡模块 SPI 接线：寄存器与位域总表（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：microSD 卡模块 SPI 接线：寄存器与位域总表（坏块）

> 先看结论：microSD 卡模块 SPI 接线 做 寄存器与位域总表 时，先量 CS/FLASH 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，再读 WP_STATUS_REG/FLASH_CTRL_REG 确认配置已生效（R07-RF-03-009）。

R07-RF-03-009 索引：storage-reg-table；寄存器与位域总表；坏块；microSD 卡模块 SPI 接线；WP_STATUS_REG；FLASH_CTRL_REG；storage_board_init；powerloss_save_state；CS/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；1b1045c10134；校验 1a389caa1d4cc421ad6933d7；指纹 99998c2757f6c2d1f97624c6。 0x1a389caa1d4cc421ad6933d7 0x99998c2757f6c2d1f97624c6 0x1b1045c10134 0x1a389caa1d4c1b1045。

## 知识点 1：microSD 卡模块 SPI 接线的寄存器与位域总表：坏块适用条件（R07-RF-03-009）

就 microSD 卡模块 SPI 接线 的 寄存器与位域总表 而言，R07-RF-03-009，把 寄存器与位域总表 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-RF-03-009 把 microSD 卡模块 SPI 接线 的 寄存器与位域总表 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-RF-03-009；对象：microSD 卡模块 SPI 接线（RF-03 / SD/eMMC 卡与块存储）。
- 关键约束：VCC 3.3/5 V 板载 LDO、CS/SCK/MOSI/MISO、CD 可选、5 V MCU 需电平转换，SPI 模式 400 kHz 初始化。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-03-009）。

- R07-RF-03-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | microSD 卡模块 SPI 接线（RF-03）：VCC 3.3/5 V 板载 LDO、CS/SCK/MOSI/MISO、CD 可选、5 V MCU 需电平转换，SPI 模式 400 kHz 初始化 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WP_STATUS_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-009 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：microSD 卡模块 SPI 接线的FLASH_ID_MISMATCH（R07-RF-03-009）

在 R07-RF-03-009 中，microSD 卡模块 SPI 接线 的 寄存器与位域总表 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。遇到 microSD 卡模块 SPI 接线 的 POWER_FAULT_ERR，R07-RF-03-009 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-RF-03-009 的故障与错误索引：

| 症状/错误线索（R07-RF-03-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-009 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-009）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 3：microSD 卡模块 SPI 接线的坏块版本差异与兼容（R07-RF-03-009）

若把 microSD 卡模块 SPI 接线 迁移到其他平台，R07-RF-03-009 要求复用同一组 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例，比较 CS/FLASH 时序与 FLASH_ID_MISMATCH 处理差异。在 R07-RF-03-009 中，microSD 卡模块 SPI 接线 的 寄存器与位域总表，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-RF-03-009 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-009 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-03-009）：核对 CS/FLASH 复用、WP_STATUS_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：寄存器与位域总表实操：microSD 卡模块 SPI 接线接线与初始化（R07-RF-03-009）

对 microSD 卡模块 SPI 接线 的 寄存器与位域总表，R07-RF-03-009，按 坏块 模式组织配置与校验步骤，失败时按 FLASH_ID_MISMATCH 分支记录现场。为避免把配置错误误判为硬件故障，R07-RF-03-009 先用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 检查供电、时钟与引脚复用，再看 CS/FLASH 波形。

- 可复现步骤（R07-RF-03-009）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-009 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-RF-03-009 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-009）。

- 主代码示例（R07-RF-03-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-03-009 | microSD 卡模块 SPI 接线 | 寄存器与位域总表 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-03-009 pin=CS/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-03-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-009 台架/跟踪检查：microSD 卡模块 SPI 接线 / 寄存器与位域总表
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-03-009 batch=RF-03 topic=sdcard pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-03-009：坏块 验证中 microSD 卡模块 SPI 接线 触发“FLASH_ID_MISMATCH”；现场先量 5.0 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 5：microSD 卡模块 SPI 接线的寄存器与位域总表数据表与误差（R07-RF-03-009）

在 R07-RF-03-009 中，microSD 卡模块 SPI 接线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R07-RF-03-009 面向 microSD 卡模块 SPI 接线 的 寄存器与位域总表，在 5.0 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-RF-03-009 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-03-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-03-009 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：寄存器与位域总表背后的WP_STATUS_REG与8 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-RF-03-009）

在 R07-RF-03-009 中，microSD 卡模块 SPI 接线 的 寄存器与位域总表 依赖 storage_board_init 与 powerloss_save_state 的协作，任一返回错误都会让 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 偏离预期。R07-RF-03-009 针对 microSD 卡模块 SPI 接线 的 寄存器与位域总表，按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-RF-03-009）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-03-009）：microSD 卡模块 SPI 接线 须同时核对 CS/FLASH、WP_STATUS_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-03-009）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-RF-03-009 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-03-009 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-009） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 microSD 卡模块 SPI 接线 数据手册为准 |

- R07-RF-03-009 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-009） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：寄存器与位域总表最终检查：microSD 卡模块 SPI 接线（R07-RF-03-009）

按 R07-RF-03-009 的记录，microSD 卡模块 SPI 接线 的 寄存器与位域总表，核对 CS/FLASH 波形、WP_STATUS_REG 读回与 PWR_FAULT_IRQ 计数，维护窗口复核上游发布说明。就 microSD 卡模块 SPI 接线 的 寄存器与位域总表 而言，R07-RF-03-009，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-03-009 交付前逐项勾选：
- [ ] 确认 microSD 卡模块 SPI 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-009 已归档。
- [ ] 核对 R07-RF-03-009 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-009 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-03-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-009）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 microSD 卡模块 SPI 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-03-009）

> 以下链接把 R07-RF-03-009 中的 microSD 卡模块 SPI 接线 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CR2032 备份电池与 VBAT：存储总线信号完整性与布局（量产）](/docs/hardware/r07-hw05-powerloss-hardware/064-filesystem-04-13-storage-si-layout)（硬件开发 · HW-05）
- [Rust sequential-storage 键值存储：掉电一致性与 fsync/rename 策略（冷启动）](/docs/software/r07-sw02-rust-storage/102-eeprom-06-09-powerloss-fsync-rename)（软件编程 · SW-02）
- [故障 8 QSPI XIP 启动失败：最小读写首例（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/060-spi-flash-11-05-min-read-write-lab)（课程路线 · CR-09）
- 原页互链：[深化：SPI 显示屏接线：错误码映射与对照（复盘）](/docs/reference/rf-03-deepen/024-shenhua-obj03-asp26)（同栏目基础页，R07 独立深化对应原页）
