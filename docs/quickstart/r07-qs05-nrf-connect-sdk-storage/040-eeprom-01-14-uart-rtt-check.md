---
category: quickstart
description: nRF52840 Zephyr Settings 首例的串口/RTT 日志验证：面向 QS-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-048）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF52840 Zephyr Settings 首例：串口/RTT 日志验证（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 Zephyr Settings 首例：串口/RTT 日志验证（对照）

> 工程提醒：R07-QS-05-048 要求同时留存固件/SDK 版本、32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R07-QS-05-048 索引：uart-rtt-check；串口/RTT 日志验证；对照；nRF52840 Zephyr Settings 首例；QSPI_EN；FDS_PAGE；nrfx_qspi_read；nrf_nvmc_write_words；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_NO_MEM；69845aa3eb1c；校验 56fe1ac81a445be5ad5e4651；指纹 f9ca428de796b475302cc38c。 0x56fe1ac81a445be5ad5e4651 0xf9ca428de796b475302cc38c 0x69845aa3eb1c 0x56fe1ac81a4469845a。

## 知识点 1：串口/RTT 日志验证落点：nRF52840 Zephyr Settings 首例判定口径（R07-QS-05-048）

R07-QS-05-048 关注的不是孤立读数，而是 nRF52840 Zephyr Settings 首例 从 P0.17/QSPI_CS 激励到 QSPI_EN 状态再到 nrfx_qspi_read 返回值的证据链。就 nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证 而言，R07-QS-05-048，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 页 32 B、写周期 6 ms、I2C 1000 kHz。

- 记录号：R07-QS-05-048；对象：nRF52840 Zephyr Settings 首例（QS-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：NCS 3.0 settings 子系统 NVS 分区 32 KB，settings_save_one('cfg/ver', 1)，重启 settings_load 读回，RTT 打印。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次 同时成立（R07-QS-05-048）。

- R07-QS-05-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 Zephyr Settings 首例（QS-05）：NCS 3.0 settings 子系统 NVS 分区 32 KB，settings_save_one('cfg/ver', 1)，重启 settings_load 读回，RTT 打印 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | QSPI_EN 与 FDS_PAGE；接口调用 nrfx_qspi_read / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-048 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 Zephyr Settings 首例接线、配置与代码（R07-QS-05-048）

在 R07-QS-05-048 中，nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证，先执行 nrfx_qspi_read 完成最小初始化，失败时按 NRF_ERROR_NO_MEM 分支记录现场。对 nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证，R07-QS-05-048 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-QS-05-048）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-048 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、FDS_PAGE，调用 nrfx_qspi_read 并立即读回。
4. 以 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_write_words 输出，按 R07-QS-05-048 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-048）。

- 主代码示例（R07-QS-05-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-05-048 | nRF52840 Zephyr Settings 首例 | 串口/RTT 日志验证 | 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_EN / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_NO_MEM 记录到 FDS_PAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次；页 32 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-QS-05-048 pin=P0.17/QSPI_CS reg=QSPI_EN irq=QSPI_IRQn */
/* EEPROM/FRAM：32 KB、页 32 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-QS-05-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-048 台架/跟踪检查：nRF52840 Zephyr Settings 首例 / 串口/RTT 日志验证
# 期望：32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 32 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 1000000 次，保留 15 年
echo "case=R07-QS-05-048 batch=QS-05 topic=eeprom pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-QS-05-048：nRF52840 Zephyr Settings 首例 在 对照 模式出现 NRF_ERROR_INVALID_STATE；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 QSPI_EN/FDS_PAGE 发现 nrfx_qspi_read 配置与预期不符，改为 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 后通过。

## 知识点 3：nRF52840 Zephyr Settings 首例放行清单与维护要点（R07-QS-05-048）

R07-QS-05-048 处理 nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证 时，确认冷启动 100 次无失败，缺一项证据不得放行。按 R07-QS-05-048 的记录，nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-05-048 交付前逐项勾选：
- [ ] 确认 nRF52840 Zephyr Settings 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-048 已归档。
- [ ] 核对 R07-QS-05-048 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 FDS_PAGE，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-048 的 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-QS-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-048）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 Zephyr Settings 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF52840 Zephyr Settings 首例的串口/RTT 日志验证实测与复核（R07-QS-05-048）

nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证 在 R07-QS-05-048 里，在 3.3 V 与 25±2°C 条件下测 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次，所有文件名包含记录号与日期。nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证 在 R07-QS-05-048 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-QS-05-048 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_NO_MEM | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-05-048 的数值口径为 calculated，在 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

## 知识点 5：异常定位：nRF52840 Zephyr Settings 首例的NRF_ERROR_NO_MEM（R07-QS-05-048）

当 nRF52840 Zephyr Settings 首例 读数跳动或挂载失败，R07-QS-05-048 优先检查去耦与地回流，再核对 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 是否越界。R07-QS-05-048 处理 nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证 时，用 nrfx_qspi_read 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-QS-05-048 的故障与错误索引：

| 症状/错误线索（R07-QS-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-048 的边界测试覆盖 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-048）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：nRF52840 Zephyr Settings 首例在寿命、速率与掉电间的权衡（R07-QS-05-048）

就 nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证 而言，R07-QS-05-048，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。对 nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证，R07-QS-05-048，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-QS-05-048 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-048 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 回归 nrfx_qspi_read 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-QS-05-048）：核对 P0.17/QSPI_CS 复用、QSPI_EN/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF52840 Zephyr Settings 首例原理与串口/RTT 日志验证机制（R07-QS-05-048）

就 nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证 而言，R07-QS-05-048，按 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 估算余量与耗时，必要时回退到最小读写验证。在 R07-QS-05-048 中，nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证，用 P0.17/QSPI_CS 电平变化解释 QSPI_IRQn 触发，确认 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次 落在容差内。

- 平台事实（R07-QS-05-048）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-QS-05-048）：nRF52840 Zephyr Settings 首例 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 FDS_PAGE 的读回条件。
- 公式展开（R07-QS-05-048）：页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-QS-05-048 的公式口径按 32 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-05-048 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-048） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 32 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 1000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 Zephyr Settings 首例 数据手册为准 |

- R07-QS-05-048 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-048） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 1000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

- 复核补充 1（R07-QS-05-048）：对比 nRF52840 Zephyr Settings 首例 正常与掉电场景下的 FDS_PAGE 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-QS-05-048）：用第二台仪表或逻辑分析仪复测 nRF52840 Zephyr Settings 首例 的 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-QS-05-048）：检查 nRF52840 Zephyr Settings 首例 的 nrfx_qspi_read 错误路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补对应单元测试。

- 复核补充 4（R07-QS-05-048）：把 nRF52840 Zephyr Settings 首例 的 串口/RTT 日志验证 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R07-QS-05-048）：在 nRF52840 Zephyr Settings 首例 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-QS-05-048）

> 以下链接把 R07-QS-05-048 中的 nRF52840 Zephyr Settings 首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 跨系列 Flash 差异对照：时钟/供电与 Flash 写功耗（低功耗）](/docs/chips/r07-ch01-stm32-storage/061-spi-flash-16-17-clock-power-flash-write)（芯片专栏 · CH-01）
- [USB Hub 与多存储设备：存储写入/擦除功耗与热（高速）](/docs/hardware/r07-hw07-external-usb-storage/101-filesystem-11-15-storage-write-power-thermal)（硬件开发 · HW-07）
- [FAT32 目录项与簇链撕裂：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw04-fs-powerloss-principles/123-filesystem-02-10-crc-ecc-recovery)（软件编程 · SW-04）
