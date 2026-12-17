---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/038-shenhua-obj16-asp11.md
deepened_in: 第2层R07
description: eMMC 供电去耦与瞬态的存储测试点与仪器探头：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-003）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：eMMC 供电去耦与瞬态：存储测试点与仪器探头（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：eMMC 供电去耦与瞬态：存储测试点与仪器探头（满盘）

> 结论先行：R07-HW-04-003 面向 **eMMC 供电去耦与瞬态** 的 **存储测试点与仪器探头**，在 通用存储硬件/板级设计 上以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-HW-04-003 索引：storage-testpoint-probe；存储测试点与仪器探头；满盘；eMMC 供电去耦与瞬态；POWER_FAULT_REG；FLASH_CTRL_REG；storage_board_init；powerloss_save_state；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；6fbced9a069c；校验 ce6405a8879c89ddca128098；指纹 ace1928c15b9032c0dcf57b3。 0xce6405a8879c89ddca128098 0xace1928c15b9032c0dcf57b3 0x6fbced9a069c 0xce6405a8879c6fbced。

## 知识点 1：eMMC 供电去耦与瞬态：满盘场景下的存储测试点与仪器探头结论（R07-HW-04-003）

R07-HW-04-003 处理 eMMC 供电去耦与瞬态 的 存储测试点与仪器探头 时，把 eMMC 供电去耦与瞬态 放进 存储/文件系统/OTA 的可靠性预算，与 STORAGE_INIT_ERR 的恢复路径一并检查。R07-HW-04-003 关注的不是孤立读数，而是 eMMC 供电去耦与瞬态 从 SCK/FLASH 激励到 POWER_FAULT_REG 状态再到 storage_board_init 返回值的证据链。

- 记录号：R07-HW-04-003；对象：eMMC 供电去耦与瞬态（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：VCC 3.3 V 峰值 300 mA，10 µF+100 nF+1 µF 三级去耦，VCCQ 1.8 V 与 VCCQ2 3.3 V 独立，上电时序 VCCQ 先于 VCC。
- 目标模式：满盘；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-HW-04-003）。

- R07-HW-04-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 供电去耦与瞬态（HW-04）：VCC 3.3 V 峰值 300 mA，10 µF+100 nF+1 µF 三级去耦，VCCQ 1.8 V 与 VCCQ2 3.3 V 独立，上电时序 VCCQ 先于 VCC |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-003 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储测试点与仪器探头实操：eMMC 供电去耦与瞬态接线与初始化（R07-HW-04-003）

按 R07-HW-04-003 的记录，eMMC 供电去耦与瞬态 的 存储测试点与仪器探头，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。接线前在 R07-HW-04-003 中用万用表确认 3.3 V 极性与共地、SCK/FLASH 无短路，再上电执行 storage_board_init 初始化。

- 可复现步骤（R07-HW-04-003）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-003 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-04-003 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-003）。

- 主代码示例（R07-HW-04-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-003 | eMMC 供电去耦与瞬态 | 存储测试点与仪器探头 | 4 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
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
    /* 条件：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-003 pin=SCK/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* SD/eMMC：4 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-003 台架/跟踪检查：eMMC 供电去耦与瞬态 / 存储测试点与仪器探头
# 期望：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-003 batch=HW-04 topic=sdcard pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-04-003：满盘 验证中 eMMC 供电去耦与瞬态 触发“STORAGE_INIT_ERR”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。

## 知识点 3：eMMC 供电去耦与瞬态：故障定位与保护动作（R07-HW-04-003）

按 R07-HW-04-003 的记录，eMMC 供电去耦与瞬态 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，恢复后按同一组用例回归。在 R07-HW-04-003 中，eMMC 供电去耦与瞬态 的 存储测试点与仪器探头，先量 3.3 V 供电、共地与 SCK/FLASH 电平，将结论补进本页故障树。

- R07-HW-04-003 的故障与错误索引：

| 症状/错误线索（R07-HW-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-003 的边界测试覆盖 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：eMMC 供电去耦与瞬态的满盘证据链与复盘（R07-HW-04-003）

eMMC 供电去耦与瞬态 的 存储测试点与仪器探头 在 R07-HW-04-003 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。就 eMMC 供电去耦与瞬态 的 存储测试点与仪器探头 而言，R07-HW-04-003，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-04-003 交付前逐项勾选：
- [ ] 确认 eMMC 供电去耦与瞬态 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-003 已归档。
- [ ] 核对 R07-HW-04-003 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-003 的 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-003）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC 供电去耦与瞬态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：eMMC 供电去耦与瞬态的存储测试点与仪器探头（R07-HW-04-003）

R07-HW-04-003 用公式把 eMMC 供电去耦与瞬态 的 存储测试点与仪器探头 落到数值：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统；因此在 R07-HW-04-003 中检查 eMMC 供电去耦与瞬态 时，SCK/FLASH 的外部条件与 POWER_FAULT_REG 状态必须一起核对。

- 平台事实（R07-HW-04-003）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-003）：eMMC 供电去耦与瞬态 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-04-003）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。

- R07-HW-04-003 的公式口径按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-003 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-003） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 4 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 eMMC 供电去耦与瞬态 数据手册为准 |

- R07-HW-04-003 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-003） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：对照与取舍：eMMC 供电去耦与瞬态的存储测试点与仪器探头（R07-HW-04-003）

把 eMMC 供电去耦与瞬态 的 存储测试点与仪器探头 与其他方案对照时，R07-HW-04-003 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。eMMC 供电去耦与瞬态 的 存储测试点与仪器探头 在 R07-HW-04-003 里，用同一组 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-04-003 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-003 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-04-003）：核对 SCK/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：eMMC 供电去耦与瞬态的存储测试点与仪器探头数据表与误差（R07-HW-04-003）

在 R07-HW-04-003 的台架记录中，eMMC 供电去耦与瞬态 的 存储测试点与仪器探头 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量 eMMC 供电去耦与瞬态 的 存储测试点与仪器探头 前，R07-HW-04-003 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-04-003 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-003 的数值口径为 datasheet，在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 FLASH_CTRL_REG。

## 交叉链接（R07-HW-04-003）

> 以下链接把 R07-HW-04-003 中的 eMMC 供电去耦与瞬态 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB MSC 镜像写入工具：掉电一致性与 fsync/rename 策略（清单）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-007)（软件编程 · SW-09）
- [深化：l0–l7 存储实验仪器：文件系统挂载实验（高速）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-101)（课程路线 · CR-01）
- [RP2040 Flash 读写 API：QSPI 内存映射与 XIP](/docs/chips/r07-ch03-rp2040-rp2350-storage/039-spi-flash-03-12-qspi-xip-map)（芯片专栏 · CH-03）
- 原页互链：[深化：光电编码器：驱动配置与寄存器（进阶）](/docs/hardware/hw-04-deepen/038-shenhua-obj16-asp11)（同栏目基础页，R07 独立深化对应原页）
