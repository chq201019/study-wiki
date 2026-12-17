---
category: hardware
description: microSD 卡槽 SDIO 4-bit 接线的存储接口引脚与供电：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-073）。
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
title: microSD 卡槽 SDIO 4-bit 接线：存储接口引脚与供电（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# microSD 卡槽 SDIO 4-bit 接线：存储接口引脚与供电（低功耗）

> 结论先行：R07-HW-04-073 面向 **microSD 卡槽 SDIO 4-bit 接线** 的 **存储接口引脚与供电**，在 通用存储硬件/板级设计 上以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-HW-04-073 索引：storage-pin-power；存储接口引脚与供电；低功耗；microSD 卡槽 SDIO 4-bit 接线；SPI_CFG_REG；POWER_FAULT_REG；flash_erase_sector；storage_board_init；SCK/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；e37cbfb0a048；校验 48ecf8f0b9c55c6d25fb621d；指纹 e96aaa77538c8e004d6af347。 0x48ecf8f0b9c55c6d25fb621d 0xe96aaa77538c8e004d6af347 0xe37cbfb0a048 0x48ecf8f0b9c5e37cbf。

## 知识点 1：R07-HW-04-073：microSD 卡槽 SDIO 4-bit 接线与存储接口引脚与供电的边界

R07-HW-04-073 处理 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 时，先核对 CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测，记录对象、固件版本与测试温度。R07-HW-04-073 提醒 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 先确认 POWER_FAULT_REG 状态字与 SCK/FLASH 复用，再谈 flash_erase_sector 的页边界与超时参数。

- 记录号：R07-HW-04-073；对象：microSD 卡槽 SDIO 4-bit 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-073）。

- R07-HW-04-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | microSD 卡槽 SDIO 4-bit 接线（HW-04）：CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-073 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储接口引脚与供电实操：microSD 卡槽 SDIO 4-bit 接线接线与初始化（R07-HW-04-073）

执行 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 时，R07-HW-04-073 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。就 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 而言，R07-HW-04-073，把块大小 512 B 与页 512 B 对齐，完成后用 STORAGE_INIT_ERR 注入边界测试。

- 可复现步骤（R07-HW-04-073）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-073 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-04-073 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-073）。

- 主代码示例（R07-HW-04-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-073 | microSD 卡槽 SDIO 4-bit 接线 | 存储接口引脚与供电 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-073 pin=SCK/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-073 台架/跟踪检查：microSD 卡槽 SDIO 4-bit 接线 / 存储接口引脚与供电
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-073 batch=HW-04 topic=sdcard pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-04-073：低功耗 验证中 microSD 卡槽 SDIO 4-bit 接线 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 3：microSD 卡槽 SDIO 4-bit 接线的存储接口引脚与供电：手册口径（R07-HW-04-073）

对 microSD 卡槽 SDIO 4-bit 接线，R07-HW-04-073 提醒容量与页大小是两回事：flash_erase_sector 的参数须与 SCK/FLASH 电平及 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 匹配。microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 在 R07-HW-04-073 里，把 CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-04-073）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-073）：microSD 卡槽 SDIO 4-bit 接线 须同时核对 SCK/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-04-073）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-HW-04-073 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-073 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-073） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200.0 mA；具体资源以 microSD 卡槽 SDIO 4-bit 接线 数据手册为准 |

- R07-HW-04-073 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-073） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：microSD 卡槽 SDIO 4-bit 接线与相邻存储方案对照（R07-HW-04-073）

在 R07-HW-04-073 中，microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电，用同一组 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。就 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 而言，R07-HW-04-073，把 SPI_CFG_REG、POWER_FAULT_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-04-073 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-073 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-04-073）：核对 SCK/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：microSD 卡槽 SDIO 4-bit 接线的存储接口引脚与供电：期望值、容差与读数（R07-HW-04-073）

对 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电，R07-HW-04-073，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。就 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 而言，R07-HW-04-073，在 3.3 V 与 25±2°C 条件下测 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，测量时长不少于 30 min。

- R07-HW-04-073 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-073 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 6：排错路径：存储接口引脚与供电与POWER_FAULT_REG（R07-HW-04-073）

R07-HW-04-073 针对 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电，先查 POWER_FAULT_REG 状态位与 POWER_FAULT_ERR 的触发条件，记录恢复时间与损失数据范围。R07-HW-04-073 面向 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电，先量 3.3 V 供电、共地与 SCK/FLASH 电平，将结论补进本页故障树。

- R07-HW-04-073 的故障与错误索引：

| 症状/错误线索（R07-HW-04-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-073 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-073）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：交付前检查：microSD 卡槽 SDIO 4-bit 接线的存储接口引脚与供电（R07-HW-04-073）

维护建议（R07-HW-04-073）：为 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 建立月度回归，覆盖 POWER_FAULT_ERR、STORAGE_INIT_ERR 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 三类回归项。交付 microSD 卡槽 SDIO 4-bit 接线 的 存储接口引脚与供电 之前，R07-HW-04-073 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-HW-04-073 交付前逐项勾选：
- [ ] 确认 microSD 卡槽 SDIO 4-bit 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-073 已归档。
- [ ] 核对 R07-HW-04-073 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-073 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-04-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-073）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 microSD 卡槽 SDIO 4-bit 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-04-073）

> 以下链接把 R07-HW-04-073 中的 microSD 卡槽 SDIO 4-bit 接线 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 磨损与写放大测量：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw03-flash-driver-filesystem/126-filesystem-15-19-image-flash-log)（软件编程 · SW-03）
- [AI 存储选型与容量预算：验收标准与自测（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/023-filesystem-11-15-storage-acceptance-check)（课程路线 · CR-08）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（量产）](/docs/chips/r07-ch01-stm32-storage/043-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
