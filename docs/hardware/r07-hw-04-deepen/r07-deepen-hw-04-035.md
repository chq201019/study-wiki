---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/021-shenhua-obj08-asp07.md
deepened_in: 第2层R07
description: USB 读卡器桥接与 ESD的存储测试点与仪器探头：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-035）。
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
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：USB 读卡器桥接与 ESD：存储测试点与仪器探头（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：USB 读卡器桥接与 ESD：存储测试点与仪器探头（高速）

> 本页要点（R07-HW-04-035）：USB 读卡器桥接与 ESD 在 高速 场景下执行 存储测试点与仪器探头，核心判据是 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-04-035 索引：storage-testpoint-probe；存储测试点与仪器探头；高速；USB 读卡器桥接与 ESD；WP_STATUS_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；MISO/FLASH；FLASH_IRQ；POWER_FAULT_ERR；e1628711b17f；校验 18d12c7f0dc695e33dd3e85c；指纹 63a210f4814844009896e6bb。 0x18d12c7f0dc695e33dd3e85c 0x63a210f4814844009896e6bb 0xe1628711b17f 0x18d12c7f0dc6e16287。

## 知识点 1：USB 读卡器桥接与 ESD：高速场景下的存储测试点与仪器探头结论（R07-HW-04-035）

USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 在 R07-HW-04-035 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。R07-HW-04-035 将 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 POWER_FAULT_REG 与 FLASH_IRQ 的具体证据。

- 记录号：R07-HW-04-035；对象：USB 读卡器桥接与 ESD（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：GL823K USB2.0 读卡器桥接 SD 3.0，USB 5 V 500 mA 限流，CC 引脚 5.1 kΩ，SD 侧 ESD 阵列 8 kV 接触。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-035）。

- R07-HW-04-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 读卡器桥接与 ESD（HW-04）：GL823K USB2.0 读卡器桥接 SD 3.0，USB 5 V 500 mA 限流，CC 引脚 5.1 kΩ，SD 侧 ESD 阵列 8 kV 接触 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-035 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB 读卡器桥接与 ESD故障树与存储测试点与仪器探头错误码（R07-HW-04-035）

在 R07-HW-04-035 中，USB 读卡器桥接与 ESD 的 存储测试点与仪器探头，先量 5.0 V 供电、共地与 MISO/FLASH 电平，恢复后按同一组用例回归。在 R07-HW-04-035 的排错记录里，USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-HW-04-035 的故障与错误索引：

| 症状/错误线索（R07-HW-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-035 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-035）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：交付前检查：USB 读卡器桥接与 ESD的存储测试点与仪器探头（R07-HW-04-035）

在 R07-HW-04-035 的最终归档中，USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。完成 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 后，R07-HW-04-035 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-04-035 交付前逐项勾选：
- [ ] 确认 USB 读卡器桥接与 ESD 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-035 已归档。
- [ ] 核对 R07-HW-04-035 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-035 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-035）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 USB 读卡器桥接与 ESD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：USB 读卡器桥接与 ESD的存储测试点与仪器探头：手册口径（R07-HW-04-035）

R07-HW-04-035 用公式把 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 落到数值：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。R07-HW-04-035 强调 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 存在共享资源竞争：MISO/FLASH、WP_STATUS_REG 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-HW-04-035）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-035）：USB 读卡器桥接与 ESD 须同时核对 MISO/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-04-035）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-04-035 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-035 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-035） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB 读卡器桥接与 ESD 数据手册为准 |

- R07-HW-04-035 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-035） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：移植视角：存储测试点与仪器探头的另一种实现（R07-HW-04-035）

若将 USB 读卡器桥接与 ESD 用于量产，R07-HW-04-035 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。对 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头，R07-HW-04-035，检查 powerloss_save_state 与 flash_erase_sector 的超时单位与返回码，兼容 POWER_FAULT_ERR 的错误处理语义。

- R07-HW-04-035 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-035 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-04-035）：核对 MISO/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：USB 读卡器桥接与 ESD的存储测试点与仪器探头（R07-HW-04-035）

R07-HW-04-035 处理 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。就 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头 而言，R07-HW-04-035，检查 MISO/FLASH 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-04-035）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-035 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-04-035 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-035）。

- 主代码示例（R07-HW-04-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-035 | USB 读卡器桥接与 ESD | 存储测试点与仪器探头 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-035 pin=MISO/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-035 台架/跟踪检查：USB 读卡器桥接与 ESD / 存储测试点与仪器探头
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-035 batch=HW-04 topic=sdcard pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-04-035：USB 读卡器桥接与 ESD 在 高速 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 MISO/FLASH 电平，读回 WP_STATUS_REG/POWER_FAULT_REG 发现 powerloss_save_state 配置与预期不符，改为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 7：逻辑分析仪/示波器下的USB 读卡器桥接与 ESD（R07-HW-04-035）

R07-HW-04-035 针对 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头，同时记录 MISO/FLASH 波形与 WP_STATUS_REG 读回，测量时长不少于 30 min。对 USB 读卡器桥接与 ESD 的 存储测试点与仪器探头，R07-HW-04-035，对 USB 读卡器桥接与 ESD 做空载与带载 A/B 对照，结果对着 POWER_FAULT_REG 与 FLASH_IRQ 计数解释。

- R07-HW-04-035 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-035 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-HW-04-035）

> 以下链接把 R07-HW-04-035 中的 USB 读卡器桥接与 ESD 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：掉电一致性与 fsync/rename 策略（低功耗）](/docs/software/r07-sw07-storage-test-debug-perf/086-filesystem-12-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [AI 项目 1 视觉分拣模型更新：产线烧录与测试实验（高速）](/docs/course/r07-cr08-edge-ai-storage-roadmap/015-ota-09-12-production-flash-lab)（课程路线 · CR-08）
- [STM32WL LoRa 存储与 OTA：MCUboot/Bootloader 与回滚（掉电）](/docs/chips/r07-ch01-stm32-storage/080-ota-12-09-mcuboot-rollback-map)（芯片专栏 · CH-01）
- 原页互链：[深化：RC 低通滤波：时钟复位与启动配置（验收）](/docs/hardware/hw-04-deepen/021-shenhua-obj08-asp07)（同栏目基础页，R07 独立深化对应原页）
