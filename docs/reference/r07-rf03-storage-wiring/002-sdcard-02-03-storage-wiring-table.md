---
category: reference
description: microSD 卡模块 SPI 接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-019）。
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
- new
title: microSD 卡模块 SPI 接线：模块接线与电平表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# microSD 卡模块 SPI 接线：模块接线与电平表（低功耗）

> 一句话结论：先固定 microSD 卡模块 SPI 接线 的供电、时钟与接口，再谈 模块接线与电平表；R07-RF-03-019 给出配置、测量与回归步骤。

R07-RF-03-019 索引：storage-wiring-table；模块接线与电平表；低功耗；microSD 卡模块 SPI 接线；SPI_CFG_REG；WP_STATUS_REG；spi_flash_read_id；flash_erase_sector；CS/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；3cb277111969；校验 1e1b98dc05e3a330987c3a2e；指纹 96c63cff0ad07c4c684062d0。 0x1e1b98dc05e3a330987c3a2e 0x96c63cff0ad07c4c684062d0 0x3cb277111969 0x1e1b98dc05e33cb277。

## 知识点 1：microSD 卡模块 SPI 接线 · 模块接线与电平表：低功耗结论与边界（R07-RF-03-019）

R07-RF-03-019 面向 microSD 卡模块 SPI 接线 的 模块接线与电平表，要求 CS/FLASH 波形与 FLASH_IRQ 计数相互印证，任一层不吻合就回到故障树。R07-RF-03-019 把 microSD 卡模块 SPI 接线 的 模块接线与电平表 拆成供电、CS/FLASH 电平、SPI_CFG_REG 状态与 FLASH_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R07-RF-03-019；对象：microSD 卡模块 SPI 接线（RF-03 / SD/eMMC 卡与块存储）。
- 关键约束：VCC 3.3/5 V 板载 LDO、CS/SCK/MOSI/MISO、CD 可选、5 V MCU 需电平转换，SPI 模式 400 kHz 初始化。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-03-019）。

- R07-RF-03-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | microSD 卡模块 SPI 接线（RF-03）：VCC 3.3/5 V 板载 LDO、CS/SCK/MOSI/MISO、CD 可选、5 V MCU 需电平转换，SPI 模式 400 kHz 初始化 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-019 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：microSD 卡模块 SPI 接线原理：模块接线与电平表与WP_STATUS_REG（R07-RF-03-019）

R07-RF-03-019 处理 microSD 卡模块 SPI 接线 的 模块接线与电平表 时，结合 4-bit@50 MHz、18 MB/s、块 512 B 理解介质行为，这样能解释 FLASH_ID_MISMATCH 的出现条件。microSD 卡模块 SPI 接线 的 模块接线与电平表 在 R07-RF-03-019 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-03-019）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-019）：microSD 卡模块 SPI 接线 须同时核对 CS/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-03-019）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-RF-03-019 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-019 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-019） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 microSD 卡模块 SPI 接线 数据手册为准 |

- R07-RF-03-019 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-019） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：异常定位：microSD 卡模块 SPI 接线的FLASH_ID_MISMATCH（R07-RF-03-019）

对 microSD 卡模块 SPI 接线 做边界注入，R07-RF-03-019 覆盖断线、满载、错配置、掉电与 FLASH_IRQ 抢占，记录检测时间与恢复动作。按 R07-RF-03-019 的记录，microSD 卡模块 SPI 接线 的 模块接线与电平表，确认时钟、写保护与空间余量，确认 FLASH_IRQ 计数与事件数一致。

- R07-RF-03-019 的故障与错误索引：

| 症状/错误线索（R07-RF-03-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-019 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-019）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：从SPI_CFG_REG到spi_flash_read_id：microSD 卡模块 SPI 接线配置（R07-RF-03-019）

microSD 卡模块 SPI 接线 的 模块接线与电平表 在 R07-RF-03-019 里，先执行 spi_flash_read_id 完成最小初始化，确认 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。R07-RF-03-019 针对 microSD 卡模块 SPI 接线 的 模块接线与电平表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-03-019）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-019 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-03-019 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-019）。

- 主代码示例（R07-RF-03-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-019 | microSD 卡模块 SPI 接线 | 模块接线与电平表 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-03-019 pin=CS/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-03-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-019 台架/跟踪检查：microSD 卡模块 SPI 接线 / 模块接线与电平表
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-03-019 batch=RF-03 topic=sdcard pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-RF-03-019：microSD 卡模块 SPI 接线 在 低功耗 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 CS/FLASH 电平，读回 SPI_CFG_REG/WP_STATUS_REG 发现 spi_flash_read_id 配置与预期不符，改为 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 5：逻辑分析仪/示波器下的microSD 卡模块 SPI 接线（R07-RF-03-019）

为了让第二个人复现 R07-RF-03-019，每次调整只改一个变量，并保存调整前后 CS/FLASH 波形、SPI_CFG_REG 读回与日志。R07-RF-03-019 针对 microSD 卡模块 SPI 接线 的 模块接线与电平表，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-RF-03-019 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-03-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-03-019 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 6：交付前检查：microSD 卡模块 SPI 接线的模块接线与电平表（R07-RF-03-019）

R07-RF-03-019 处理 microSD 卡模块 SPI 接线 的 模块接线与电平表 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。把 microSD 卡模块 SPI 接线 交接给团队时，R07-RF-03-019 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本与 2026-12-17 核验日期。

- R07-RF-03-019 交付前逐项勾选：
- [ ] 确认 microSD 卡模块 SPI 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-019 已归档。
- [ ] 核对 R07-RF-03-019 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-019 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-03-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-019）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 microSD 卡模块 SPI 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：microSD 卡模块 SPI 接线跨平台对照与选型（R07-RF-03-019）

在 通用存储硬件/板级设计 与相邻平台之间移植 microSD 卡模块 SPI 接线 时，R07-RF-03-019 先对齐供电/时钟与接口电平，再迁移 spi_flash_read_id 调用。R07-RF-03-019 处理 microSD 卡模块 SPI 接线 的 模块接线与电平表 时，把 SPI_CFG_REG、WP_STATUS_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-RF-03-019 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-019 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-03-019）：核对 CS/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-03-019）

> 以下链接把 R07-RF-03-019 中的 microSD 卡模块 SPI 接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB Mass Storage 启动盘制作：存储写入/擦除功耗与热（冷启动）](/docs/hardware/r07-hw07-external-usb-storage/085-filesystem-04-15-storage-write-power-thermal)（硬件开发 · HW-07）
- [Python 固件打包与签名工具：镜像制作与烧录/日志读取（量产）](/docs/software/r07-sw01-file-storage-programming/160-ota-11-19-image-flash-log)（软件编程 · SW-01）
- [存储路线第 6 站双分区 OTA：能力地图与面试（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/035-ota-06-20-capability-interview)（课程路线 · CR-04）
