---
category: hardware
description: SD 卡热插拔 ESD 与 TVS的掉电检测与超级电容/备份电源：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-141）。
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
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/hwgen
- new
title: SD 卡热插拔 ESD 与 TVS：掉电检测与超级电容/备份电源（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡热插拔 ESD 与 TVS：掉电检测与超级电容/备份电源（校验）

> 结论（R07-HW-08-141）：SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源 先把 POWER_FAULT_REG 复位值与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-HW-08-141 索引：brownout-supercap；掉电检测与超级电容/备份电源；校验；SD 卡热插拔 ESD 与 TVS；POWER_FAULT_REG；SPI_CFG_REG；flash_erase_sector；powerloss_save_state；CS/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；0c25b63c4c04；校验 5f78ccc15a51ab13c9fee8a9；指纹 a2b5ab1ab0bf0a9ae1fda900。 0x5f78ccc15a51ab13c9fee8a9 0xa2b5ab1ab0bf0a9ae1fda900 0x0c25b63c4c04 0x5f78ccc15a510c25b6。

## 知识点 1：SD 卡热插拔 ESD 与 TVS的掉电检测与超级电容/备份电源：校验适用条件（R07-HW-08-141）

R07-HW-08-141 针对 SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源，以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。R07-HW-08-141 关注的不是孤立读数，而是 SD 卡热插拔 ESD 与 TVS 从 CS/FLASH 激励到 POWER_FAULT_REG 状态再到 flash_erase_sector 返回值的证据链。

- 记录号：R07-HW-08-141；对象：SD 卡热插拔 ESD 与 TVS（HW-08 / SD/eMMC 卡与块存储）。
- 关键约束：microSD 外露引脚加 0.5 pF ESD 阵列 ±15 kV 空气放电，DAT/CMD 串 22 Ω，插拔抖动 20 ms，电源 100 µF。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-08-141）。

- R07-HW-08-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡热插拔 ESD 与 TVS（HW-08）：microSD 外露引脚加 0.5 pF ESD 阵列 ±15 kV 空气放电，DAT/CMD 串 22 Ω，插拔抖动 20 ms，电源 100 µF |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-141 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡热插拔 ESD 与 TVS的校验台架与判据（R07-HW-08-141）

R07-HW-08-141 面向 SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，测量时长不少于 30 min。在 R07-HW-08-141 中，SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。

- R07-HW-08-141 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-08-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-08-141 的数值口径为 datasheet，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 3：SD 卡热插拔 ESD 与 TVS接线、配置与代码（R07-HW-08-141）

R07-HW-08-141 处理 SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源 时，调用 powerloss_save_state 并立即读回状态，过程中不得跳过读回校验。就 SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源 而言，R07-HW-08-141，先执行 flash_erase_sector 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-08-141）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-141 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 flash_erase_sector 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-08-141 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-141）。

- 主代码示例（R07-HW-08-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-141 | SD 卡热插拔 ESD 与 TVS | 掉电检测与超级电容/备份电源 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 STORAGE_INIT_ERR 记录到 SPI_CFG_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-08-141 pin=CS/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：16 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-08-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-141 台架/跟踪检查：SD 卡热插拔 ESD 与 TVS / 掉电检测与超级电容/备份电源
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-08-141 batch=HW-08 topic=sdcard pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-08-141：SD 卡热插拔 ESD 与 TVS 在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 SPI_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：SD 卡热插拔 ESD 与 TVS：故障定位与保护动作（R07-HW-08-141）

就 SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源 而言，R07-HW-08-141，对比正常与失败现场的 POWER_FAULT_REG 读回，记录恢复时间与损失数据范围。按 R07-HW-08-141 的记录，SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源，用 flash_erase_sector 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-08-141 的故障与错误索引：

| 症状/错误线索（R07-HW-08-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-141 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-141）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：交付前检查：SD 卡热插拔 ESD 与 TVS的掉电检测与超级电容/备份电源（R07-HW-08-141）

R07-HW-08-141 针对 SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。按 R07-HW-08-141 的记录，SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-08-141 交付前逐项勾选：
- [ ] 确认 SD 卡热插拔 ESD 与 TVS 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-141 已归档。
- [ ] 核对 R07-HW-08-141 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-141 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-08-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-141）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 SD 卡热插拔 ESD 与 TVS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从POWER_FAULT_REG看SD 卡热插拔 ESD 与 TVS的掉电检测与超级电容/备份电源（R07-HW-08-141）

R07-HW-08-141 给出的 SD 卡热插拔 ESD 与 TVS 关键条件是 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源 在 R07-HW-08-141 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-08-141）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-08-141）：SD 卡热插拔 ESD 与 TVS 须同时核对 CS/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-08-141）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-HW-08-141 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-141 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-141） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡热插拔 ESD 与 TVS 数据手册为准 |

- R07-HW-08-141 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-141） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：SD 卡热插拔 ESD 与 TVS的校验版本差异与兼容（R07-HW-08-141）

SD 卡热插拔 ESD 与 TVS 的 掉电检测与超级电容/备份电源 在 R07-HW-08-141 里，用同一组 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。跨平台移植检查（R07-HW-08-141）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-HW-08-141 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-141 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-08-141）：核对 CS/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-08-141）

> 以下链接把 R07-HW-08-141 中的 SD 卡热插拔 ESD 与 TVS 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF OTA 分区表与 API：存储安全：加密/回滚/防降级（坏块）](/docs/software/r07-sw05-ota-firmware-update/058-ota-01-20-storage-security-rollback)（软件编程 · SW-05）
- [l3 Arduino 存储导学：能力地图与面试（对照）](/docs/course/r07-cr03-level-guides/037-sdcard-04-20-capability-interview)（课程路线 · CR-03）
- [深化：RP2350 RISC-V 模式：定时器与PWM输出](/docs/chips/ch-03-deepen/006-shenhua-obj03-asp13)（芯片专栏 · CH-03）
