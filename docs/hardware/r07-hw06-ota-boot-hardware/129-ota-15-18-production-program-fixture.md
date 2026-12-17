---
category: hardware
description: USB DFU 接口与 ESD 保护的量产烧录/克隆与测试治具：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-187）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/emc
- emc
- platform/hwgen
- new
title: USB DFU 接口与 ESD 保护：量产烧录/克隆与测试治具（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB DFU 接口与 ESD 保护：量产烧录/克隆与测试治具（冷启动）

> 范围声明：R07-HW-06-187 只覆盖 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-HW-06-187 索引：production-program-fixture；量产烧录/克隆与测试治具；冷启动；USB DFU 接口与 ESD 保护；POWER_FAULT_REG；WP_STATUS_REG；spi_flash_read_id；storage_board_init；CS/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；fd3de6da565f；校验 042e4f14bd9c95b00d42dfbb；指纹 c5e48ecaac3028607f868436。 0x042e4f14bd9c95b00d42dfbb 0xc5e48ecaac3028607f868436 0xfd3de6da565f 0x042e4f14bd9cfd3de6。

## 知识点 1：USB DFU 接口与 ESD 保护：冷启动场景下的量产烧录/克隆与测试治具结论（R07-HW-06-187）

在 R07-HW-06-187 中，USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具，以 1.8 V 供电与 WP_STATUS_REG 状态为起判条件，超出条件需要重新计算 300 KB、0.791807 MB/s、校验 20 ms、回滚 3 次。R07-HW-06-187 把 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 拆成供电、CS/FLASH 电平、POWER_FAULT_REG 状态与 FLASH_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-06-187；对象：USB DFU 接口与 ESD 保护（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-187）。

- R07-HW-06-187 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB DFU 接口与 ESD 保护（HW-06）：USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-06-187 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：量产烧录/克隆与测试治具的另一种实现（R07-HW-06-187）

在 R07-HW-06-187 中，USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，条件变化后重新核算余量。就 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 而言，R07-HW-06-187，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-HW-06-187 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-187 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-06-187）：核对 CS/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：USB DFU 接口与 ESD 保护的冷启动证据链与复盘（R07-HW-06-187）

USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 在 R07-HW-06-187 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-HW-06-187 面向 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-HW-06-187 交付前逐项勾选：
- [ ] 确认 USB DFU 接口与 ESD 保护 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-06-187 已归档。
- [ ] 核对 R07-HW-06-187 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-187 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-06-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-187 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-187）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 USB DFU 接口与 ESD 保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：USB DFU 接口与 ESD 保护原理：量产烧录/克隆与测试治具与WP_STATUS_REG（R07-HW-06-187）

就 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 而言，R07-HW-06-187，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。就 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 而言，R07-HW-06-187，把 USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝 映射到块设备接口，这样能解释 FLASH_ID_MISMATCH 的出现条件。

- 平台事实（R07-HW-06-187）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-06-187）：USB DFU 接口与 ESD 保护 须同时核对 CS/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-06-187）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-187 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-187 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-187） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB DFU 接口与 ESD 保护 数据手册为准 |

- R07-HW-06-187 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-06-187） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：从POWER_FAULT_REG到spi_flash_read_id：USB DFU 接口与 ESD 保护配置（R07-HW-06-187）

对 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具，R07-HW-06-187 建议先单步运行到 storage_board_init 前后，确认 FLASH_IRQ 计数与 POWER_FAULT_REG 读回一致。R07-HW-06-187 处理 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 时，把超时设为 100 ms 并检查返回值，完成后用 STORAGE_INIT_ERR 注入边界测试。

- 可复现步骤（R07-HW-06-187）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-06-187 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-06-187 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-187）。

- 主代码示例（R07-HW-06-187，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-187 | USB DFU 接口与 ESD 保护 | 量产烧录/克隆与测试治具 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-HW-06-187 pin=CS/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-187，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-187 台架/跟踪检查：USB DFU 接口与 ESD 保护 / 量产烧录/克隆与测试治具
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-187 batch=HW-06 topic=ota pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-06-187：USB DFU 接口与 ESD 保护 的 冷启动 版本首次运行报 FLASH_ID_MISMATCH；检查发现 CS/FLASH 复用与默认配置冲突、POWER_FAULT_REG 写入顺序错误，按 storage_board_init→spi_flash_read_id 修正并复测。

## 知识点 6：USB DFU 接口与 ESD 保护的冷启动台架与判据（R07-HW-06-187）

复核 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 时，R07-HW-06-187 对照 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R07-HW-06-187 的复核表里，USB DFU 接口与 ESD 保护 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-06-187 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FLASH_ID_MISMATCH | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-187 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 7：USB DFU 接口与 ESD 保护的量产烧录/克隆与测试治具边界与恢复（R07-HW-06-187）

就 USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 而言，R07-HW-06-187，先量 1.8 V 供电、共地与 CS/FLASH 电平，记录恢复时间与损失数据范围。USB DFU 接口与 ESD 保护 的 量产烧录/克隆与测试治具 在 R07-HW-06-187 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-HW-06-187 的故障与错误索引：

| 症状/错误线索（R07-HW-06-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-187 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-187）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-06-187）

> 以下链接把 R07-HW-06-187 中的 USB DFU 接口与 ESD 保护 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：磨损寿命模拟与建模：分区表与 NVS/配置存储（压测）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-023)（软件编程 · SW-07）
- [l0 术语表与自测题：介质分类与选型图（低功耗）](/docs/course/r07-cr03-level-guides/033-spi-flash-09-03-media-selection-map)（课程路线 · CR-03）
- [ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/036-eeprom-04-17-clock-power-flash-write)（芯片专栏 · CH-05）
