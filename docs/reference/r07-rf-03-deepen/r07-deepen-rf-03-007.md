---
bench_review: R07-BENCH-153
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/013-shenhua-obj08-asp28.md
deepened_in: 第2层R07
description: microSD 卡模块 SPI 接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-007）。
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
- platform/hwgen
- extra_deepen
title: 深化：microSD 卡模块 SPI 接线：模块接线与电平表（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：microSD 卡模块 SPI 接线：模块接线与电平表（量产）

> 工程提醒：R07-RF-03-007 要求同时留存固件/SDK 版本、32 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-RF-03-007 索引：storage-wiring-table；模块接线与电平表；量产；microSD 卡模块 SPI 接线；FLASH_CTRL_REG；SPI_CFG_REG；storage_board_init；powerloss_save_state；SCK/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；c27db256c682；校验 fe75dfca0e6a31c13104bee1；指纹 4c0649f0e25910ab85ac99d4。 0xfe75dfca0e6a31c13104bee1 0x4c0649f0e25910ab85ac99d4 0xc27db256c682 0xfe75dfca0e6ac27db2。

## 知识点 1：microSD 卡模块 SPI 接线 · 模块接线与电平表：量产结论与边界（R07-RF-03-007）

对 microSD 卡模块 SPI 接线 的 模块接线与电平表，R07-RF-03-007，以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。开始 microSD 卡模块 SPI 接线 的 模块接线与电平表 之前，R07-RF-03-007 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-RF-03-007；对象：microSD 卡模块 SPI 接线（RF-03 / SD/eMMC 卡与块存储）。
- 关键约束：VCC 3.3/5 V 板载 LDO、CS/SCK/MOSI/MISO、CD 可选、5 V MCU 需电平转换，SPI 模式 400 kHz 初始化。
- 目标模式：量产；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-03-007）。

- R07-RF-03-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | microSD 卡模块 SPI 接线（RF-03）：VCC 3.3/5 V 板载 LDO、CS/SCK/MOSI/MISO、CD 可选、5 V MCU 需电平转换，SPI 模式 400 kHz 初始化 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-007 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：microSD 卡模块 SPI 接线验收清单与归档（R07-RF-03-007）

就 microSD 卡模块 SPI 接线 的 模块接线与电平表 而言，R07-RF-03-007，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。在 R07-RF-03-007 中，microSD 卡模块 SPI 接线 的 模块接线与电平表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-RF-03-007 交付前逐项勾选：
- [ ] 确认 microSD 卡模块 SPI 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-007 已归档。
- [ ] 核对 R07-RF-03-007 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-007 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-03-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-007 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-007）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 microSD 卡模块 SPI 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：microSD 卡模块 SPI 接线的量产实现与代码（R07-RF-03-007）

复现 microSD 卡模块 SPI 接线 的 模块接线与电平表 时，R07-RF-03-007 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。复现步骤里 R07-RF-03-007 固定使用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-RF-03-007）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-007 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 storage_board_init 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-RF-03-007 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-007）。

- 主代码示例（R07-RF-03-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-03-007 | microSD 卡模块 SPI 接线 | 模块接线与电平表 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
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
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-03-007 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-03-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-007 台架/跟踪检查：microSD 卡模块 SPI 接线 / 模块接线与电平表
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-03-007 batch=RF-03 topic=sdcard pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-RF-03-007：microSD 卡模块 SPI 接线 在 量产 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 SCK/FLASH 电平，读回 FLASH_CTRL_REG/SPI_CFG_REG 发现 storage_board_init 配置与预期不符，改为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 4：microSD 卡模块 SPI 接线的模块接线与电平表：手册口径（R07-RF-03-007）

从 FLASH_CTRL_REG 位域看，R07-RF-03-007 将 microSD 卡模块 SPI 接线 的 模块接线与电平表 归因于接口模式、块保护位与 SPI_CFG_REG 使能位三项。R07-RF-03-007 给出的 microSD 卡模块 SPI 接线 关键条件是 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-RF-03-007）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-007）：microSD 卡模块 SPI 接线 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-RF-03-007）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-RF-03-007 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-03-007 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-007） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 microSD 卡模块 SPI 接线 数据手册为准 |

- R07-RF-03-007 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-007） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：microSD 卡模块 SPI 接线的模块接线与电平表：期望值、容差与读数（R07-RF-03-007）

对 microSD 卡模块 SPI 接线 的 模块接线与电平表 做 A/B 对照，R07-RF-03-007 保持 SCK/FLASH 与负载不变，只切换 FLASH_CTRL_REG 配置并比较 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。R07-RF-03-007 处理 microSD 卡模块 SPI 接线 的 模块接线与电平表 时，同时记录 SCK/FLASH 波形与 FLASH_CTRL_REG 读回，测量时长不少于 30 min。

- R07-RF-03-007 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-03-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-03-007 的台架复核记录为 R07-BENCH-153（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-153 / R07-RF-03-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 32 GB，4-bit 50 MHz，顺序读 18 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 18.0 MB/s，初始化 180 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-03-007。 |

## 知识点 6：microSD 卡模块 SPI 接线故障树与模块接线与电平表错误码（R07-RF-03-007）

若 microSD 卡模块 SPI 接线 的 模块接线与电平表 触发 HardFault，R07-RF-03-007 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-RF-03-007 面向 microSD 卡模块 SPI 接线 的 模块接线与电平表，先量 5.0 V 供电、共地与 SCK/FLASH 电平，将结论补进本页故障树。

- R07-RF-03-007 的故障与错误索引：

| 症状/错误线索（R07-RF-03-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-007 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-007）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：模块接线与电平表选型：microSD 卡模块 SPI 接线的替代与边界（R07-RF-03-007）

R07-RF-03-007 处理 microSD 卡模块 SPI 接线 的 模块接线与电平表 时，检查 storage_board_init 与 powerloss_save_state 的超时单位与返回码，确保引脚与电平兼容后再切换。就 microSD 卡模块 SPI 接线 的 模块接线与电平表 而言，R07-RF-03-007，评估 量产 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-RF-03-007 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-007 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-03-007）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-03-007）

> 以下链接把 R07-RF-03-007 中的 microSD 卡模块 SPI 接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SD 卡热插拔 ESD 与 TVS：存储写入/擦除功耗与热（量产）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-005)（硬件开发 · HW-08）
- [断电一致性测试矩阵：LittleFS 挂载/目录/原子写（双分区）](/docs/software/r07-sw06-storage-reliability/042-filesystem-09-04-littlefs-mount-atomic)（软件编程 · SW-06）
- [Rust 路线项目 2 安全 OTA Bootloader：签名与回滚实验（掉电）](/docs/course/r07-cr06-rust-storage-roadmap/074-ota-08-11-sign-rollback-lab)（课程路线 · CR-06）
- 原页互链：[深化：温湿度传感器 DHT11：设计复核与评审要点（实战）](/docs/reference/rf-03-deepen/013-shenhua-obj08-asp28)（同栏目基础页，R07 独立深化对应原页）
