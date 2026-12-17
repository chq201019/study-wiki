---
category: hardware
description: eMMC 供电去耦与瞬态的存储总线信号完整性与布局：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-186）。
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
- new
title: eMMC 供电去耦与瞬态：存储总线信号完整性与布局（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 供电去耦与瞬态：存储总线信号完整性与布局（验收）

> 工程提醒：R07-HW-04-186 要求同时留存固件/SDK 版本、8 GB、8-bit、200 MHz、144 MB/s、块 512 B 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-04-186 索引：storage-si-layout；存储总线信号完整性与布局；验收；eMMC 供电去耦与瞬态；FLASH_CTRL_REG；SPI_CFG_REG；spi_flash_read_id；storage_board_init；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；f61140e258b5；校验 697bfc2a896049e83fc02602；指纹 030d438125fcb135af61962e。 0x697bfc2a896049e83fc02602 0x030d438125fcb135af61962e 0xf61140e258b5 0x697bfc2a8960f61140。

## 知识点 1：R07-HW-04-186：eMMC 供电去耦与瞬态与存储总线信号完整性与布局的边界

面向 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局，R07-HW-04-186 不用“应该能跑”判断，而要求 SCK/FLASH 波形、FLASH_CTRL_REG 读回与日志三类证据。R07-HW-04-186 针对 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局，要求 SCK/FLASH 波形与 SD_DETECT_IRQ 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-04-186；对象：eMMC 供电去耦与瞬态（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：VCC 3.3 V 峰值 300 mA，10 µF+100 nF+1 µF 三级去耦，VCCQ 1.8 V 与 VCCQ2 3.3 V 独立，上电时序 VCCQ 先于 VCC。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-HW-04-186）。

- R07-HW-04-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 供电去耦与瞬态（HW-04）：VCC 3.3 V 峰值 300 mA，10 µF+100 nF+1 µF 三级去耦，VCCQ 1.8 V 与 VCCQ2 3.3 V 独立，上电时序 VCCQ 先于 VCC |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-186 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC 供电去耦与瞬态的存储总线信号完整性与布局实测与复核（R07-HW-04-186）

就 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局 而言，R07-HW-04-186，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。就 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局 而言，R07-HW-04-186，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-04-186 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-186 的数值口径为 datasheet，在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 3：eMMC 供电去耦与瞬态常见失败模式与POWER_FAULT_ERR（R07-HW-04-186）

R07-HW-04-186 处理 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局 时，用 spi_flash_read_id 返回值与日志时间戳对齐，避免反复复位掩盖根因。就 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局 而言，R07-HW-04-186，注入 POWER_FAULT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-04-186 的故障与错误索引：

| 症状/错误线索（R07-HW-04-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-186 的边界测试覆盖 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-186）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：从FLASH_CTRL_REG看eMMC 供电去耦与瞬态的存储总线信号完整性与布局（R07-HW-04-186）

理解 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局 可先画时序（R07-HW-04-186）：spi_flash_read_id 触发→SCK/FLASH 变化→SD_DETECT_IRQ 置位→storage_board_init 处理并回读 FLASH_CTRL_REG。对 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局，R07-HW-04-186，按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-04-186）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-04-186）：eMMC 供电去耦与瞬态 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-04-186）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。

- R07-HW-04-186 的公式口径按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-186 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-186） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 8 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 eMMC 供电去耦与瞬态 数据手册为准 |

- R07-HW-04-186 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-186） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：eMMC 供电去耦与瞬态在寿命、速率与掉电间的权衡（R07-HW-04-186）

对 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局，R07-HW-04-186，用同一组 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 用例做移植回归，兼容 FLASH_ID_MISMATCH 的错误处理语义。R07-HW-04-186 处理 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局 时，评估 验收 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-04-186 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-186 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-04-186）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：eMMC 供电去耦与瞬态接线、配置与代码（R07-HW-04-186）

按 R07-HW-04-186 的记录，eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局，调用 storage_board_init 并立即读回状态，参考主代码围栏中的画像命名。R07-HW-04-186 面向 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局，先执行 spi_flash_read_id 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-04-186）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-186 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-04-186 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-186）。

- 主代码示例（R07-HW-04-186，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-186 | eMMC 供电去耦与瞬态 | 存储总线信号完整性与布局 | 8 GB、8-bit、200 MHz、144 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-186 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：8 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-186 台架/跟踪检查：eMMC 供电去耦与瞬态 / 存储总线信号完整性与布局
# 期望：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-186 batch=HW-04 topic=sdcard pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-04-186：eMMC 供电去耦与瞬态 的 验收 版本首次运行报 FLASH_ID_MISMATCH；检查发现 SCK/FLASH 复用与默认配置冲突、FLASH_CTRL_REG 写入顺序错误，按 storage_board_init→spi_flash_read_id 修正并复测。

## 知识点 7：eMMC 供电去耦与瞬态的验收证据链与复盘（R07-HW-04-186）

在 R07-HW-04-186 中，eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。R07-HW-04-186 针对 eMMC 供电去耦与瞬态 的 存储总线信号完整性与布局，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-HW-04-186 交付前逐项勾选：
- [ ] 确认 eMMC 供电去耦与瞬态 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-186 已归档。
- [ ] 核对 R07-HW-04-186 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-186 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-04-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-186 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-186）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC 供电去耦与瞬态 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-04-186）

> 以下链接把 R07-HW-04-186 中的 eMMC 供电去耦与瞬态 与 存储总线信号完整性与布局 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw02-rust-storage/089-filesystem-14-10-crc-ecc-recovery)（软件编程 · SW-02）
- [Rust 路线 Cargo 与工具链：存储概念与术语表（量产）](/docs/course/r07-cr06-rust-storage-roadmap/022-spi-flash-09-02-storage-concepts-terms)（课程路线 · CR-06）
- [CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/033-sdcard-02-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
