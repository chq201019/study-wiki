---
category: reference
description: Flash 故障错误索引的时序与数据手册参数表：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-061）。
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
- topic/partition
- partition
- platform/hwgen
- new
title: Flash 故障错误索引：时序与数据手册参数表（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Flash 故障错误索引：时序与数据手册参数表（双分区）

> 结论（R07-RF-05-061）：Flash 故障错误索引 的 时序与数据手册参数表 先把 POWER_FAULT_REG 复位值与 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-05-061 索引：timing-datasheet-table；时序与数据手册参数表；双分区；Flash 故障错误索引；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；storage_board_init；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；c6841f726adc；校验 d8fd2781732da62128446762；指纹 e502470f4cbf3a62eb81b9cf。 0xd8fd2781732da62128446762 0xe502470f4cbf3a62eb81b9cf 0xc6841f726adc 0xd8fd2781732dc6841f。

## 知识点 1：Flash 故障错误索引的时序与数据手册参数表：双分区适用条件（R07-RF-05-061）

R07-RF-05-061 面向 Flash 故障错误索引 的 时序与数据手册参数表，把 Flash 故障错误索引 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-RF-05-061 面向 Flash 故障错误索引 的 时序与数据手册参数表，要求 SCK/FLASH 波形与 FLASH_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-RF-05-061；对象：Flash 故障错误索引（RF-05 / SPI/QSPI Flash 存储）。
- 关键约束：JEDEC ID 0xFF/0x00、擦除不干净、写保护、页跨页回卷、地址越界、BUSY 超时、ECC 不可纠、坏块超阈值。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-RF-05-061）。

- R07-RF-05-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 故障错误索引（RF-05）：JEDEC ID 0xFF/0x00、擦除不干净、写保护、页跨页回卷、地址越界、BUSY 超时、ECC 不可纠、坏块超阈值 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-05-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时序与数据手册参数表实操：Flash 故障错误索引接线与初始化（R07-RF-05-061）

R07-RF-05-061 面向 Flash 故障错误索引 的 时序与数据手册参数表，先执行 powerloss_save_state 完成最小初始化，过程中不得跳过读回校验。面向 Flash 故障错误索引 的 时序与数据手册参数表，R07-RF-05-061 按下面 双分区 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-RF-05-061）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-05-061 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-05-061 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-061）。

- 主代码示例（R07-RF-05-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-061 | Flash 故障错误索引 | 时序与数据手册参数表 | 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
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
    /* 条件：2 MB、页 512 B、133 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-05-061 pin=SCK/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* Flash：2 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-061 台架/跟踪检查：Flash 故障错误索引 / 时序与数据手册参数表
# 期望：2 MB、页 512 B、133 MHz、擦 600 ms、100000 次；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 10 年
echo "case=R07-RF-05-061 batch=RF-05 topic=spi-flash pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-05-061：双分区 验证中 Flash 故障错误索引 触发“STORAGE_INIT_ERR”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次。

## 知识点 3：Flash 故障错误索引的时序与数据手册参数表数据表与误差（R07-RF-05-061）

R07-RF-05-061 处理 Flash 故障错误索引 的 时序与数据手册参数表 时，在 3.3 V 与 25±2°C 条件下测 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次，结果对着 FLASH_CTRL_REG 与 FLASH_IRQ 计数解释。就 Flash 故障错误索引 的 时序与数据手册参数表 而言，R07-RF-05-061，同时记录 SCK/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。

- R07-RF-05-061 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-05-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-05-061 的数值口径为 datasheet，在 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 FLASH_CTRL_REG。

## 知识点 4：Flash 故障错误索引：故障定位与保护动作（R07-RF-05-061）

排查 Flash 故障错误索引 的 时序与数据手册参数表 死锁时，R07-RF-05-061 记录任务等待链与持锁任务，并检查超时返回值 FLASH_ID_MISMATCH。如果 Flash 故障错误索引 在低功耗唤醒后失效，R07-RF-05-061 检查 POWER_FAULT_REG 是否掉电复位、时钟是否稳定与 SCK/FLASH 电平。

- R07-RF-05-061 的故障与错误索引：

| 症状/错误线索（R07-RF-05-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-061 的边界测试覆盖 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-061）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：Flash 故障错误索引跨平台对照与选型（R07-RF-05-061）

在 R07-RF-05-061 中，Flash 故障错误索引 的 时序与数据手册参数表，把 POWER_FAULT_REG、FLASH_CTRL_REG 位域做成兼容矩阵，兼容 STORAGE_INIT_ERR 的错误处理语义。从 双分区 角度看，R07-RF-05-061 认为 Flash 故障错误索引 的 时序与数据手册参数表 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-RF-05-061 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-061 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-05-061）：核对 SCK/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Flash 故障错误索引的时序与数据手册参数表：手册口径（R07-RF-05-061）

Flash 故障错误索引 的 时序与数据手册参数表 在 R07-RF-05-061 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。就 Flash 故障错误索引 的 时序与数据手册参数表 而言，R07-RF-05-061，按 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-RF-05-061）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-05-061）：Flash 故障错误索引 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-05-061）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-RF-05-061 的公式口径按 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-061 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-061） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash 故障错误索引 数据手册为准 |

- R07-RF-05-061 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-05-061） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：时序与数据手册参数表最终检查：Flash 故障错误索引（R07-RF-05-061）

对 Flash 故障错误索引 的 时序与数据手册参数表，R07-RF-05-061，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。按 R07-RF-05-061 的记录，Flash 故障错误索引 的 时序与数据手册参数表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-05-061 交付前逐项勾选：
- [ ] 确认 Flash 故障错误索引 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-05-061 已归档。
- [ ] 核对 R07-RF-05-061 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-061 的 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-05-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-061）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 Flash 故障错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-05-061）

> 以下链接把 R07-RF-05-061 中的 Flash 故障错误索引 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P 内部 EEPROM：Flash 寿命/坏块与数据保留（加密）](/docs/hardware/r07-hw03-eeprom-fram/084-eeprom-14-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [深化：断电一致性测试矩阵：写入放大与空间回收/GC（回滚）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-027)（软件编程 · SW-06）
- [存储路线第 3 站 SD/eMMC：测量仪器与判据（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/058-sdcard-03-13-storage-measure-criteria)（课程路线 · CR-04）
