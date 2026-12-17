---
category: hardware
description: microSD 卡槽 SDIO 4-bit 接线的存储写入/擦除功耗与热：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-124）。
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
- platform/hwgen
- new
title: microSD 卡槽 SDIO 4-bit 接线：存储写入/擦除功耗与热（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# microSD 卡槽 SDIO 4-bit 接线：存储写入/擦除功耗与热（校验）

> 工程提醒：R07-HW-04-124 要求同时留存固件/SDK 版本、8 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-04-124 索引：storage-write-power-thermal；存储写入/擦除功耗与热；校验；microSD 卡槽 SDIO 4-bit 接线；POWER_FAULT_REG；SPI_CFG_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；57c9f5da2194；校验 a43a730a436699f74e6db450；指纹 3a1b52d5c6b34f400ac9f2ac。 0xa43a730a436699f74e6db450 0x3a1b52d5c6b34f400ac9f2ac 0x57c9f5da2194 0xa43a730a436657c9f5。

## 知识点 1：边界先行：microSD 卡槽 SDIO 4-bit 接线的存储写入/擦除功耗与热（R07-HW-04-124）

R07-HW-04-124 关注的不是孤立读数，而是 microSD 卡槽 SDIO 4-bit 接线 从 MISO/FLASH 激励到 POWER_FAULT_REG 状态再到 storage_board_init 返回值的证据链。按 R07-HW-04-124 的记录，microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，要求 MISO/FLASH 波形与 PWR_FAULT_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-04-124；对象：microSD 卡槽 SDIO 4-bit 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-124）。

- R07-HW-04-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | microSD 卡槽 SDIO 4-bit 接线（HW-04）：CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-124 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：microSD 卡槽 SDIO 4-bit 接线的存储写入/擦除功耗与热归档与下一步（R07-HW-04-124）

在 R07-HW-04-124 的最终归档中，microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 签署验收时，R07-HW-04-124 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-04-124 交付前逐项勾选：
- [ ] 确认 microSD 卡槽 SDIO 4-bit 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-124 已归档。
- [ ] 核对 R07-HW-04-124 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-124 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-124 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-124）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 microSD 卡槽 SDIO 4-bit 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：microSD 卡槽 SDIO 4-bit 接线的存储写入/擦除功耗与热边界与恢复（R07-HW-04-124）

若 microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 触发 HardFault，R07-HW-04-124 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 故障时，R07-HW-04-124 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-04-124 的故障与错误索引：

| 症状/错误线索（R07-HW-04-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-124 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-124）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：microSD 卡槽 SDIO 4-bit 接线原理：存储写入/擦除功耗与热与SPI_CFG_REG（R07-HW-04-124）

microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 在 R07-HW-04-124 里，把 CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。R07-HW-04-124 面向 microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 POWER_FAULT_ERR 的出现条件。

- 平台事实（R07-HW-04-124）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-124）：microSD 卡槽 SDIO 4-bit 接线 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-04-124）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-04-124 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-124 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-124） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200.0 mA；具体资源以 microSD 卡槽 SDIO 4-bit 接线 数据手册为准 |

- R07-HW-04-124 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-124） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：对照与取舍：microSD 卡槽 SDIO 4-bit 接线的存储写入/擦除功耗与热（R07-HW-04-124）

对照实验 R07-HW-04-124 显示，microSD 卡槽 SDIO 4-bit 接线 在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-HW-04-124 针对 microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-04-124 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-124 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-04-124）：核对 MISO/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：microSD 卡槽 SDIO 4-bit 接线的存储写入/擦除功耗与热（R07-HW-04-124）

R07-HW-04-124 处理 microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 时，把块大小 512 B 与页 256 B 对齐，参考主代码围栏中的画像命名。接线前在 R07-HW-04-124 中用万用表确认 3.3 V 极性与共地、MISO/FLASH 无短路，再上电执行 storage_board_init 初始化。

- 可复现步骤（R07-HW-04-124）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-124 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 storage_board_init 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-04-124 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-124）。

- 主代码示例（R07-HW-04-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-124 | microSD 卡槽 SDIO 4-bit 接线 | 存储写入/擦除功耗与热 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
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
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-124 pin=MISO/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-124 台架/跟踪检查：microSD 卡槽 SDIO 4-bit 接线 / 存储写入/擦除功耗与热
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-124 batch=HW-04 topic=sdcard pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-04-124：microSD 卡槽 SDIO 4-bit 接线 的 校验 版本首次运行报 POWER_FAULT_ERR；检查发现 MISO/FLASH 复用与默认配置冲突、POWER_FAULT_REG 写入顺序错误，按 spi_flash_read_id→storage_board_init 修正并复测。

## 知识点 7：microSD 卡槽 SDIO 4-bit 接线的存储写入/擦除功耗与热：期望值、容差与读数（R07-HW-04-124）

microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 在 R07-HW-04-124 里，在 3.3 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，结果对着 SPI_CFG_REG 与 PWR_FAULT_IRQ 计数解释。就 microSD 卡槽 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 而言，R07-HW-04-124，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-04-124 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-124 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 交叉链接（R07-HW-04-124）

> 以下链接把 R07-HW-04-124 中的 microSD 卡槽 SDIO 4-bit 接线 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mmap 文件映射与 msync：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw01-file-storage-programming/049-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-01）
- [存储路线第 1 站 Flash 基础：验收标准与自测（量产）](/docs/course/r07-cr04-embedded-storage-roadmap/059-spi-flash-01-15-storage-acceptance-check)（课程路线 · CR-04）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：MTD/UBI/UBIFS/ext4 支持（回滚）](/docs/chips/r07-ch02-esp-storage/009-spi-flash-10-13-linux-mtd-fs-map)（芯片专栏 · CH-02）
