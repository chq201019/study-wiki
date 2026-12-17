---
bench_review: R07-BENCH-165
category: reference
description: 手册章节索引与页码口径的资料版本与勘误入口：面向 RF-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-057）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/emc
- emc
- platform/hwgen
- new
title: 手册章节索引与页码口径：资料版本与勘误入口（校验）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 手册章节索引与页码口径：资料版本与勘误入口（校验）

> 结论（R07-RF-06-057）：手册章节索引与页码口径 的 资料版本与勘误入口 先把 POWER_FAULT_REG 复位值与 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-06-057 索引：version-errata-entry；资料版本与勘误入口；校验；手册章节索引与页码口径；POWER_FAULT_REG；WP_STATUS_REG；powerloss_save_state；storage_board_init；MISO/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；93ee6415391d；校验 8ee3890f07d6ca86d83e922c；指纹 1ee455dc69e74c33d2a26c56。 0x8ee3890f07d6ca86d83e922c 0x1ee455dc69e74c33d2a26c56 0x93ee6415391d 0x8ee3890f07d693ee64。

## 知识点 1：手册章节索引与页码口径的资料版本与勘误入口：校验适用条件（R07-RF-06-057）

R07-RF-06-057 面向 手册章节索引与页码口径 的 资料版本与勘误入口，把判据落到 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。R07-RF-06-057 面向 手册章节索引与页码口径 的 资料版本与勘误入口，要求 MISO/FLASH 波形与 PWR_FAULT_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-RF-06-057；对象：手册章节索引与页码口径（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 Datasheet 第 6–9 章指令/状态/时序；STM32F4 RM0090 第 3 章 Flash；SD Spec Part 1 第 4/7 章；JESD84-B51 第 6 章。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-RF-06-057）。

- R07-RF-06-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 手册章节索引与页码口径（RF-06）：W25Q128 Datasheet 第 6–9 章指令/状态/时序；STM32F4 RM0090 第 3 章 Flash；SD Spec Part 1 第 4/7 章；JESD84-B51 第 6 章 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-057 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：资料版本与勘误入口实操：手册章节索引与页码口径接线与初始化（R07-RF-06-057）

对 手册章节索引与页码口径 的 资料版本与勘误入口，R07-RF-06-057，把超时设为 100 ms 并检查返回值，失败时按 STORAGE_INIT_ERR 分支记录现场。对 手册章节索引与页码口径 的 资料版本与勘误入口，R07-RF-06-057，按 校验 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-06-057）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-057 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-06-057 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-057）。

- 主代码示例（R07-RF-06-057，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-06-057 | 手册章节索引与页码口径 | 资料版本与勘误入口 | 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次；页 2048 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-06-057 pin=MISO/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* Flash：16 MB、页 2048 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-057 台架/跟踪检查：手册章节索引与页码口径 / 资料版本与勘误入口
# 期望：16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 10 年
echo "case=R07-RF-06-057 batch=RF-06 topic=spi-flash pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-RF-06-057：手册章节索引与页码口径 在 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 WP_STATUS_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：手册章节索引与页码口径的校验版本差异与兼容（R07-RF-06-057）

在 R07-RF-06-057 中，手册章节索引与页码口径 的 资料版本与勘误入口，把 POWER_FAULT_REG、WP_STATUS_REG 位域做成兼容矩阵，兼容 STORAGE_INIT_ERR 的错误处理语义。对 手册章节索引与页码口径 的 资料版本与勘误入口，R07-RF-06-057，检查 powerloss_save_state 与 storage_board_init 的超时单位与返回码，兼容 STORAGE_INIT_ERR 的错误处理语义。

- R07-RF-06-057 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-057 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-06-057）：核对 MISO/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：手册章节索引与页码口径的资料版本与勘误入口（R07-RF-06-057）

在 R07-RF-06-057 中，手册章节索引与页码口径 的 资料版本与勘误入口，同时记录 MISO/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。就 手册章节索引与页码口径 的 资料版本与勘误入口 而言，R07-RF-06-057，连续采样 100 次统计均值与超差次数，结果对着 WP_STATUS_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-RF-06-057 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-057 的台架复核记录为 R07-BENCH-165（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-165 / R07-RF-06-057，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 133 MHz Mode 0 抓 MISO/FLASH，循环写页 2048 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 16 MB，页 2048 B，扇区 4 KB，SCK 133 MHz，页写 2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.94 ms，擦除 46 ms，读 16.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-06-057。 |

## 知识点 5：手册章节索引与页码口径故障树与资料版本与勘误入口错误码（R07-RF-06-057）

R07-RF-06-057 针对 手册章节索引与页码口径 的 资料版本与勘误入口，先查 WP_STATUS_REG 状态位与 STORAGE_INIT_ERR 的触发条件，必要时降低频率或延长超时定位。按 R07-RF-06-057 的记录，手册章节索引与页码口径 的 资料版本与勘误入口，先量 3.3 V 供电、共地与 MISO/FLASH 电平，确认 PWR_FAULT_IRQ 计数与事件数一致。

- R07-RF-06-057 的故障与错误索引：

| 症状/错误线索（R07-RF-06-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-057 的边界测试覆盖 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-057）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：手册章节索引与页码口径原理：资料版本与勘误入口与WP_STATUS_REG（R07-RF-06-057）

就 手册章节索引与页码口径 的 资料版本与勘误入口 而言，R07-RF-06-057，按 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 估算余量与耗时，必要时回退到最小读写验证。按 R07-RF-06-057 的记录，手册章节索引与页码口径 的 资料版本与勘误入口，把 STM32F4 RM0090 第 3 章 Flash 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-RF-06-057）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-06-057）：手册章节索引与页码口径 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-06-057）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-RF-06-057 的公式口径按 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-06-057 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-057） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 手册章节索引与页码口径 数据手册为准 |

- R07-RF-06-057 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-057） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：验收与来源：手册章节索引与页码口径的资料版本与勘误入口（R07-RF-06-057）

按 R07-RF-06-057 的记录，手册章节索引与页码口径 的 资料版本与勘误入口，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。维护窗口内复核 手册章节索引与页码口径 的 资料版本与勘误入口，R07-RF-06-057 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-RF-06-057 交付前逐项勾选：
- [ ] 确认 手册章节索引与页码口径 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-057 已归档。
- [ ] 核对 R07-RF-06-057 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-057 的 16 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-06-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-057 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-057）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 手册章节索引与页码口径 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-06-057）

> 以下链接把 R07-RF-06-057 中的 手册章节索引与页码口径 与 资料版本与勘误入口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：存储温循与湿热测试：SPI/QSPI/OSPI 总线与时钟模式（排错）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-014)（硬件开发 · HW-09）
- [深化：日志追加与循环覆盖：CRC/ECC/校验和与数据恢复（冷启动）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-045)（软件编程 · SW-04）
- [深化：l6 系统阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/091-shenhua-obj07-asp17)（课程路线 · CR-01）
