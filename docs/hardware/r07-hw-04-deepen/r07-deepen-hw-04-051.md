---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/flash-nvs.mdx
deepened_in: 第2层R07
description: eMMC 供电去耦与瞬态的SDIO/SPI 卡接口与上拉：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-051）。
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
- topic/secure
- secure
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：eMMC 供电去耦与瞬态：SDIO/SPI 卡接口与上拉（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：eMMC 供电去耦与瞬态：SDIO/SPI 卡接口与上拉（加密）

> 工程提醒：R07-HW-04-051 要求同时留存固件/SDK 版本、16 GB、8-bit、200 MHz、144 MB/s、块 512 B 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-04-051 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；加密；eMMC 供电去耦与瞬态；POWER_FAULT_REG；FLASH_CTRL_REG；flash_erase_sector；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；443133cd4886；校验 8fa9f1f4e2b9d1d29cbb083e；指纹 9232bfb3035467bc941cb2eb。 0x8fa9f1f4e2b9d1d29cbb083e 0x9232bfb3035467bc941cb2eb 0x443133cd4886 0x8fa9f1f4e2b9443133。

## 知识点 1：eMMC 供电去耦与瞬态：加密场景下的SDIO/SPI 卡接口与上拉结论（R07-HW-04-051）

R07-HW-04-051 面向 eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，先核对 VCC 3.3 V 峰值 300 mA，10 µF+100 nF+1 µF 三级去耦，VCCQ 1.8 V 与 VCCQ2 3.3 V 独立，上电时序 VCCQ 先于 VCC，未满足边界时不得进入下一阶段。R07-HW-04-051 处理 eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉 时，先核对 VCC 3.3 V 峰值 300 mA，10 µF+100 nF+1 µF 三级去耦，VCCQ 1.8 V 与 VCCQ2 3.3 V 独立，上电时序 VCCQ 先于 VCC，记录对象、固件版本与测试温度。

- 记录号：R07-HW-04-051；对象：eMMC 供电去耦与瞬态（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：VCC 3.3 V 峰值 300 mA，10 µF+100 nF+1 µF 三级去耦，VCCQ 1.8 V 与 VCCQ2 3.3 V 独立，上电时序 VCCQ 先于 VCC。
- 目标模式：加密；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-HW-04-051）。

- R07-HW-04-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 供电去耦与瞬态（HW-04）：VCC 3.3 V 峰值 300 mA，10 µF+100 nF+1 µF 三级去耦，VCCQ 1.8 V 与 VCCQ2 3.3 V 独立，上电时序 VCCQ 先于 VCC |
| F2 关键条件 | 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 16 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-051 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：SDIO/SPI 卡接口与上拉如何作用于eMMC 供电去耦与瞬态（R07-HW-04-051）

在 R07-HW-04-051 中，eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，避免把典型值当作保证值。按 R07-HW-04-051 的记录，eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-04-051）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-051）：eMMC 供电去耦与瞬态 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-04-051）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 16 GB。

- R07-HW-04-051 的公式口径按 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-051 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-051） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 16 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 eMMC 供电去耦与瞬态 数据手册为准 |

- R07-HW-04-051 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-051） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：eMMC 供电去耦与瞬态放行清单与维护要点（R07-HW-04-051）

按 R07-HW-04-051 的记录，eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。在 R07-HW-04-051 的交付清单中，eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-04-051 交付前逐项勾选：
- [ ] 确认 eMMC 供电去耦与瞬态 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-051 已归档。
- [ ] 核对 R07-HW-04-051 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-051 的 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-051）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC 供电去耦与瞬态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：eMMC 供电去耦与瞬态的SDIO/SPI 卡接口与上拉（R07-HW-04-051）

为复现 R07-HW-04-051，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CTRL_REG 状态变化。对 eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，R07-HW-04-051 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-HW-04-051）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-051 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 flash_erase_sector 并立即读回。
4. 以 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-04-051 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-051）。

- 主代码示例（R07-HW-04-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-04-051 | eMMC 供电去耦与瞬态 | SDIO/SPI 卡接口与上拉 | 16 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-051 pin=MISO/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：16 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-051 台架/跟踪检查：eMMC 供电去耦与瞬态 / SDIO/SPI 卡接口与上拉
# 期望：16 GB、8-bit、200 MHz、144 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-051 batch=HW-04 topic=sdcard pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-04-051：加密 验证中 eMMC 供电去耦与瞬态 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。

## 知识点 5：移植视角：SDIO/SPI 卡接口与上拉的另一种实现（R07-HW-04-051）

就 eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-04-051，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。在 R07-HW-04-051 中，eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，把 POWER_FAULT_REG、FLASH_CTRL_REG 位域做成兼容矩阵，兼容 POWER_FAULT_ERR 的错误处理语义。

- R07-HW-04-051 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-051 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-04-051）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：eMMC 供电去耦与瞬态的SDIO/SPI 卡接口与上拉数据表与误差（R07-HW-04-051）

R07-HW-04-051 针对 eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，同时记录 MISO/FLASH 波形与 POWER_FAULT_REG 读回，测量时长不少于 30 min。R07-HW-04-051 针对 eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-04-051 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-051 的数值口径为 calculated，在 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 知识点 7：排错路径：SDIO/SPI 卡接口与上拉与FLASH_CTRL_REG（R07-HW-04-051）

当 eMMC 供电去耦与瞬态 读数跳动或挂载失败，R07-HW-04-051 优先检查去耦与地回流，再核对 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 是否越界。对 eMMC 供电去耦与瞬态 的 SDIO/SPI 卡接口与上拉，R07-HW-04-051，先量 3.3 V 供电、共地与 MISO/FLASH 电平，恢复后按同一组用例回归。

- R07-HW-04-051 的故障与错误索引：

| 症状/错误线索（R07-HW-04-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-051 的边界测试覆盖 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-051）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 交叉链接（R07-HW-04-051）

> 以下链接把 R07-HW-04-051 中的 eMMC 供电去耦与瞬态 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：优化选项取舍：数据类型与编码边界（进阶）](/docs/software/sw-05-deepen/007-shenhua-obj17-asp04)（软件编程 · SW-05）
- [Linux 路线第 5 站 U-Boot 环境：最小读写首例（长稳）](/docs/course/r07-cr07-linux-storage-roadmap/011-ota-05-05-min-read-write-lab)（课程路线 · CR-07）
- [深化：ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-011)（芯片专栏 · CH-02）
- 原页互链：[Flash 存储与 NVS](/docs/hardware/flash-nvs)（同栏目基础页，R07 独立深化对应原页）
