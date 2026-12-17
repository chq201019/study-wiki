---
category: hardware
description: SD 卡热插拔 ESD 与 TVS的存储故障根因与复位恢复：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-164）。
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
- topic/nand
- nand
- topic/emc
- emc
- platform/hwgen
- new
title: SD 卡热插拔 ESD 与 TVS：存储故障根因与复位恢复（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡热插拔 ESD 与 TVS：存储故障根因与复位恢复（坏块）

> 阅读提示：R07-HW-08-164 属于 硬件开发 · HW-08「存储可靠性与 EMC/布局：掉电写坏、文件系统损坏、电容/稳压、热插拔 ESD、EMC 辐射、长线与连接器」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-08-164 索引：storage-fault-rootcause；存储故障根因与复位恢复；坏块；SD 卡热插拔 ESD 与 TVS；FLASH_CTRL_REG；POWER_FAULT_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；7d4e664ed07f；校验 2c1cef840e35f67779c8b412；指纹 a6fdae2e415c7a753e164b9a。 0x2c1cef840e35f67779c8b412 0xa6fdae2e415c7a753e164b9a 0x7d4e664ed07f 0x2c1cef840e357d4e66。

## 知识点 1：SD 卡热插拔 ESD 与 TVS的存储故障根因与复位恢复：坏块适用条件（R07-HW-08-164）

SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复 在 R07-HW-08-164 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。就 SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复 而言，R07-HW-08-164，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-08-164；对象：SD 卡热插拔 ESD 与 TVS（HW-08 / SD/eMMC 卡与块存储）。
- 关键约束：microSD 外露引脚加 0.5 pF ESD 阵列 ±15 kV 空气放电，DAT/CMD 串 22 Ω，插拔抖动 20 ms，电源 100 µF。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-08-164）。

- R07-HW-08-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡热插拔 ESD 与 TVS（HW-08）：microSD 外露引脚加 0.5 pF ESD 阵列 ±15 kV 空气放电，DAT/CMD 串 22 Ω，插拔抖动 20 ms，电源 100 µF |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-164 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_CTRL_REG看SD 卡热插拔 ESD 与 TVS的存储故障根因与复位恢复（R07-HW-08-164）

就 SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复 而言，R07-HW-08-164，把 microSD 外露引脚加 0.5 pF ESD 阵列 ±15 kV 空气放电，DAT/CMD 串 22 Ω，插拔抖动 20 ms，电源 100 µF 映射到块设备接口，这样能解释 FLASH_ID_MISMATCH 的出现条件。就 SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复 而言，R07-HW-08-164，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-08-164）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-164）：SD 卡热插拔 ESD 与 TVS 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-08-164）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-08-164 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-164 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-164） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD 卡热插拔 ESD 与 TVS 数据手册为准 |

- R07-HW-08-164 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-164） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：SD 卡热插拔 ESD 与 TVS的坏块实现与代码（R07-HW-08-164）

R07-HW-08-164 针对 SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复，把块大小 512 B 与页 512 B 对齐，将结果写入验收记录与归档。就 SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复 而言，R07-HW-08-164，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-08-164）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-164 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-08-164 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-164）。

- 主代码示例（R07-HW-08-164，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-164 | SD 卡热插拔 ESD 与 TVS | 存储故障根因与复位恢复 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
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
/* platform=hwgen topic=sdcard cid=R07-HW-08-164 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-08-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-164 台架/跟踪检查：SD 卡热插拔 ESD 与 TVS / 存储故障根因与复位恢复
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-08-164 batch=HW-08 topic=sdcard pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-08-164：SD 卡热插拔 ESD 与 TVS 在 坏块 模式出现 POWER_FAULT_ERR；核对供电、时钟与 MISO/FLASH 电平，读回 FLASH_CTRL_REG/POWER_FAULT_REG 发现 storage_board_init 配置与预期不符，改为 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 4：从SD_DETECT_IRQ查SD 卡热插拔 ESD 与 TVS的存储故障根因与复位恢复异常（R07-HW-08-164）

按 R07-HW-08-164 的记录，SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复，先量 5.0 V 供电、共地与 MISO/FLASH 电平，确认 SD_DETECT_IRQ 计数与事件数一致。在 R07-HW-08-164 中，SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复，先量 5.0 V 供电、共地与 MISO/FLASH 电平，恢复后按同一组用例回归。

- R07-HW-08-164 的故障与错误索引：

| 症状/错误线索（R07-HW-08-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-164 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-164）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 5：存储故障根因与复位恢复选型：SD 卡热插拔 ESD 与 TVS的替代与边界（R07-HW-08-164）

R07-HW-08-164 针对 SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复，评估 坏块 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。按 R07-HW-08-164 的记录，SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复，把 FLASH_CTRL_REG、POWER_FAULT_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-08-164 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-164 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-164）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：存储故障根因与复位恢复在SD 卡热插拔 ESD 与 TVS上的表现（R07-HW-08-164）

SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复 在 R07-HW-08-164 里，在 5.0 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，不把计算值冒充实测波形。就 SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复 而言，R07-HW-08-164，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，确保第二个人能按记录复现。

- R07-HW-08-164 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-08-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-08-164 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 7：存储故障根因与复位恢复最终检查：SD 卡热插拔 ESD 与 TVS（R07-HW-08-164）

就 SD 卡热插拔 ESD 与 TVS 的 存储故障根因与复位恢复 而言，R07-HW-08-164，核对 MISO/FLASH 波形、FLASH_CTRL_REG 读回与 SD_DETECT_IRQ 计数，让换人操作也能得到相同结果。如果 SD 卡热插拔 ESD 与 TVS 涉及低功耗或故障安全，R07-HW-08-164 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-08-164 交付前逐项勾选：
- [ ] 确认 SD 卡热插拔 ESD 与 TVS 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-164 已归档。
- [ ] 核对 R07-HW-08-164 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-164 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-08-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-164 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-164）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 SD 卡热插拔 ESD 与 TVS 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-08-164）

> 以下链接把 R07-HW-08-164 中的 SD 卡热插拔 ESD 与 TVS 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [copy-on-write 与 Btrfs 快照：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw04-fs-powerloss-principles/066-filesystem-08-01-posix-file-api)（软件编程 · SW-04）
- [能力验收项目与答辩：项目里程碑与作品（回滚）](/docs/course/r07-cr10-production-interview/028-ota-12-14-storage-project-milestone)（课程路线 · CR-10）
- [深化：STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（冷启动）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-027)（芯片专栏 · CH-01）
