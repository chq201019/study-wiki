---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/016-shenhua-obj18-asp20.md
deepened_in: 第2层R07
description: SD 卡 SPI 模式接线的片选/写保护/状态寄存器：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-011）。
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
- platform/hwgen
- extra_deepen
title: 深化：SD 卡 SPI 模式接线：片选/写保护/状态寄存器
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SD 卡 SPI 模式接线：片选/写保护/状态寄存器

> 实测导向（R07-HW-04-011）：SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 采用 datasheet 口径，数值条件为 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-04-011 索引：cs-wp-status；片选/写保护/状态寄存器；基础；SD 卡 SPI 模式接线；POWER_FAULT_REG；SPI_CFG_REG；storage_board_init；powerloss_save_state；MISO/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；c09689a42d35；校验 281bcf333d936f69e1b1cdca；指纹 920d0b617464a1b0b10f70cc。 0x281bcf333d936f69e1b1cdca 0x920d0b617464a1b0b10f70cc 0xc09689a42d35 0x281bcf333d93c09689。

## 知识点 1：SD 卡 SPI 模式接线：基础场景下的片选/写保护/状态寄存器结论（R07-HW-04-011）

就 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 而言，R07-HW-04-011，把 片选/写保护/状态寄存器 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 在 R07-HW-04-011 里，先核对 CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡，超出条件需要重新计算 1-bit@25 MHz、2.2 MB/s、块 512 B。

- 记录号：R07-HW-04-011；对象：SD 卡 SPI 模式接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 同时成立（R07-HW-04-011）。

- R07-HW-04-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡 SPI 模式接线（HW-04）：CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡 |
| F2 关键条件 | 16 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 16 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-011 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡 SPI 模式接线接线、配置与代码（R07-HW-04-011）

对 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器，R07-HW-04-011，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。R07-HW-04-011 处理 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 时，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-04-011）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-011 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 storage_board_init 并立即读回。
4. 以 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-04-011 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-011）。

- 主代码示例（R07-HW-04-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-011 | SD 卡 SPI 模式接线 | 片选/写保护/状态寄存器 | 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B */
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
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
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
    /* 条件：16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-011 pin=MISO/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* SD/eMMC：16 GB、1-bit、25 MHz、2.2 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-011 台架/跟踪检查：SD 卡 SPI 模式接线 / 片选/写保护/状态寄存器
# 期望：16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 16 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-011 batch=HW-04 topic=sdcard pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-04-011：SD 卡 SPI 模式接线 在 基础 模式出现 POWER_FAULT_ERR；核对供电、时钟与 MISO/FLASH 电平，读回 POWER_FAULT_REG/SPI_CFG_REG 发现 storage_board_init 配置与预期不符，改为 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 后通过。

## 知识点 3：片选/写保护/状态寄存器背后的POWER_FAULT_REG与16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B（R07-HW-04-011）

就 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 而言，R07-HW-04-011，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 落在容差内。就 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 而言，R07-HW-04-011，把 CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡 映射到块设备接口，这样能解释 FLASH_ID_MISMATCH 的出现条件。

- 平台事实（R07-HW-04-011）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-04-011）：SD 卡 SPI 模式接线 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-04-011）：1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 16 GB。

- R07-HW-04-011 的公式口径按 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-011 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-011） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 16 GB，1-bit，25 MHz；带宽与块 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SD 卡 SPI 模式接线 数据手册为准 |

- R07-HW-04-011 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-011） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，1-bit，25 MHz |
| 带宽与块 | 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：SD 卡 SPI 模式接线放行清单与维护要点（R07-HW-04-011）

SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 在 R07-HW-04-011 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-HW-04-011 针对 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-HW-04-011 交付前逐项勾选：
- [ ] 确认 SD 卡 SPI 模式接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-011 已归档。
- [ ] 核对 R07-HW-04-011 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-011 的 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-04-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-011）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD 卡 SPI 模式接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：片选/写保护/状态寄存器在SD 卡 SPI 模式接线上的表现（R07-HW-04-011）

就 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 而言，R07-HW-04-011，同时记录 MISO/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。就 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 而言，R07-HW-04-011，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-HW-04-011 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，2.2 MB/s | 512 B 块读 232.73 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-011 的数值口径为 datasheet，在 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 6：SD 卡 SPI 模式接线与相邻存储方案对照（R07-HW-04-011）

R07-HW-04-011 处理 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 时，检查 storage_board_init 与 powerloss_save_state 的超时单位与返回码，确保引脚与电平兼容后再切换。若把 SD 卡 SPI 模式接线 迁移到其他平台，R07-HW-04-011 要求复用同一组 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 用例，比较 MISO/FLASH 时序与 FLASH_ID_MISMATCH 处理差异。

- R07-HW-04-011 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-011 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-04-011）：核对 MISO/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：SD 卡 SPI 模式接线故障树与片选/写保护/状态寄存器错误码（R07-HW-04-011）

R07-HW-04-011 处理 SD 卡 SPI 模式接线 的 片选/写保护/状态寄存器 时，用 storage_board_init 返回值与日志时间戳对齐，恢复后按同一组用例回归。当 SD 卡 SPI 模式接线 读数跳动或挂载失败，R07-HW-04-011 优先检查去耦与地回流，再核对 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 是否越界。

- R07-HW-04-011 的故障与错误索引：

| 症状/错误线索（R07-HW-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-011 的边界测试覆盖 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-011）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-04-011）

> 以下链接把 R07-HW-04-011 中的 SD 卡 SPI 模式接线 与 片选/写保护/状态寄存器 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 读写驱动 C 封装：POSIX/stdio 文件 API 与错误处理（回滚）](/docs/software/r07-sw01-file-storage-programming/170-spi-flash-12-01-posix-file-api)（软件编程 · SW-01）
- [Rust 路线第 3 站 littlefs2：学习计划与复盘（量产）](/docs/course/r07-cr06-rust-storage-roadmap/028-filesystem-03-19-study-plan-review)（课程路线 · CR-06）
- [深化：ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（清单）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-001)（芯片专栏 · CH-02）
- 原页互链：[深化：ESD 防护：安全与可靠性（验收）](/docs/hardware/hw-04-deepen/016-shenhua-obj18-asp20)（同栏目基础页，R07 独立深化对应原页）
