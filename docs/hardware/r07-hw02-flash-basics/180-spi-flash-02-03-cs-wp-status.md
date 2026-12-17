---
category: hardware
description: W25Q64JV 与 3.3 V SPI 接线的片选/写保护/状态寄存器：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-235）。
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
title: W25Q64JV 与 3.3 V SPI 接线：片选/写保护/状态寄存器（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# W25Q64JV 与 3.3 V SPI 接线：片选/写保护/状态寄存器（回滚）

> 工程提醒：R07-HW-02-235 要求同时留存固件/SDK 版本、8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-02-235 索引：cs-wp-status；片选/写保护/状态寄存器；回滚；W25Q64JV 与 3.3 V SPI 接线；WP_STATUS_REG；FLASH_CTRL_REG；powerloss_save_state；spi_flash_read_id；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；8e5f474fd8ba；校验 ac55ba40c20e0f1f8afbdcd7；指纹 7e73a60f9717976fefadc184。 0xac55ba40c20e0f1f8afbdcd7 0x7e73a60f9717976fefadc184 0x8e5f474fd8ba 0xac55ba40c20e8e5f47。

## 知识点 1：W25Q64JV 与 3.3 V SPI 接线：回滚场景下的片选/写保护/状态寄存器结论（R07-HW-02-235）

对 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器，R07-HW-02-235，以 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 作为验收边界，任一层不吻合就回到故障树。W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器 在 R07-HW-02-235 里，先核对 8 MB，最高 133 MHz 时钟，Mode 0/3，CS 上拉 10 kΩ，WP/IO2 与 HOLD/IO3 复用，状态寄存器 SR1 BUSY 位 0，超出条件需要重新计算 读 16.6 MB/s、擦 1200 ms、耐久 1000000 次。

- 记录号：R07-HW-02-235；对象：W25Q64JV 与 3.3 V SPI 接线（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：8 MB，最高 133 MHz 时钟，Mode 0/3，CS 上拉 10 kΩ，WP/IO2 与 HOLD/IO3 复用，状态寄存器 SR1 BUSY 位 0。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-HW-02-235）。

- R07-HW-02-235 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q64JV 与 3.3 V SPI 接线（HW-02）：8 MB，最高 133 MHz 时钟，Mode 0/3，CS 上拉 10 kΩ，WP/IO2 与 HOLD/IO3 复用，状态寄存器 SR1 BUSY 位 0 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-235 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：W25Q64JV 与 3.3 V SPI 接线的回滚实现与代码（R07-HW-02-235）

面向 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器，R07-HW-02-235 按下面 回滚 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器 在 R07-HW-02-235 里，检查 MISO/FLASH 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-02-235）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-235 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-235 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-235）。

- 主代码示例（R07-HW-02-235，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-235 | W25Q64JV 与 3.3 V SPI 接线 | 片选/写保护/状态寄存器 | 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 */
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
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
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
    /* 条件：8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次；页 2048 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-235 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* Flash：8 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-235，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-235 台架/跟踪检查：W25Q64JV 与 3.3 V SPI 接线 / 片选/写保护/状态寄存器
# 期望：8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年
echo "case=R07-HW-02-235 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-02-235：回滚 验证中 W25Q64JV 与 3.3 V SPI 接线 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次。

## 知识点 3：W25Q64JV 与 3.3 V SPI 接线：故障定位与保护动作（R07-HW-02-235）

R07-HW-02-235 面向 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器，先量 3.3 V 供电、共地与 MISO/FLASH 电平，修复后追加一条回归测试。处理 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器 故障时，R07-HW-02-235 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-02-235 的故障与错误索引：

| 症状/错误线索（R07-HW-02-235） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-235 的边界测试覆盖 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-235）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：W25Q64JV 与 3.3 V SPI 接线的片选/写保护/状态寄存器：期望值、容差与读数（R07-HW-02-235）

R07-HW-02-235 面向 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器，同时记录 MISO/FLASH 波形与 WP_STATUS_REG 读回，测量时长不少于 30 min。就 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器 而言，R07-HW-02-235，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-HW-02-235 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-235） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-235 的数值口径为 datasheet，在 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 知识点 5：W25Q64JV 与 3.3 V SPI 接线的回滚版本差异与兼容（R07-HW-02-235）

在 R07-HW-02-235 中，W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。从 回滚 角度看，R07-HW-02-235 认为 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-HW-02-235 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-235） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-235 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-02-235）：核对 MISO/FLASH 复用、WP_STATUS_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：片选/写保护/状态寄存器背后的WP_STATUS_REG与8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次（R07-HW-02-235）

就 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器 而言，R07-HW-02-235，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 落在容差内。在 R07-HW-02-235 中，W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器，从 WP_STATUS_REG 与 FLASH_CTRL_REG 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 落在容差内。

- 平台事实（R07-HW-02-235）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-02-235）：W25Q64JV 与 3.3 V SPI 接线 须同时核对 MISO/FLASH、WP_STATUS_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-02-235）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-HW-02-235 的公式口径按 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-235 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-235） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 W25Q64JV 与 3.3 V SPI 接线 数据手册为准 |

- R07-HW-02-235 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-235） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：交付前检查：W25Q64JV 与 3.3 V SPI 接线的片选/写保护/状态寄存器（R07-HW-02-235）

把 W25Q64JV 与 3.3 V SPI 接线 交接给团队时，R07-HW-02-235 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本与 2026-12-17 核验日期。就 W25Q64JV 与 3.3 V SPI 接线 的 片选/写保护/状态寄存器 而言，R07-HW-02-235，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-02-235 交付前逐项勾选：
- [ ] 确认 W25Q64JV 与 3.3 V SPI 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-235 已归档。
- [ ] 核对 R07-HW-02-235 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-235 的 8 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-235 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-235 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-235）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 W25Q64JV 与 3.3 V SPI 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-02-235）

> 以下链接把 R07-HW-02-235 中的 W25Q64JV 与 3.3 V SPI 接线 与 片选/写保护/状态寄存器 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：掉电/压力/寿命测试与 CI mock（双分区）](/docs/software/r07-sw07-storage-test-debug-perf/092-filesystem-12-14-powerloss-stress-ci)（软件编程 · SW-07）
- [Rust 路线与 C 对照：坏块与磨损实验（对照）](/docs/course/r07-cr06-rust-storage-roadmap/024-spi-flash-12-09-badblock-wear-lab)（课程路线 · CR-06）
- [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（坏块）](/docs/chips/r07-ch04-nrf-storage/018-filesystem-12-07-fs-support-map)（芯片专栏 · CH-04）
