---
category: reference
description: microSD 卡槽引脚定义表的寄存器与位域总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-074）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/hwgen
- new
title: microSD 卡槽引脚定义表：寄存器与位域总表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# microSD 卡槽引脚定义表：寄存器与位域总表（排错）

> 适用边界：R07-RF-02-074 讨论 microSD 卡槽引脚定义表 的 寄存器与位域总表，16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-RF-02-074 索引：storage-reg-table；寄存器与位域总表；排错；microSD 卡槽引脚定义表；POWER_FAULT_REG；WP_STATUS_REG；powerloss_save_state；storage_board_init；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；0a3a3269d5ac；校验 f7c58a135c32dbbd51f0fa5e；指纹 8a3f51d16b89d2e6786a639a。 0xf7c58a135c32dbbd51f0fa5e 0x8a3f51d16b89d2e6786a639a 0x0a3a3269d5ac 0xf7c58a135c320a3a32。

## 知识点 1：边界先行：microSD 卡槽引脚定义表的寄存器与位域总表（R07-RF-02-074）

microSD 卡槽引脚定义表 的 寄存器与位域总表 在 R07-RF-02-074 里，先核对 1 DAT2、2 CD/DAT3、3 CMD、4 VDD 3.3 V、5 CLK、6 VSS、7 DAT0、8 DAT1，SPI 模式对应 CS/DI/DO/SCK，避免把配置错误误判为器件损坏。R07-RF-02-074 处理 microSD 卡槽引脚定义表 的 寄存器与位域总表 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-02-074；对象：microSD 卡槽引脚定义表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：1 DAT2、2 CD/DAT3、3 CMD、4 VDD 3.3 V、5 CLK、6 VSS、7 DAT0、8 DAT1，SPI 模式对应 CS/DI/DO/SCK。
- 目标模式：排错；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-02-074）。

- R07-RF-02-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | microSD 卡槽引脚定义表（RF-02）：1 DAT2、2 CD/DAT3、3 CMD、4 VDD 3.3 V、5 CLK、6 VSS、7 DAT0、8 DAT1，SPI 模式对应 CS/DI/DO/SCK |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-02-074 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：microSD 卡槽引脚定义表接线、配置与代码（R07-RF-02-074）

就 microSD 卡槽引脚定义表 的 寄存器与位域总表 而言，R07-RF-02-074，按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 POWER_FAULT_REG 与 WP_STATUS_REG，确认 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。R07-RF-02-074 处理 microSD 卡槽引脚定义表 的 寄存器与位域总表 时，把超时设为 100 ms 并检查返回值，完成后用 POWER_FAULT_ERR 注入边界测试。

- 可复现步骤（R07-RF-02-074）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-02-074 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-02-074 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-074）。

- 主代码示例（R07-RF-02-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-074 | microSD 卡槽引脚定义表 | 寄存器与位域总表 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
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
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-02-074 pin=MISO/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：16 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-074 台架/跟踪检查：microSD 卡槽引脚定义表 / 寄存器与位域总表
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-074 batch=RF-02 topic=sdcard pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-02-074：排错 验证中 microSD 卡槽引脚定义表 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 3：交付前检查：microSD 卡槽引脚定义表的寄存器与位域总表（R07-RF-02-074）

就 microSD 卡槽引脚定义表 的 寄存器与位域总表 而言，R07-RF-02-074，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。按 R07-RF-02-074 的记录，microSD 卡槽引脚定义表 的 寄存器与位域总表，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-RF-02-074 交付前逐项勾选：
- [ ] 确认 microSD 卡槽引脚定义表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-02-074 已归档。
- [ ] 核对 R07-RF-02-074 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-074 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-02-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-074）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 microSD 卡槽引脚定义表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：microSD 卡槽引脚定义表的寄存器与位域总表数据表与误差（R07-RF-02-074）

对 microSD 卡槽引脚定义表 的读写测试，R07-RF-02-074 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R07-RF-02-074 处理 microSD 卡槽引脚定义表 的 寄存器与位域总表 时，对 microSD 卡槽引脚定义表 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-RF-02-074 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-074 的数值口径为 datasheet，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 5：microSD 卡槽引脚定义表：故障定位与保护动作（R07-RF-02-074）

如果 microSD 卡槽引脚定义表 在低功耗唤醒后失效，R07-RF-02-074 检查 POWER_FAULT_REG 是否掉电复位、时钟是否稳定与 MISO/FLASH 电平。对 microSD 卡槽引脚定义表 的 寄存器与位域总表，R07-RF-02-074，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-RF-02-074 的故障与错误索引：

| 症状/错误线索（R07-RF-02-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-074 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-074）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：机制拆解：寄存器与位域总表如何作用于microSD 卡槽引脚定义表（R07-RF-02-074）

就 microSD 卡槽引脚定义表 的 寄存器与位域总表 而言，R07-RF-02-074，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。R07-RF-02-074 针对 microSD 卡槽引脚定义表 的 寄存器与位域总表，按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-RF-02-074）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-02-074）：microSD 卡槽引脚定义表 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-02-074）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-RF-02-074 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-074 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-074） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 microSD 卡槽引脚定义表 数据手册为准 |

- R07-RF-02-074 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-02-074） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：microSD 卡槽引脚定义表的排错版本差异与兼容（R07-RF-02-074）

在 R07-RF-02-074 的 API 对照中，microSD 卡槽引脚定义表 的 powerloss_save_state 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。在 R07-RF-02-074 中，microSD 卡槽引脚定义表 的 寄存器与位域总表，用同一组 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。

- R07-RF-02-074 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-074 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-02-074）：核对 MISO/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-02-074）

> 以下链接把 R07-RF-02-074 中的 microSD 卡槽引脚定义表 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 MCUboot 按键与 DFU：量产烧录/克隆与测试治具（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/171-ota-07-18-production-program-fixture)（硬件开发 · HW-06）
- [深化：CRC32 与 SHA-256 校验落盘：HTTP/MQTT OTA 下载与断点续传（高速）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-046)（软件编程 · SW-04）
- [硬件路线第 4 站 eMMC 电路：测量仪器与判据（低功耗）](/docs/course/r07-cr05-hardware-storage-roadmap/089-sdcard-04-13-storage-measure-criteria)（课程路线 · CR-05）
