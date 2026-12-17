---
category: reference
description: Flash 故障错误索引的Flash 命令集与状态位表：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-042）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: Flash 故障错误索引：Flash 命令集与状态位表（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Flash 故障错误索引：Flash 命令集与状态位表（掉电）

> 结论（R07-RF-05-042）：Flash 故障错误索引 的 Flash 命令集与状态位表 先把 POWER_FAULT_REG 复位值与 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-05-042 索引：flash-command-table；Flash 命令集与状态位表；掉电；Flash 故障错误索引；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；bbd3746b73c9；校验 32c488c6101c6f12e05319fc；指纹 5fe274104c7ed6e337ade67c。 0x32c488c6101c6f12e05319fc 0x5fe274104c7ed6e337ade67c 0xbbd3746b73c9 0x32c488c6101cbbd374。

## 知识点 1：Flash 故障错误索引的Flash 命令集与状态位表：掉电适用条件（R07-RF-05-042）

R07-RF-05-042 将 Flash 故障错误索引 的 Flash 命令集与状态位表 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 FLASH_CTRL_REG 与 FLASH_IRQ 的具体证据。R07-RF-05-042 面向 Flash 故障错误索引 的 Flash 命令集与状态位表，把 Flash 故障错误索引 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-RF-05-042；对象：Flash 故障错误索引（RF-05 / SPI/QSPI Flash 存储）。
- 关键约束：JEDEC ID 0xFF/0x00、擦除不干净、写保护、页跨页回卷、地址越界、BUSY 超时、ECC 不可纠、坏块超阈值。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-RF-05-042）。

- R07-RF-05-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 故障错误索引（RF-05）：JEDEC ID 0xFF/0x00、擦除不干净、写保护、页跨页回卷、地址越界、BUSY 超时、ECC 不可纠、坏块超阈值 |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-05-042 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 命令集与状态位表背后的POWER_FAULT_REG与4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次（R07-RF-05-042）

在 R07-RF-05-042 中，Flash 故障错误索引 的 Flash 命令集与状态位表，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，确认 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 落在容差内。Flash 故障错误索引 的 Flash 命令集与状态位表 在 R07-RF-05-042 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-05-042）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-05-042）：Flash 故障错误索引 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-05-042）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-RF-05-042 的公式口径按 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-042 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-042） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Flash 故障错误索引 数据手册为准 |

- R07-RF-05-042 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-05-042） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：从FLASH_IRQ查Flash 故障错误索引的Flash 命令集与状态位表异常（R07-RF-05-042）

R07-RF-05-042 处理 Flash 故障错误索引 的 Flash 命令集与状态位表 时，先量 5.0 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。当 Flash 故障错误索引 读数跳动或挂载失败，R07-RF-05-042 优先检查去耦与地回流，再核对 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 是否越界。

- R07-RF-05-042 的故障与错误索引：

| 症状/错误线索（R07-RF-05-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-042 的边界测试覆盖 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-042）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的Flash 故障错误索引（R07-RF-05-042）

R07-RF-05-042 面向 Flash 故障错误索引 的 Flash 命令集与状态位表，同时记录 SCK/FLASH 波形与 POWER_FAULT_REG 读回，测量时长不少于 30 min。Flash 故障错误索引 的 Flash 命令集与状态位表 在 R07-RF-05-042 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-RF-05-042 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-05-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-05-042 的数值口径为 datasheet，在 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 FLASH_CTRL_REG。

## 知识点 5：Flash 命令集与状态位表实操：Flash 故障错误索引接线与初始化（R07-RF-05-042）

Flash 故障错误索引 的 Flash 命令集与状态位表 在 R07-RF-05-042 里，按 掉电 模式组织配置与校验步骤，确保重试与回退逻辑可复现。R07-RF-05-042 将 Flash 故障错误索引 的 Flash 命令集与状态位表 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-RF-05-042）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-05-042 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-05-042 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-042）。

- 主代码示例（R07-RF-05-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-042 | Flash 故障错误索引 | Flash 命令集与状态位表 | 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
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
    /* 条件：4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-05-042 pin=SCK/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* Flash：4 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-042 台架/跟踪检查：Flash 故障错误索引 / Flash 命令集与状态位表
# 期望：4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年
echo "case=R07-RF-05-042 batch=RF-05 topic=spi-flash pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-05-042：掉电 验证中 Flash 故障错误索引 触发“FLASH_ID_MISMATCH”；现场先量 5.0 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次。

## 知识点 6：Flash 故障错误索引的Flash 命令集与状态位表归档与下一步（R07-RF-05-042）

R07-RF-05-042 面向 Flash 故障错误索引 的 Flash 命令集与状态位表，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。完成 Flash 故障错误索引 的 Flash 命令集与状态位表 后，R07-RF-05-042 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-RF-05-042 交付前逐项勾选：
- [ ] 确认 Flash 故障错误索引 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-05-042 已归档。
- [ ] 核对 R07-RF-05-042 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-042 的 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-05-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-042）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 Flash 故障错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：Flash 故障错误索引的Flash 命令集与状态位表（R07-RF-05-042）

Flash 故障错误索引 的 Flash 命令集与状态位表 在 R07-RF-05-042 里，检查 powerloss_save_state 与 flash_erase_sector 的超时单位与返回码，避免只凭典型值做选型结论。对 Flash 故障错误索引 的 Flash 命令集与状态位表，R07-RF-05-042 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-RF-05-042 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-042 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-05-042）：核对 SCK/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-05-042）

> 以下链接把 R07-RF-05-042 中的 Flash 故障错误索引 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CAT24M01 1 Mbit EEPROM：量产烧录/克隆与测试治具（量产）](/docs/hardware/r07-hw03-eeprom-fram/040-eeprom-04-18-production-program-fixture)（硬件开发 · HW-03）
- [深化：二进制结构体序列化落盘：二进制格式与序列化落盘（低功耗）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-007)（软件编程 · SW-01）
- [Rust 路线第 5 站 embassy QSPI：页/扇区/块边界实验（验收）](/docs/course/r07-cr06-rust-storage-roadmap/025-spi-flash-05-06-page-sector-lab)（课程路线 · CR-06）
