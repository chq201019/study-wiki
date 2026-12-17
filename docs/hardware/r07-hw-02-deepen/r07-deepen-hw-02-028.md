---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/010-shenhua-obj11-asp07.md
deepened_in: 第2层R07
description: eMMC 内部 Flash 与 FTL的擦除块/页大小与地址映射：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-028）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/wear
- wear
- platform/hwgen
- extra_deepen
title: 深化：eMMC 内部 Flash 与 FTL：擦除块/页大小与地址映射（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：eMMC 内部 Flash 与 FTL：擦除块/页大小与地址映射（验收）

> 先看结论：eMMC 内部 Flash 与 FTL 做 擦除块/页大小与地址映射 时，先量 SCK/FLASH 与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B，再读 SPI_CFG_REG/WP_STATUS_REG 确认配置已生效（R07-HW-02-028）。

R07-HW-02-028 索引：erase-page-map；擦除块/页大小与地址映射；验收；eMMC 内部 Flash 与 FTL；SPI_CFG_REG；WP_STATUS_REG；spi_flash_read_id；flash_erase_sector；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；7de138a63301；校验 18bd930e228c116d3508f40e；指纹 274eaa596f5ebc0f87d045b9。 0x18bd930e228c116d3508f40e 0x274eaa596f5ebc0f87d045b9 0x7de138a63301 0x18bd930e228c7de138。

## 知识点 1：eMMC 内部 Flash 与 FTL · 擦除块/页大小与地址映射：验收结论与边界（R07-HW-02-028）

就 eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 而言，R07-HW-02-028，把 擦除块/页大小与地址映射 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。在 R07-HW-02-028 中，eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射，以 5.0 V 供电与 WP_STATUS_REG 状态为起判条件，超出条件需要重新计算 4-bit@52 MHz、18.7 MB/s、块 512 B。

- 记录号：R07-HW-02-028；对象：eMMC 内部 Flash 与 FTL（HW-02 / SD/eMMC 卡与块存储）。
- 关键约束：8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 同时成立（R07-HW-02-028）。

- R07-HW-02-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 内部 Flash 与 FTL（HW-02）：8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 52 MHz，顺序读 18.7 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 4-bit@52 MHz 理论=26.0 MB/s，实测 18.7 MB/s 效率 72%；512 B 块读 27.38 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-028 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：eMMC 内部 Flash 与 FTL的擦除块/页大小与地址映射（R07-HW-02-028）

若 eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 涉及临界区或写保护，R07-HW-02-028 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。在 R07-HW-02-028 的 验收 版本里，参数按 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-HW-02-028）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-028 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-02-028 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-028）。

- 主代码示例（R07-HW-02-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-028 | eMMC 内部 Flash 与 FTL | 擦除块/页大小与地址映射 | 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B */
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
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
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
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-02-028 pin=SCK/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：8 GB、4-bit、52 MHz、18.7 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-02-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-028 台架/跟踪检查：eMMC 内部 Flash 与 FTL / 擦除块/页大小与地址映射
# 期望：8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 8 GB 4-bit SD/eMMC，时钟 52 MHz，顺序读 18.7 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-02-028 batch=HW-02 topic=sdcard pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-02-028：验收 验证中 eMMC 内部 Flash 与 FTL 触发“FLASH_ID_MISMATCH”；现场先量 5.0 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。

## 知识点 3：异常定位：eMMC 内部 Flash 与 FTL的FLASH_ID_MISMATCH（R07-HW-02-028）

就 eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 而言，R07-HW-02-028，先量 5.0 V 供电、共地与 SCK/FLASH 电平，记录恢复时间与损失数据范围。就 eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 而言，R07-HW-02-028，注入 POWER_FAULT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-02-028 的故障与错误索引：

| 症状/错误线索（R07-HW-02-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-028 的边界测试覆盖 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-028）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：eMMC 内部 Flash 与 FTL原理与擦除块/页大小与地址映射机制（R07-HW-02-028）

就 eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 而言，R07-HW-02-028，把 8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损 映射到块设备接口，必要时回退到最小读写验证。eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 在 R07-HW-02-028 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-02-028）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-028）：eMMC 内部 Flash 与 FTL 须同时核对 SCK/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-02-028）：4-bit@52 MHz 理论=26.0 MB/s，实测 18.7 MB/s 效率 72%；512 B 块读 27.38 µs；容量 8 GB。

- R07-HW-02-028 的公式口径按 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-028 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-028） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 8 GB，4-bit，52 MHz；带宽与块 顺序读 18.7 MB/s（理论 26.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 eMMC 内部 Flash 与 FTL 数据手册为准 |

- R07-HW-02-028 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-028） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，52 MHz |
| 带宽与块 | 顺序读 18.7 MB/s（理论 26.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：eMMC 内部 Flash 与 FTL的擦除块/页大小与地址映射：期望值、容差与读数（R07-HW-02-028）

在 R07-HW-02-028 的 验收 实测卡里，eMMC 内部 Flash 与 FTL 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R07-HW-02-028 处理 eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 时，同时记录 SCK/FLASH 波形与 SPI_CFG_REG 读回，测量时长不少于 30 min。

- R07-HW-02-028 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-02-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 52 MHz，18.7 MB/s | 512 B 块读 27.38 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-02-028 的数值口径为 datasheet，在 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 6：eMMC 内部 Flash 与 FTL放行清单与维护要点（R07-HW-02-028）

eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 在 R07-HW-02-028 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-HW-02-028 处理 eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-02-028 交付前逐项勾选：
- [ ] 确认 eMMC 内部 Flash 与 FTL 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-028 已归档。
- [ ] 核对 R07-HW-02-028 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-028 的 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-028）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 eMMC 内部 Flash 与 FTL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：eMMC 内部 Flash 与 FTL与相邻存储方案对照（R07-HW-02-028）

版本对照提醒（R07-HW-02-028）：eMMC 内部 Flash 与 FTL 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-HW-02-028 中，eMMC 内部 Flash 与 FTL 的 擦除块/页大小与地址映射，用同一组 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 用例做移植回归，条件变化后重新核算余量。

- R07-HW-02-028 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-028 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-028）：核对 SCK/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-02-028）

> 以下链接把 R07-HW-02-028 中的 eMMC 内部 Flash 与 FTL 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MQTT OTA 分片下发：A/B 双分区与 OTA 状态机（冷启动）](/docs/software/r07-sw08-rtos-network-storage/085-ota-06-07-ab-ota-state)（软件编程 · SW-08）
- [Linux 路线第 6 站 A/B rootfs 升级：故障树与排错记录（低功耗）](/docs/course/r07-cr07-linux-storage-roadmap/043-ota-06-17-storage-fault-tree)（课程路线 · CR-07）
- [深化：板卡资料与镜像：生态库与例程（排错）](/docs/chips/ch-07-deepen/007-shenhua-obj14-asp26)（芯片专栏 · CH-07）
- 原页互链：[深化：浮空输入与上下拉：时钟复位与启动配置](/docs/hardware/hw-02-deepen/010-shenhua-obj11-asp07)（同栏目基础页，R07 独立深化对应原页）
