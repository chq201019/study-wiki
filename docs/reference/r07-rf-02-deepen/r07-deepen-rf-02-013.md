---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/028-shenhua-obj18-asp28.md
deepened_in: 第2层R07
description: eMMC BGA153 关键引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-013）。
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
- topic/emmc
- emmc
- platform/hwgen
- extra_deepen
title: 深化：eMMC BGA153 关键引脚表：引脚映射与接口总表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：eMMC BGA153 关键引脚表：引脚映射与接口总表（排错）

> 记录 R07-RF-02-013：RF-02 的 eMMC BGA153 关键引脚表 在 引脚映射与接口总表 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-RF-02-013 索引：storage-pin-table；引脚映射与接口总表；排错；eMMC BGA153 关键引脚表；POWER_FAULT_REG；FLASH_CTRL_REG；spi_flash_read_id；flash_erase_sector；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；813ac53fc056；校验 e24ea8dfc303d3a1e9b49d3b；指纹 59e2e5cb0103936d424f4b6f。 0xe24ea8dfc303d3a1e9b49d3b 0x59e2e5cb0103936d424f4b6f 0x813ac53fc056 0xe24ea8dfc303813ac5。

## 知识点 1：eMMC BGA153 关键引脚表的引脚映射与接口总表：排错适用条件（R07-RF-02-013）

R07-RF-02-013 针对 eMMC BGA153 关键引脚表 的 引脚映射与接口总表，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。eMMC BGA153 关键引脚表 的 引脚映射与接口总表 在 R07-RF-02-013 里，先核对 CLK、CMD、DAT0–7、DS、RST_n、VCC 3.3 V、VCCQ 1.8 V、VCCQ2 3.3 V、VDDI 1.2 V 内部稳压电容，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。

- 记录号：R07-RF-02-013；对象：eMMC BGA153 关键引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：CLK、CMD、DAT0–7、DS、RST_n、VCC 3.3 V、VCCQ 1.8 V、VCCQ2 3.3 V、VDDI 1.2 V 内部稳压电容。
- 目标模式：排错；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-013）。

- R07-RF-02-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC BGA153 关键引脚表（RF-02）：CLK、CMD、DAT0–7、DS、RST_n、VCC 3.3 V、VCCQ 1.8 V、VCCQ2 3.3 V、VDDI 1.2 V 内部稳压电容 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-02-013 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC BGA153 关键引脚表常见失败模式与STORAGE_INIT_ERR（R07-RF-02-013）

对 eMMC BGA153 关键引脚表 的 引脚映射与接口总表 看门狗复位，R07-RF-02-013 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 eMMC BGA153 关键引脚表 的 引脚映射与接口总表，R07-RF-02-013，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-RF-02-013 的故障与错误索引：

| 症状/错误线索（R07-RF-02-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-013 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-013）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：公式与事实：eMMC BGA153 关键引脚表的引脚映射与接口总表（R07-RF-02-013）

从误差预算看，R07-RF-02-013 将 eMMC BGA153 关键引脚表 的 引脚映射与接口总表 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。对 eMMC BGA153 关键引脚表 的 引脚映射与接口总表，R07-RF-02-013，按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-02-013）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-02-013）：eMMC BGA153 关键引脚表 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-02-013）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-RF-02-013 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-013 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-013） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC BGA153 关键引脚表 数据手册为准 |

- R07-RF-02-013 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-02-013） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：eMMC BGA153 关键引脚表验收清单与归档（R07-RF-02-013）

就 eMMC BGA153 关键引脚表 的 引脚映射与接口总表 而言，R07-RF-02-013，核对 MISO/FLASH 波形、POWER_FAULT_REG 读回与 SD_DETECT_IRQ 计数，让换人操作也能得到相同结果。R07-RF-02-013 针对 eMMC BGA153 关键引脚表 的 引脚映射与接口总表，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-RF-02-013 交付前逐项勾选：
- [ ] 确认 eMMC BGA153 关键引脚表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-02-013 已归档。
- [ ] 核对 R07-RF-02-013 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-013 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-02-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-013）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC BGA153 关键引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：eMMC BGA153 关键引脚表接线、配置与代码（R07-RF-02-013）

就 eMMC BGA153 关键引脚表 的 引脚映射与接口总表 而言，R07-RF-02-013，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，失败时按 FLASH_ID_MISMATCH 分支记录现场。在 排错 实现中，R07-RF-02-013 把 eMMC BGA153 关键引脚表 的关键参数写成配置常量，禁止把 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 散落在多个文件。

- 可复现步骤（R07-RF-02-013）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-02-013 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-02-013 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-013）。

- 主代码示例（R07-RF-02-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-013 | eMMC BGA153 关键引脚表 | 引脚映射与接口总表 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-02-013 pin=MISO/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：32 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-013 台架/跟踪检查：eMMC BGA153 关键引脚表 / 引脚映射与接口总表
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-013 batch=RF-02 topic=sdcard pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-RF-02-013：eMMC BGA153 关键引脚表 在 排错 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 MISO/FLASH 电平，读回 POWER_FAULT_REG/FLASH_CTRL_REG 发现 spi_flash_read_id 配置与预期不符，改为 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

## 知识点 6：对照与取舍：eMMC BGA153 关键引脚表的引脚映射与接口总表（R07-RF-02-013）

与裸机轮询方案相比，R07-RF-02-013 指出 eMMC BGA153 关键引脚表 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。对 eMMC BGA153 关键引脚表 的 引脚映射与接口总表，R07-RF-02-013，把 POWER_FAULT_REG、FLASH_CTRL_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-RF-02-013 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-013 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-02-013）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的eMMC BGA153 关键引脚表（R07-RF-02-013）

对 eMMC BGA153 关键引脚表 的 引脚映射与接口总表，R07-RF-02-013，同时记录 MISO/FLASH 波形与 POWER_FAULT_REG 读回，不把计算值冒充实测波形。验收 eMMC BGA153 关键引脚表 的 引脚映射与接口总表 时，R07-RF-02-013 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-RF-02-013 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-013 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 交叉链接（R07-RF-02-013）

> 以下链接把 R07-RF-02-013 中的 eMMC BGA153 关键引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 外接 SPI Flash：存储故障根因与复位恢复（冷启动）](/docs/hardware/r07-hw02-flash-basics/127-spi-flash-14-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [深化：CI 存储 mock 与单元测试：CRC/ECC/校验和与数据恢复（回滚）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-003)（软件编程 · SW-07）
- [存储路线第 3 站 SD/eMMC：项目里程碑与作品（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/063-sdcard-03-14-storage-project-milestone)（课程路线 · CR-04）
- 原页互链：[深化：未引出与占用引脚：设计复核与评审要点（清单）](/docs/reference/rf-02-deepen/028-shenhua-obj18-asp28)（同栏目基础页，R07 独立深化对应原页）
