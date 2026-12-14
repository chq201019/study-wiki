# 第 29 轮 E1 记录：STM32 三页外设补成完整一课

分支 `kettu/session-c92b70-expand-existing-21`。只改 round-029.json 分给 E1 的 3 个文件，加本记录。未碰 `sidebars.ts`、未新增/删除页面（docs 仍 754）、未改 `round-029.json` 与台账。

## 交付页面（gate 口径：frontmatter 后非空行）

| 页面 | 原 | 现 | 目标 | mermaid | 表格 | 带语言代码块 | 参考资料 | description |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chips/stm32/usb-cdc.mdx | 193 | 358 | 280～340（硬上限 450） | 2 | 8 | 10 | 4 | 60 字 |
| chips/stm32/flash-eeprom.mdx | 234 | 415 | 280～340 | 1 | 12 | 16 | 4 | 65 字 |
| chips/stm32/can.mdx | 220 | 431 | 280～340 | 1 | 15 | 15 | 3 | 59 字 |

三页都超过 340 的软目标、在 450 硬上限内：round-029 的 focus 每页列了 9～11 项，全部落页后压不到 340；未删既有小节，也未为凑行数灌水（新增段落均可指到手册章节）。三页保留原 id、文件名与 sidebar_position，标题未改；正文无半角 ~、无 `<!-- -->`、无 TODO/占位，admonition 全为 `:::tip[标题]` / `:::warning[标题]` / `:::danger[标题]`，标题无跳级。

## 各页补了什么

### usb-cdc（193 → 358）

- 新增「本课目标」tip（5 条）与「原理：全速 USB 是怎么传数据的」：NRZI、连续 6 个 1 后插 0 的位填充、SYNC、CRC5/CRC16、ACK/NAK/STALL 三握手；四种传输类型表（控制/批量/中断/同步，全速包长与是否重传）；1 ms 帧与主机轮询的关系。
- 硬件要求补电气依据：D+ 1.5 kΩ 上拉（USB 2.0 §7.1.5）、12.000 Mb/s ±0.25%（§7.1.11）、90Ω ±15% 差分与 26 ns 单程延迟（§7.1.1.1）、VBUS 分压 33 kΩ/82 kΩ（AN4879 §5）。
- 描述符：四类描述符的 bLength/关键字段/CDC 典型值表；CDC 接口与端点 mermaid（EP 0x82 中断 IN、0x81 批量 IN、0x01 批量 OUT）；接口类/子类/协议表；Windows usbser.sys 与 Linux cdc_acm 的免驱原因。
- 新增「端点缓冲：512 字节是 USB 和 CAN 共用的」：RM0008 §23.2 的共用 SRAM 结论（不能并发）、PMA 首地址 0x4000 6000、BTABLE 8 字节对齐、每端点 4 个 16 位单元、双缓冲、CDC 三端点 296 字节分配表及剩余 216 字节。
- 收发：保留原有 `usb_send`/阻塞/完成回调/接收重装，新增 64 字节一包的发送环形队列（单生产者单消费者 + 完成回调续发），说明全速批量端点 64 字节上限与 1 ms 帧调度。
- 枚举排查补「复位后 10 ms 内必须重新使能 EP0」（RM0008 §23.4.2），并新增「验证」一节：电气/枚举/驱动/数据四层表、`lsusb -v` 关键字段、Python 回环脚本、连续 100 次与拔插 20 次的判定标准、USB Device Tree Viewer。

### flash-eeprom（234 → 415）

- 新增「原理：Flash 为什么只能整页擦」：浮栅、擦除=1/编程=0、只能 1→0、整页擦除；读/编程/页擦除/整片擦除的粒度与时间表（DS5319 表 28：16 位编程 40/52.5/70 µs，页擦除 20～40 ms）。
- 新增「页与地址」：小/中/大/互联/XL 五类器件的页大小、页数、最后一页起始地址表（RM0008 表 4～表 8）；**修正原页链接脚本只减 1 页的错误**——乒乓要两页，64 KB 器件应写 `LENGTH = 62K`，否则代码长到 63 KB 时会压到第二页参数区。
- 新增「等待周期」：0/1/2 等待周期与 SYSCLK 的对应（RM0008 §3.3.3）、必须先改 LATENCY 再切 PLL、裸机代码；补「编程/擦除期间 HSI 必须开启」及排查点。
- 保留 HAL 基本操作；新增「直接写寄存器」：KEY1/KEY2 解锁（写错锁到复位）、PER/AR/STRT 页擦除、PG + 半字编程、BSY 等待、读回校验；补 `PGERR`/`WRPRTERR`/`EOP` 错误位表。
- 新增「写保护与选项字节」：8 个选项字节（4 WRP + 1 RDP + 1 配置 + 2 用户）、反码自动补齐、WRP 粒度 4 页（中容量 = 4 KB，16 位覆盖 64 KB）、RDP 解除触发整片擦除、RDP 开启后页 0～3 自动写保护（PM0075 §2.3.5/§2.4.1）。
- 乒乓页：补 AN2594 的页头三状态表（ERASED/RECEIVE_DATA/VALID_PAGE）、4 字节记录与 1 KB 页 256 条；保留并修正示例代码（`record_t` 原来用未初始化的 `r` 算 CRC，改为先清零 crc 再算前 8 字节）；补「先写数据、最后写 CRC」的掉电顺序与页头恢复策略。
- 新增「寿命算术」：每次重写整页 1 万条/2.8 小时；两页追加 170 万条/19.7 天；四页 340 万条/39 天；并说明 170 万是忽略搬移开销的上界，10 个变量时约 150 万条新数据/17.4 天。补 DS5319 表 29 的保持时间（85 ℃/1 kcycle 30 年、105 ℃ 10 年、55 ℃/10 kcycles 20 年）。
- 新增「验证」：擦除/编程/掉电/寿命四层表、`flash_verify()`、随机 0～50 ms 断电 100 次的测试方法、无继电器时用调试器覆盖 RECEIVE_DATA 与 CRC 坏两种状态。
- 常见坑补 4 行：72 MHz 下 LATENCY 仍为 0、切 HSE 后 HSI 被关、链接脚本只减 1 页、解除 RDP 全片擦除。

### can（220 → 431）

- 新增「原理：一帧 CAN 报文长什么样」：SOF/11 位 ID/RTR/IDE/r0/DLC/数据/CRC15+定界/ACK+定界/EOF 字段表（TI SLOA101B §3.1.1、RM0008 图 235）、位填充规则与最坏约 20% 开销、五种错误检测表（位监测/位填充/CRC/ACK/格式）。
- 硬件补「收发器」：SN65HVD230（3.3V）、TJA1050（5V）、ISO1050（隔离）对比与选型顺序；保留 120Ω/60Ω 与双绞线要求。
- 位时序：公式改为 `tq = Prescaler × tPCLK`、`位时间 = (1 + BS1 + BS2) × tq`，并说明寄存器 `BRP/TS1/TS2` 存的是 Prescaler−1、BS1−1、BS2−1；补 125k/250k/500k/1M 在 PCLK1=36 MHz 下的 Prescaler/BS1/BS2/采样点表（1 Mbps 取 9 tq，采样点 88.9%）；补 HAL 初始化代码、采样点经验值与 SJW 约束。
- 过滤器：补 32 位/16 位 × 屏蔽位/列表四种组合的容量表（14/28/28/56）；补 32 位过滤器位映射表（STDID 在 bit31～21，EXTID 20～3，IDE 2，RTR 1）；保留 HAL 屏蔽位代码并把注释从「0x123 和 0x12x」改为实际的 **0x120～0x12F**；新增 16 位列表模式四 ID 代码、过滤器优先级、全通过滤器只用于自测的警告。
- 发送：补 TXFP 的两种优先级、`CAN_TSR` 的 RQCP/TXOK/ALST/TERR 回读、非阻塞 `can_send()`（邮箱满返回 -1）。
- 新增「错误处理与 Bus-Off 恢复」：TEC/REC 三状态表（主动 <128、被动 ≥128、TEC>255 Bus-Off）、128×11 个隐性位恢复、ABOM 自动/软件两种方式、初始化模式不监视 CANRX 的注意点、错误回调读 ESR 与 Stop/Start 恢复代码。
- 新增「自测：环回与静默」：LBKM/SILM/组合三种模式表、HAL 环回自测代码（补过滤器调用，否则收不到）、环回忽略 ACK 所以不证明收发器与总线正常。
- 新增「与 CAN FD 的边界」：F103 bxCAN 只到 CAN 2.0A/B、1 Mbps、8 字节；CAN FD 的 64 字节/BRS/不同 CRC 需换控制器。
- 新增「验证：从电阻到波形」：60Ω → 静态 2.5V → 显性差动约 2V → 位宽 → 环回 → TEC/REC 六步表；补 ISO 11898 的 1 Mbps/40 m/30 节点/0.3 m 支线边界（SLOA101B §5）与 CAN 分析仪建议。
- 常见坑补 3 行：Bus-Off 不恢复、环回通但真实总线不通、ID 分配没按优先级。

## 有证据的改正/加固

1. **usb-cdc 原写「USBD_CDC 参数里设缓冲区大小（默认 512 字节够用）」**——512 字节是 USB 外设 PMA，而且与 CAN 共用；CubeMX 生成的 `APP_RX_DATA_SIZE`/`APP_TX_DATA_SIZE` 默认 2048，是应用层环形缓冲。已分开讲清（RM0008 §23.2、CubeMX 生成代码）。
2. **usb-cdc 补 10 ms 枚举硬期限**：RM0008 §23.4.2 要求复位中断后 10 ms 内重新使能 EP0，原页没有；已写入排查节。
3. **flash-eeprom 原链接脚本只减 1 页（63K）**，但示例用 A/B 两页乒乓（0x0800F800 与 0x0800FC00）。已改为 62K，并说明只减 1 页会在代码 63 KB 时被参数擦除。
4. **flash-eeprom 原 `record_t r = { key, sizeof(value), value, crc32_of(&r, 8) };` 在自身初始化器里读未初始化的 `r`**，是未定义行为；已改为先赋值、crc 清零、再算 CRC。
5. **flash-eeprom 原「BKP 寿命无限」**不准确：BKP 是无擦写寿命限制的 VBAT SRAM，但 VBAT 与 VDD 都断就丢，且只有 16 位；已改写。
6. **flash-eeprom 外部器件表原写 AT24C02/AT24C256「100 万次」、FM24C02「10¹² 次以上」但无来源**——已改为「量级 + 以所选型号手册为准」，并引 AN2594 表 1 的 10 k～1000 kcycles 区间；FRAM 不再写具体次数。
7. **can 位时序公式原写「BRP/TS1/TS2 是寄存器字段」又把 1+BS1+BS2 当 8**，两者混用会算成 10 tq；已区分 Prescaler/BS1/BS2（实际 tq 数）与寄存器字段（各减 1），并给出四档波特率表。
8. **can 原过滤器注释「接收 0x123 和 0x12x」与掩码 0x7F0 不符**——0x7F0 实际匹配 0x120～0x12F；已改正注释与示例值。
9. **can 原「>127 被动错误（只能发隐性位，等于残废）」**过度：被动节点仍能正常收发数据，只是错误帧只能发隐性位；已改写并区分 TEC>255 才是 Bus-Off。
10. **can 原「用 TJA1050 + 光耦或 ISO1050」**没有说明 TJA1050 是 5V 器件；已改为 SN65HVD230（3.3V）/TJA1050（5V，需确认输入门限）/ISO1050（隔离），并保留隔离电源提醒。
11. 三页所有具体数字都补了「型号 + 文档 + 章节/表号」：RM0008 §23（USB）、§3.3.3 与表 4～8（Flash）、§24（bxCAN）；PM0075 §2.3/§2.4；DS5319 表 28/29；AN2594 §2.1/§3.2；AN4879 §5；USB 2.0 §7.1.1.1/§7.1.5/§7.1.9/§7.1.11/§7.1.12/§9.6；SLOA101B §3.1.1/§4/§5；SN65HVD230 数据手册。

## 来源（9 个去重 URL，全部 200）

RM0008 PDF、PM0075 PDF、DS5319 PDF、AN2594 PDF、AN4879 PDF、USB 2.0 规范页、USB Class Codes、TI SLOA101B PDF、TI SN65HVD230 PDF。

**两处来源替换（写进 round-029.json 的 sources 需要复核步注意）**：

- round-029.json 的 `E1-flash-eeprom` 写的是 **AN2592**，但本机下载 AN2592 后发现它是《Achieving 32-bit timer resolution》，不是 EEPROM 模拟；EEPROM 模拟的正确应用笔记是 **AN2594**。正文与验收 URL 已改用 AN2594。
- round-029.json 的 `E1-can` 写的是 **TJA1051** 数据手册，但 `https://www.nxp.com/docs/en/data-sheet/TJA1051.pdf` 本机实测 404；正文改用 **TI SN65HVD230** 数据手册（3.3V CAN 收发器，与 F103 电平匹配）并加 TI SLOA101B 作为帧格式与物理层来源。

## 本机实测（全部 exit 0）

- `node _ops/pipeline.mjs gate --round %TEMP%\r29e1-e1.json --strict` → 3 页，错误 0，告警 0。
- `node _ops/pipeline.mjs sources --round %TEMP%\r29e1-e1.json` → 9 个 URL 全 200，失败 0/9。
- 六项固定检查：check_sidebar「sidebars.ts OK」；check_docid 754 文件 id 一致；check_jsx_safe 指定 3 页 0 处；check_links 全部有效；check_mdx_all 754 文件 0 问题；check_frontmatter 754 文件 0 问题。
- `npm run build` → `[SUCCESS]`，postbuild 正常；`build/**/index.html` = 756（与第 28 轮持平，本轮不改路由、不新增页）；docs 仍 754。
- 起本地 `npm run serve -- --port 3100`，三页均 200，HTML 中均含「参考资料」；浏览器连接器本会话不可用，未做截图，只做了 HTTP 与构建产物检查。
- MDX 语法：本机 `@mdx-js/mdx` + `remark-gfm` 对三页 `compile()` 全部 OK。
- `git diff --check` 通过；三文件无 BOM。

## 给复核/发布

- 本步未改 `sidebars.ts`；docs 仍 754，构建基线 756（754 文档 + 2 入口页）。E2 的 analog-frontend 三页在另一分支，本 worktree 整轮 gate 会报这三个文件不存在，属分支预期；合并三支后再跑整轮 gate 与 build。
- 临时工具文件都在 `%TEMP%\r29e1`；`node_modules` 用 junction 借主工作区，跑完已 `rmdir`，主工作区 `node_modules\typescript` 完好；工作区无临时脚本、无导出文件。
- 正文代码是寄存器级/流程参考实现，**没有上硬件跑**，所以正文没有写「实测」；flash 的 `param_save` 明确标注「示例，未在硬件验证」。
- 发布抽检关键词建议：usb-cdc「512 字节」「BTABLE」或「10 ms」；flash-eeprom「62K」「WRP」或「17.4 天」；can「Prescaler」「0x120」或「128 次」。
