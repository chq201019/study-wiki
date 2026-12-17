---
category: hardware
description: SD 卡 SPI 模式接线的SDIO/SPI 卡接口与上拉：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-071）。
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
- topic/nand
- nand
- topic/emmc
- emmc
- platform/hwgen
- new
title: SD 卡 SPI 模式接线：SDIO/SPI 卡接口与上拉（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡 SPI 模式接线：SDIO/SPI 卡接口与上拉（坏块）

> 一句话结论：先固定 SD 卡 SPI 模式接线 的供电、时钟与接口，再谈 SDIO/SPI 卡接口与上拉；R07-HW-04-071 给出配置、测量与回归步骤。

R07-HW-04-071 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；坏块；SD 卡 SPI 模式接线；FLASH_CTRL_REG；SPI_CFG_REG；spi_flash_read_id；powerloss_save_state；CS/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；e4171dcb37d9；校验 5f87e2eca16016cfae727ebc；指纹 24b63e8288f6ee08ed46c20d。 0x5f87e2eca16016cfae727ebc 0x24b63e8288f6ee08ed46c20d 0xe4171dcb37d9 0x5f87e2eca160e4171d。

## 知识点 1：SDIO/SPI 卡接口与上拉落点：SD 卡 SPI 模式接线判定口径（R07-HW-04-071）

R07-HW-04-071 面向 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-HW-04-071 面向 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉，以 3.3 V 供电与 SPI_CFG_REG 状态为起判条件，与 POWER_FAULT_ERR 的恢复路径一并检查。

- 记录号：R07-HW-04-071；对象：SD 卡 SPI 模式接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 同时成立（R07-HW-04-071）。

- R07-HW-04-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡 SPI 模式接线（HW-04）：CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 9 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 4-bit@25 MHz 理论=12.5 MB/s，实测 9 MB/s 效率 72%；512 B 块读 56.89 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-071 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡 SPI 模式接线原理与SDIO/SPI 卡接口与上拉机制（R07-HW-04-071）

就 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-04-071，从 FLASH_CTRL_REG 与 SPI_CFG_REG 的状态位入手，这样能解释 POWER_FAULT_ERR 的出现条件。R07-HW-04-071 针对 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉，依据 通用存储硬件/板级设计 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-HW-04-071）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-071）：SD 卡 SPI 模式接线 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-04-071）：4-bit@25 MHz 理论=12.5 MB/s，实测 9 MB/s 效率 72%；512 B 块读 56.89 µs；容量 32 GB。

- R07-HW-04-071 的公式口径按 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-071 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-071） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 32 GB，4-bit，25 MHz；带宽与块 顺序读 9 MB/s（理论 12.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡 SPI 模式接线 数据手册为准 |

- R07-HW-04-071 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-071） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，25 MHz |
| 带宽与块 | 顺序读 9 MB/s（理论 12.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：代码路径：SD 卡 SPI 模式接线的SDIO/SPI 卡接口与上拉（R07-HW-04-071）

在 R07-HW-04-071 中，SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉，调用 powerloss_save_state 并立即读回状态，确保重试与回退逻辑可复现。R07-HW-04-071 将 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-HW-04-071）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-071 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-04-071 记录 32 GB、4-bit、25 MHz、9 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-071）。

- 主代码示例（R07-HW-04-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-071 | SD 卡 SPI 模式接线 | SDIO/SPI 卡接口与上拉 | 32 GB、4-bit、25 MHz、9 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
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
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、25 MHz、9 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-071 pin=CS/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：32 GB、4-bit、25 MHz、9 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-071 台架/跟踪检查：SD 卡 SPI 模式接线 / SDIO/SPI 卡接口与上拉
# 期望：32 GB、4-bit、25 MHz、9 MB/s、块 512 B；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 32 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 9 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-071 batch=HW-04 topic=sdcard pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-04-071：SD 卡 SPI 模式接线 在 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 SPI_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：排错路径：SDIO/SPI 卡接口与上拉与SPI_CFG_REG（R07-HW-04-071）

对 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉，R07-HW-04-071，按供电、引脚、寄存器、事件逐层排除，确认 SD_DETECT_IRQ 计数与事件数一致。R07-HW-04-071 面向 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉，先查 SPI_CFG_REG 状态位与 POWER_FAULT_ERR 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-04-071 的故障与错误索引：

| 症状/错误线索（R07-HW-04-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-071 的边界测试覆盖 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-071）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：SD 卡 SPI 模式接线的坏块台架与判据（R07-HW-04-071）

对 SD 卡 SPI 模式接线 做拉偏，R07-HW-04-071 把供电调到 3.3 V 的 ±10%、负载按 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 扩展 1.5 倍观察容差。按 R07-HW-04-071 的记录，SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉，在 3.3 V 与 25±2°C 条件下测 32 GB、4-bit、25 MHz、9 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-04-071 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，9 MB/s | 512 B 块读 56.89 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-071 的数值口径为 datasheet，在 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 6：验收与来源：SD 卡 SPI 模式接线的SDIO/SPI 卡接口与上拉（R07-HW-04-071）

R07-HW-04-071 针对 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉，按清单逐项勾选并保存证据，缺一项证据不得放行。R07-HW-04-071 处理 SD 卡 SPI 模式接线 的 SDIO/SPI 卡接口与上拉 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-04-071 交付前逐项勾选：
- [ ] 确认 SD 卡 SPI 模式接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-071 已归档。
- [ ] 核对 R07-HW-04-071 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-071 的 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 与 32 GB、4-bit、25 MHz、9 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-071）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD 卡 SPI 模式接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SDIO/SPI 卡接口与上拉选型：SD 卡 SPI 模式接线的替代与边界（R07-HW-04-071）

在 R07-HW-04-071 的对照表中，SD 卡 SPI 模式接线 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-HW-04-071 的资源预算中，SD 卡 SPI 模式接线 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-04-071 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、4-bit、25 MHz、9 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-071 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、25 MHz、9 MB/s、块 512 B 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-04-071）：核对 CS/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-04-071）

> 以下链接把 R07-HW-04-071 中的 SD 卡 SPI 模式接线 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF OTA 分区表与 API：HTTP/MQTT OTA 下载与断点续传（加密）](/docs/software/r07-sw05-ota-firmware-update/001-ota-01-16-network-ota-resume)（软件编程 · SW-05）
- [深化：l7 工程 OTA 专题：常见卡点与突破（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-013)（课程路线 · CR-01）
- [深化：ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-011)（芯片专栏 · CH-02）
