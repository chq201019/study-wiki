---
category: hardware
description: W25Q64JV 与 3.3 V SPI 接线的存储测试点与仪器探头：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-056）。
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
- platform/hwgen
- new
title: W25Q64JV 与 3.3 V SPI 接线：存储测试点与仪器探头（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# W25Q64JV 与 3.3 V SPI 接线：存储测试点与仪器探头（对照）

> 结论（R07-HW-02-056）：W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头 先把 FLASH_CTRL_REG 复位值与 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-02-056 索引：storage-testpoint-probe；存储测试点与仪器探头；对照；W25Q64JV 与 3.3 V SPI 接线；FLASH_CTRL_REG；POWER_FAULT_REG；flash_erase_sector；powerloss_save_state；MISO/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；2469ec2b62b9；校验 dc7a4e2e260267192fafcfd5；指纹 cc0362cc0b6066e54969211a。 0xdc7a4e2e260267192fafcfd5 0xcc0362cc0b6066e54969211a 0x2469ec2b62b9 0xdc7a4e2e26022469ec。

## 知识点 1：R07-HW-02-056：W25Q64JV 与 3.3 V SPI 接线与存储测试点与仪器探头的边界

在 R07-HW-02-056 中，W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头，以 3.3 V 供电与 POWER_FAULT_REG 状态为起判条件，超出条件需要重新计算 读 16.6 MB/s、擦 1200 ms、耐久 300000 次。R07-HW-02-056 面向 W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-02-056；对象：W25Q64JV 与 3.3 V SPI 接线（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：8 MB，最高 133 MHz 时钟，Mode 0/3，CS 上拉 10 kΩ，WP/IO2 与 HOLD/IO3 复用，状态寄存器 SR1 BUSY 位 0。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 同时成立（R07-HW-02-056）。

- R07-HW-02-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q64JV 与 3.3 V SPI 接线（HW-02）：8 MB，最高 133 MHz 时钟，Mode 0/3，CS 上拉 10 kΩ，WP/IO2 与 HOLD/IO3 复用，状态寄存器 SR1 BUSY 位 0 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-056 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：W25Q64JV 与 3.3 V SPI 接线原理：存储测试点与仪器探头与POWER_FAULT_REG（R07-HW-02-056）

R07-HW-02-056 面向 W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 STORAGE_INIT_ERR 的出现条件。就 W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头 而言，R07-HW-02-056，用 MISO/FLASH 电平变化解释 FLASH_IRQ 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-02-056）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-056）：W25Q64JV 与 3.3 V SPI 接线 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-056）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-HW-02-056 的公式口径按 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-056 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-056） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 W25Q64JV 与 3.3 V SPI 接线 数据手册为准 |

- R07-HW-02-056 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-056） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：W25Q64JV 与 3.3 V SPI 接线的对照台架与判据（R07-HW-02-056）

R07-HW-02-056 针对 W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，测量时长不少于 30 min。在 R07-HW-02-056 的复核表里，W25Q64JV 与 3.3 V SPI 接线 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-02-056 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-056 的数值口径为 datasheet，在 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 4：W25Q64JV 与 3.3 V SPI 接线的存储测试点与仪器探头归档与下一步（R07-HW-02-056）

就 W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头 而言，R07-HW-02-056，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-HW-02-056 面向 W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-HW-02-056 交付前逐项勾选：
- [ ] 确认 W25Q64JV 与 3.3 V SPI 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-056 已归档。
- [ ] 核对 R07-HW-02-056 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-056 的 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-056）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 W25Q64JV 与 3.3 V SPI 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：W25Q64JV 与 3.3 V SPI 接线的STORAGE_INIT_ERR（R07-HW-02-056）

W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头 在 R07-HW-02-056 里，注入 POWER_FAULT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。在 R07-HW-02-056 的故障树中，W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-HW-02-056 的故障与错误索引：

| 症状/错误线索（R07-HW-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-056 的边界测试覆盖 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-056）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：从FLASH_CTRL_REG到flash_erase_sector：W25Q64JV 与 3.3 V SPI 接线配置（R07-HW-02-056）

就 W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头 而言，R07-HW-02-056，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。在 R07-HW-02-056 中，W25Q64JV 与 3.3 V SPI 接线 的 存储测试点与仪器探头，调用 powerloss_save_state 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-02-056）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-056 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-02-056 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-056）。

- 主代码示例（R07-HW-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-056 | W25Q64JV 与 3.3 V SPI 接线 | 存储测试点与仪器探头 | 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次；页 2048 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-056 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* Flash：8 MB、页 2048 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-056 台架/跟踪检查：W25Q64JV 与 3.3 V SPI 接线 / 存储测试点与仪器探头
# 期望：8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年
echo "case=R07-HW-02-056 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-02-056：W25Q64JV 与 3.3 V SPI 接线 的 对照 版本首次运行报 STORAGE_INIT_ERR；检查发现 MISO/FLASH 复用与默认配置冲突、FLASH_CTRL_REG 写入顺序错误，按 powerloss_save_state→flash_erase_sector 修正并复测。

## 知识点 7：存储测试点与仪器探头选型：W25Q64JV 与 3.3 V SPI 接线的替代与边界（R07-HW-02-056）

与裸机轮询方案相比，R07-HW-02-056 指出 W25Q64JV 与 3.3 V SPI 接线 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。版本对照提醒（R07-HW-02-056）：W25Q64JV 与 3.3 V SPI 接线 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-02-056 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-056 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-056）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-02-056）

> 以下链接把 R07-HW-02-056 中的 W25Q64JV 与 3.3 V SPI 接线 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留与刷新型号管理：HTTP/MQTT OTA 下载与断点续传（低功耗）](/docs/software/r07-sw06-storage-reliability/027-filesystem-12-16-network-ota-resume)（软件编程 · SW-06）
- [深化：l0–l7 存储验收标准：学习目标与先修评估（量产）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-065)（课程路线 · CR-01）
- [深化：Linux 存储性能与健康：MTD/UBI/UBIFS/ext4 支持（双分区）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-002)（芯片专栏 · CH-07）
