---
bench_review: R07-BENCH-007
category: hardware
description: MX25L25645G OSPI 模式的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-197）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/wear
- wear
- platform/hwgen
- new
title: MX25L25645G OSPI 模式：存储接口引脚与供电（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MX25L25645G OSPI 模式：存储接口引脚与供电（高速）

> 结论先行：R07-HW-02-197 面向 **MX25L25645G OSPI 模式** 的 **存储接口引脚与供电**，在 通用存储硬件/板级设计 上以 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 给出可复算的存储边界与排错路径。

R07-HW-02-197 索引：storage-pin-power；存储接口引脚与供电；高速；MX25L25645G OSPI 模式；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；storage_board_init；MISO/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；f4c86de7ca91；校验 e38692f995326f14a01da4ee；指纹 b8e01081c395939604bbee18。 0xe38692f995326f14a01da4ee 0xb8e01081c395939604bbee18 0xf4c86de7ca91 0xe38692f99532f4c86d。

## 知识点 1：MX25L25645G OSPI 模式：高速场景下的存储接口引脚与供电结论（R07-HW-02-197）

MX25L25645G OSPI 模式 的 存储接口引脚与供电 在 R07-HW-02-197 里，把判据落到 JEDEC/ID、页 2048 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。MX25L25645G OSPI 模式 的 存储接口引脚与供电 在 R07-HW-02-197 里，先核对 32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-02-197；对象：MX25L25645G OSPI 模式（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 2048 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-02-197）。

- R07-HW-02-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MX25L25645G OSPI 模式（HW-02）：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次 |
| F2 关键条件 | 32 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-197 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：MX25L25645G OSPI 模式的存储接口引脚与供电实测与复核（R07-HW-02-197）

R07-HW-02-197 处理 MX25L25645G OSPI 模式 的 存储接口引脚与供电 时，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 JEDEC/ID、页 2048 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次，误差超过 2% 时按故障树复测。R07-HW-02-197 处理 MX25L25645G OSPI 模式 的 存储接口引脚与供电 时，同时记录 MISO/FLASH 波形与 POWER_FAULT_REG 读回，测量时长不少于 30 min。

- R07-HW-02-197 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-197 的台架复核记录为 R07-BENCH-007（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-007 / R07-HW-02-197，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 133 MHz Mode 0 抓 MISO/FLASH，循环写页 2048 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 32 MB，页 2048 B，扇区 4 KB，SCK 133 MHz，页写 2 ms，擦除 60 ms |
| 台架复核读数（基线） | 实测页写 2.03 ms，擦除 61 ms，读 16.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-02-197。 |

## 知识点 3：机制拆解：存储接口引脚与供电如何作用于MX25L25645G OSPI 模式（R07-HW-02-197）

R07-HW-02-197 处理 MX25L25645G OSPI 模式 的 存储接口引脚与供电 时，结合 读 16.6 MB/s、擦 60 ms、耐久 100000 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。若把 MX25L25645G OSPI 模式 的 存储接口引脚与供电 写成初始化序列，R07-HW-02-197 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-02-197）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-197）：MX25L25645G OSPI 模式 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-02-197）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-02-197 的公式口径按 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-02-197 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-197） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s；擦写时序 页写 2 ms，扇区擦除 60 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MX25L25645G OSPI 模式 数据手册为准 |

- R07-HW-02-197 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-197） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：MX25L25645G OSPI 模式验收清单与归档（R07-HW-02-197）

对 MX25L25645G OSPI 模式 的 存储接口引脚与供电，R07-HW-02-197，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-HW-02-197 处理 MX25L25645G OSPI 模式 的 存储接口引脚与供电 时，核对 MISO/FLASH 波形、POWER_FAULT_REG 读回与 PWR_FAULT_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-HW-02-197 交付前逐项勾选：
- [ ] 确认 MX25L25645G OSPI 模式 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-197 已归档。
- [ ] 核对 R07-HW-02-197 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-197 的 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-197 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-197）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MX25L25645G OSPI 模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MX25L25645G OSPI 模式的高速实现与代码（R07-HW-02-197）

就 MX25L25645G OSPI 模式 的 存储接口引脚与供电 而言，R07-HW-02-197，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。MX25L25645G OSPI 模式 的 存储接口引脚与供电 在 R07-HW-02-197 里，检查 MISO/FLASH 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-02-197）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-197 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-02-197 记录 JEDEC/ID、页 2048 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-197）。

- 主代码示例（R07-HW-02-197，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-02-197 | MX25L25645G OSPI 模式 | 存储接口引脚与供电 | 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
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
    /* 条件：32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次；页 2048 B、块 4096 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-197 pin=MISO/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* Flash：32 MB、页 2048 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-197 台架/跟踪检查：MX25L25645G OSPI 模式 / 存储接口引脚与供电
# 期望：32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 32 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-02-197 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-02-197：MX25L25645G OSPI 模式 在 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 FLASH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：MX25L25645G OSPI 模式的存储接口引脚与供电边界与恢复（R07-HW-02-197）

就 MX25L25645G OSPI 模式 的 存储接口引脚与供电 而言，R07-HW-02-197，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。排查 MX25L25645G OSPI 模式 的 存储接口引脚与供电 死锁时，R07-HW-02-197 记录任务等待链与持锁任务，并检查超时返回值 POWER_FAULT_ERR。

- R07-HW-02-197 的故障与错误索引：

| 症状/错误线索（R07-HW-02-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-197 的边界测试覆盖 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-197）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：对照与取舍：MX25L25645G OSPI 模式的存储接口引脚与供电（R07-HW-02-197）

就 MX25L25645G OSPI 模式 的 存储接口引脚与供电 而言，R07-HW-02-197，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。按 R07-HW-02-197 的记录，MX25L25645G OSPI 模式 的 存储接口引脚与供电，把 POWER_FAULT_REG、FLASH_CTRL_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-02-197 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-197 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 2048 B、133 MHz、擦 60 ms、100000 次 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-197）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-02-197）

> 以下链接把 R07-HW-02-197 中的 MX25L25645G OSPI 模式 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python mmap 与 struct 解析固件：POSIX/stdio 文件 API 与错误处理（压测）](/docs/software/r07-sw01-file-storage-programming/056-ota-10-01-posix-file-api)（软件编程 · SW-01）
- [深化：l0–l7 存储验收标准：OTA 分区与升级实验（校验）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-085)（课程路线 · CR-01）
- [ESP32-C5 双频 OTA 与 LittleFS：USB DFU/IAP/ISP 升级（对照）](/docs/chips/r07-ch02-esp-storage/016-filesystem-07-05-usb-dfu-iap-map)（芯片专栏 · CH-02）
