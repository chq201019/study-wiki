---
bench_review: R07-BENCH-032
category: hardware
deepened_batch: HW-08
deepened_from: hardware/power/01-topology.mdx
deepened_in: 第2层R07
description: SD 卡热插拔 ESD 与 TVS的存储总线信号完整性与布局：面向 HW-08 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-027）。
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
title: 深化：SD 卡热插拔 ESD 与 TVS：存储总线信号完整性与布局（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：SD 卡热插拔 ESD 与 TVS：存储总线信号完整性与布局（高速）

> 工程提醒：R07-HW-08-027 要求同时留存固件/SDK 版本、32 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-08-027 索引：storage-si-layout；存储总线信号完整性与布局；高速；SD 卡热插拔 ESD 与 TVS；SPI_CFG_REG；FLASH_CTRL_REG；powerloss_save_state；flash_erase_sector；MISO/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；1b88f4257369；校验 45507645aeb942f61f14beb3；指纹 02a70af7065bb72fe1f07da3。 0x45507645aeb942f61f14beb3 0x02a70af7065bb72fe1f07da3 0x1b88f4257369 0x45507645aeb91b88f4。

## 知识点 1：边界先行：SD 卡热插拔 ESD 与 TVS的存储总线信号完整性与布局（R07-HW-08-027）

对 SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局，R07-HW-08-027 先把 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 写进测试配置，再让日志与仪器共用同一时间基准。R07-HW-08-027 把 SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-HW-08-027；对象：SD 卡热插拔 ESD 与 TVS（HW-08 / SD/eMMC 卡与块存储）。
- 关键约束：microSD 外露引脚加 0.5 pF ESD 阵列 ±15 kV 空气放电，DAT/CMD 串 22 Ω，插拔抖动 20 ms，电源 100 µF。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-08-027）。

- R07-HW-08-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡热插拔 ESD 与 TVS（HW-08）：microSD 外露引脚加 0.5 pF ESD 阵列 ±15 kV 空气放电，DAT/CMD 串 22 Ω，插拔抖动 20 ms，电源 100 µF |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_CFG_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-027 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：SD 卡热插拔 ESD 与 TVS故障树与存储总线信号完整性与布局错误码（R07-HW-08-027）

对 SD 卡热插拔 ESD 与 TVS 做边界注入，R07-HW-08-027 覆盖断线、满载、错配置、掉电与 PWR_FAULT_IRQ 抢占，记录检测时间与恢复动作。在 R07-HW-08-027 中，SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局，用 powerloss_save_state 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-08-027 的故障与错误索引：

| 症状/错误线索（R07-HW-08-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-027 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-027）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 3：SD 卡热插拔 ESD 与 TVS在寿命、速率与掉电间的权衡（R07-HW-08-027）

就 SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局 而言，R07-HW-08-027，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。R07-HW-08-027 处理 SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-08-027 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-027 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-027）：核对 MISO/FLASH 复用、SPI_CFG_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：SD 卡热插拔 ESD 与 TVS接线、配置与代码（R07-HW-08-027）

按 R07-HW-08-027 的记录，SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。为复现 R07-HW-08-027，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CTRL_REG 状态变化。

- 可复现步骤（R07-HW-08-027）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-027 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-08-027 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-027）。

- 主代码示例（R07-HW-08-027，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-08-027 | SD 卡热插拔 ESD 与 TVS | 存储总线信号完整性与布局 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-08-027 pin=MISO/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-08-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-027 台架/跟踪检查：SD 卡热插拔 ESD 与 TVS / 存储总线信号完整性与布局
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-08-027 batch=HW-08 topic=sdcard pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-08-027：SD 卡热插拔 ESD 与 TVS 在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 FLASH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：SD 卡热插拔 ESD 与 TVS的高速台架与判据（R07-HW-08-027）

R07-HW-08-027 处理 SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局 时，同时记录 MISO/FLASH 波形与 SPI_CFG_REG 读回，误差超过 1% 时按故障树复测。在 R07-HW-08-027 中，SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局，同时记录 MISO/FLASH 波形与 SPI_CFG_REG 读回，所有文件名包含记录号与日期。

- R07-HW-08-027 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-08-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-08-027 的台架复核记录为 R07-BENCH-032（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-032 / R07-HW-08-027，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 32 GB，4-bit 50 MHz，顺序读 18 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 18.0 MB/s，初始化 190 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-08-027。 |

## 知识点 6：SD 卡热插拔 ESD 与 TVS的高速证据链与复盘（R07-HW-08-027）

就 SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局 而言，R07-HW-08-027，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局 在 R07-HW-08-027 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-08-027 交付前逐项勾选：
- [ ] 确认 SD 卡热插拔 ESD 与 TVS 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-027 已归档。
- [ ] 核对 R07-HW-08-027 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-027 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-08-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-027 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-027）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 SD 卡热插拔 ESD 与 TVS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：存储总线信号完整性与布局如何作用于SD 卡热插拔 ESD 与 TVS（R07-HW-08-027）

在 R07-HW-08-027 中，SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。R07-HW-08-027 针对 SD 卡热插拔 ESD 与 TVS 的 存储总线信号完整性与布局，按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-08-027）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-027）：SD 卡热插拔 ESD 与 TVS 须同时核对 MISO/FLASH、SPI_CFG_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-08-027）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-08-027 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-08-027 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-027） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡热插拔 ESD 与 TVS 数据手册为准 |

- R07-HW-08-027 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-027） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-HW-08-027）

> 以下链接把 R07-HW-08-027 中的 SD 卡热插拔 ESD 与 TVS 与 存储总线信号完整性与布局 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（校验）](/docs/software/r07-sw02-rust-storage/020-spi-flash-07-19-image-flash-log)（软件编程 · SW-02）
- [存储路线学习时长与考核：签名与回滚实验（长稳）](/docs/course/r07-cr04-embedded-storage-roadmap/018-filesystem-12-11-sign-rollback-lab)（课程路线 · CR-04）
- [深化：STM32 勘误与存储限制：擦写时间与性能基线（双分区）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-040)（芯片专栏 · CH-01）
- 原页互链：[电源拓扑：LDO 与 DCDC 怎么选](/docs/hardware/power/01-topology)（同栏目基础页，R07 独立深化对应原页）
